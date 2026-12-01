# Machine learning

Last checked: December 2026. Classical ML and deep learning for engineers who need a model that
works in production: framing, baselines, splits and leakage, metrics, gradient boosting, PyTorch
training, transfer learning, choosing between fine-tuning, prompting and RAG, embeddings, time
series, recommendations and MLOps. Code was run with scikit-learn 1.9.1, NumPy 2.4 and PyTorch
2.15 (CPU). For LLM APIs see `ai-llm-engineering.md`; for retrieval see
`ai-agents-rag.md`; for evaluating LLM features see `ai-evals-safety.md`; for the underlying maths
see `math.md`.

## First, should this be ML at all?

| Situation | Better first move |
|---|---|
| The rule is known and stable ("flag invoices over 60 days") | Write the rule |
| A few hundred labelled rows, text input | An LLM with a good prompt and examples, measured on a held-out set |
| Thousands of rows of tabular data, a clear target | Gradient boosted trees |
| Images, audio, free text at scale, or you need it cheap per call | A pretrained deep model, fine-tuned if needed |
| You can't say how a prediction would change a decision | Stop and find the decision first |

Write down before any modelling: the **decision** the prediction drives, the **cost of each kind
of error** (a missed churn risk versus a wasted discount), the **baseline** you must beat, and how
you'll know in production that it works.

## Problem framing

- **Target:** exactly what is predicted, for which unit (customer, visit, day), at what moment.
  "Will this customer book again within 60 days of their last visit, predicted the day after the
  visit" is a target. "Churn" is not.
- **Prediction time:** every feature must be computable **at prediction time** with data that
  existed then. This one rule prevents most leakage.
- **Baselines:** majority class, "same as last period", seasonal naive, a single obvious rule. A
  model that can't beat these by a margin worth its maintenance cost isn't done.
- **Label quality** beats model choice. Check a random sample of labels by hand; noisy labels cap
  every metric.

## Train, validation and test

- **Train** fits parameters; **validation** (or cross-validation) chooses models and
  hyperparameters; **test** is looked at once at the end. Every look at the test set leaks a bit
  of it into your decisions.
- **Split the way the model will be used:**

| Data | Split | Why |
|---|---|---|
| Independent rows | random, stratified by class for classification | keeps class balance |
| Several rows per customer, patient, device | grouped (`GroupKFold`) | otherwise the model memorises the customer and test looks great |
| Anything over time (bookings, demand, churn) | by time: train on the past, test on the future (`TimeSeriesSplit`) | random splits let the model see the future |
| Duplicates or near-duplicates | dedup before splitting | the same record in train and test inflates scores |

### Leakage: the most expensive bug in ML

Leakage is information in training that won't exist when predicting. Symptoms: validation scores
that look too good, then poor production performance.

| Kind | Example |
|---|---|
| Target leakage | "cancellation_reason" as a feature for predicting cancellation; "invoice_paid_date" for predicting late payment |
| Temporal leakage | features computed over the whole history, including after the prediction date (lifetime visit count) |
| Preprocessing leakage | scaling, imputation, target encoding or **feature selection fitted on all data before the split** |
| Group leakage | one customer's visits on both sides of the split |
| Duplicate leakage | the same lead imported twice, once in each split |

The preprocessing case is easy to show. With 10,000 columns of pure noise and coin-flip labels,
selecting the 20 "best" features on all rows first and then cross-validating reports 87 %
accuracy. Doing the selection inside each fold reports 48 %, the truth:

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(0)
X, y = rng.normal(size=(100, 10_000)), rng.integers(0, 2, size=100)

X_leaky = SelectKBest(f_classif, k=20).fit_transform(X, y)              # fitted on ALL rows
cross_val_score(LogisticRegression(max_iter=1000), X_leaky, y, cv=5).mean()   # 0.87, a lie

model = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression(max_iter=1000))
cross_val_score(model, X, y, cv=5).mean()                                # 0.48, the truth
```

Rule: **everything that learns from data goes inside the `Pipeline`** (or the equivalent), so
cross-validation refits it per fold.

## Metrics

Choose the metric from the decision and the cost of errors, before training.

| Task | Metric | Use when | Trap |
|---|---|---|---|
| Classification | accuracy | balanced classes, equal error costs | 1 % positives: predicting "no" always scores 99 % with recall 0 |
| | precision = TP/(TP+FP) | false alarms are costly (calls to customers) | can be high on a tiny number of predictions |
| | recall = TP/(TP+FN) | misses are costly (fraud, safety) | trivially 100 % by flagging everything |
| | F1 = 2PR/(P+R) | one number balancing both (8 TP, 2 FP, 4 FN gives P 0.80, R 0.67, F1 0.73) | assumes equal weight; use F-beta otherwise |
| | ROC AUC | ranking quality, threshold-free | looks good on heavy imbalance even when precision is poor |
| | PR AUC (average precision) | imbalanced data | its baseline is the positive rate, not 0.5 |
| | log loss, Brier score | you use the probability itself | needs calibrated models |
| Regression | MAE | robust, in the target's units | |
| | RMSE | big errors matter more | dominated by outliers |
| | MAPE | business people like percentages | explodes near zero: actuals [1, 100, 100] and predictions [2, 100, 100] give MAPE 33 % with MAE 0.33. Use WAPE (Σ\|error\| / Σ actual) |
| Ranking and recommendation | precision@k, recall@k, NDCG | top of the list matters | evaluate on later interactions, not random ones |

- **Thresholds are a business decision.** A classifier outputs scores; pick the threshold on
  validation data from the cost of each error, and revisit it when base rates change.
- **Calibration:** if you show "72 % likely" to a human or multiply probabilities by money, check a
  reliability curve and calibrate (`CalibratedClassifierCV`). Boosted trees and neural networks
  are often over-confident; class reweighting distorts probabilities too.
- **Report uncertainty:** a metric on 200 test rows has a wide interval (see `math.md`).
  Bootstrapping the test set gives a range; a 1-point gain may be noise.
- **Slice the metric:** by segment (new vs returning customers, region, language). An average can
  hide a group the model fails.

## Tabular data: gradient boosted trees first

For tables of mixed numeric and categorical features, gradient boosted decision trees are the
strong default: XGBoost, LightGBM, CatBoost, or scikit-learn's `HistGradientBoostingClassifier` /
`Regressor` (handles missing values natively and supports categorical features; its
`early_stopping="auto"` turns on only above 10,000 samples, or (since 1.7) when you pass `X_val`
and `y_val` to `fit`; on smaller data set it yourself). Its default `categorical_features=
"from_dtype"` treats pandas `category` columns as categorical.

- They need no scaling, handle non-linearities and interactions, and tolerate missing data.
- Tune a few things: learning rate (lower with more trees), number of trees via early stopping on
  validation data, tree depth or leaf count, minimum samples per leaf, subsampling. Random or
  Bayesian search (Optuna) beats grid search.
- **High-cardinality categoricals** (postcode, customer ID): target encoding fitted inside the
  folds, or a library's native categorical handling. One-hot of 5,000 postcodes is noise.
- **Linear and logistic regression** remain the right choice when you need coefficients to explain,
  have little data, or need a robust baseline. Scale features and regularise.
- **Class imbalance:** first try nothing except the right metric and threshold. Then class weights.
  Oversampling (SMOTE) rarely helps boosted trees and must happen inside training folds only.
- **Explaining:** permutation importance on validation data; SHAP values for per-prediction
  reasons. Impurity-based feature importance is biased toward high-cardinality features.

## Deep learning with PyTorch

Use deep learning for images, audio, text and other unstructured data, or very large datasets.
On ordinary business tables it rarely beats boosted trees.

A correct training loop (ran on PyTorch 2.15 CPU; stops early on validation loss and keeps the best
weights):

```python
import torch
from torch import nn

device = "cuda" if torch.cuda.is_available() else "cpu"
# train_loader, val_loader: torch.utils.data.DataLoader over (features, float 0/1 labels)
model = nn.Sequential(nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, 1)).to(device)
opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-2)
loss_fn = nn.BCEWithLogitsLoss()          # takes raw logits: no sigmoid layer in the model

best, bad, patience = float("inf"), 0, 5
for epoch in range(100):
    model.train()                          # dropout and batch norm in training mode
    for xb, yb in train_loader:
        xb, yb = xb.to(device), yb.to(device)
        opt.zero_grad()
        loss = loss_fn(model(xb).squeeze(1), yb)
        loss.backward()
        opt.step()

    model.eval()                           # switch them back for evaluation
    with torch.inference_mode():           # no autograd bookkeeping
        val_loss = sum(loss_fn(model(xb.to(device)).squeeze(1), yb.to(device)).item() * len(xb)
                       for xb, yb in val_loader) / len(val_loader.dataset)
    if val_loss < best - 1e-4:
        best, bad = val_loss, 0
        torch.save(model.state_dict(), "best.pt")   # save weights, not the pickled model
    else:
        bad += 1
        if bad >= patience:
            break
model.load_state_dict(torch.load("best.pt", weights_only=True))
```

Common bugs, in rough order of frequency:

| Bug | Symptom |
|---|---|
| Forgot `model.eval()` / `model.train()` | evaluation scores change between runs; dropout active at inference |
| Forgot `opt.zero_grad()` | gradients accumulate; loss explodes or wanders |
| Sigmoid or softmax before `BCEWithLogitsLoss` / `CrossEntropyLoss` | slow training, wrong probabilities: those losses expect raw logits |
| Shape mismatch broadcast silently (target (N,) vs output (N, 1)) | loss decreases but the model learns nothing useful |
| Data and model on different devices | runtime error; or everything silently on CPU and slow |
| Labels not shuffled, or the whole dataset one class per batch | training loss jumps |
| Evaluating without `torch.inference_mode()` or `no_grad()` | memory grows, out of memory on GPU |
| `DataLoader(num_workers > 0)` on Windows or macOS without `if __name__ == "__main__":` | workers re-run the script; crash or hang |

Version notes (PyTorch docs 2.15, current December 2026):

- `torch.load` defaults to `weights_only=True`, which refuses arbitrary pickled objects. **Never
  load a checkpoint from an untrusted source with `weights_only=False`**: unpickling runs code.
  Prefer the `safetensors` format for sharing weights.
- Mixed precision: `torch.amp.autocast("cuda", ...)` and `torch.amp.GradScaler("cuda")`; the
  `torch.cuda.amp.*` spellings are deprecated. A gradient scaler is needed for float16, not for
  bfloat16. Many bfloat16-pretrained models overflow in float16 (max 65,504).
- `torch.compile(model)` can speed up training and inference; measure it, and expect a slow first
  step while it compiles.

### Overfitting and underfitting

| Training loss | Validation loss | Diagnosis | Try |
|---|---|---|---|
| high | high | underfitting, or a bug | check one batch can be overfitted to near-zero loss (if not, it's a bug); bigger model; better features; train longer |
| low | much higher, rising | overfitting | more data, augmentation, weight decay, dropout, early stopping, smaller model |
| low | low, but production bad | leakage, or production data differs | re-check splits and features; monitor drift |

**Overfit a single batch first.** If a model can't drive the loss on 32 examples to near zero, the
loop, the labels or the shapes are broken. This test takes a minute and saves days.

### Transfer learning

Start from a pretrained model (image backbones from `timm` or `torchvision`, text models from
Hugging Face `transformers`). Freeze the backbone and train a new head first; then unfreeze with a
learning rate about 10 times lower. Match the preprocessing the model was trained with
(normalisation, tokeniser). For large language models, parameter-efficient methods such as LoRA
(via `peft`) train a small fraction of the weights.

## Fine-tuning vs prompting vs RAG

| Need | Use | Because | Watch out for |
|---|---|---|---|
| A task the model can already do, with your format or tone | prompting with examples | cheapest, fastest to change | measure it on a test set, not on three tries |
| Answers from your documents, which change | retrieval-augmented generation (RAG) | knowledge stays updatable and citable | retrieval quality is the bottleneck; see `ai-agents-rag.md` |
| Classification or extraction at very high volume and low cost | a small fine-tuned model, or embeddings plus a classifier | per-call cost and latency | needs labelled data and retraining; compare with a cheaper LLM tier first |
| A consistent style or narrow skill the prompt can't teach | fine-tuning, if your provider offers it for the model | bakes behaviour in | doesn't reliably add facts; availability varies by provider and model, check current docs |
| Structured predictions on tables | gradient boosting | best accuracy per effort | an LLM is the wrong tool here |

Start with prompting and an eval set (`ai-evals-safety.md`). Only move to fine-tuning when you
have the eval numbers showing the prompt can't get there, plus the labelled data to do better.

## Embeddings

- An embedding maps text, images or items to vectors where similar things are close. Use a
  provider's embedding model or an open one (sentence-transformers); see `ai-agents-rag.md` for
  storage in pgvector.
- **Normalise to unit length** and cosine similarity becomes a dot product.
- **Never compare vectors from different models or versions.** Re-embed everything when you
  change model; store the model name with each vector.
- Uses beyond search: dedup of near-identical texts, clustering support tickets, features for a
  classifier (embedding plus logistic regression is a strong, cheap text classifier).
- Similarity thresholds don't transfer between models or domains; tune them on labelled pairs.

## Time series and forecasting

- **Baselines first:** last value, seasonal naive (same weekday last week), moving average. In
  demand forecasting for a service business (visits per day, staffing), seasonal naive is hard to
  beat by much, and that fact is worth knowing early.
- **Backtest with a rolling origin:** train on data up to week t, forecast t+1 to t+h, move t
  forward, repeat. Never shuffle. scikit-learn's `TimeSeriesSplit` gives expanding windows.
- **Features:** calendar (weekday, month, holiday, school breaks, payday), lags and rolling
  statistics **computed only from the past**, known future events (bookings already on the books
  are often the best predictor of next week's workload).
- **Tools:** statsforecast (fast ETS and ARIMA), Prophet, sktime, Darts, or boosted trees on lag
  features. Choose by backtest, not by fame.
- **Report intervals, not just points.** Staffing decisions need "between 38 and 52 visits", and
  quantile loss or conformal prediction can give them.
- **Intermittent demand** (mostly zeros, like supply items) breaks MAPE and most models; use
  Croston-type methods or forecast at a coarser level.
- **Structural breaks** (a price change, COVID, a new service area) make old data misleading;
  weight recent data or cut history.

## Recommendations

- **Popularity** (most booked add-ons) is the baseline and often good enough for small catalogues.
- **Item-item co-occurrence** ("customers who booked X also booked Y") is simple, explainable and
  strong with implicit feedback (bookings, clicks).
- **Matrix factorisation** (implicit ALS) and **two-tower neural models** for large catalogues and
  many users.
- **Cold start:** new users get popularity or content-based picks; new items need content features.
- **Evaluate on future interactions** (time split) with precision@k or NDCG, then confirm with an
  online A/B test (see `math.md` for sample sizes, which are often larger than the traffic).
- Filter what must never be recommended (already purchased, out of area, unavailable) with rules
  after the model.

## MLOps: keeping a model alive

- **Reproducibility:** version code, data snapshot (or query plus date), features, hyperparameters,
  random seeds and library versions with each trained model. MLflow or a plain table in your
  database both work; the point is that "which model is in production and what was it trained on"
  has an answer.
- **Training-serving skew:** compute features with the same code online and offline. A feature
  computed in SQL for training and in Python for serving will disagree on time zones, nulls and
  rounding.
- **Deploy safely:** shadow mode (predict but don't act) first, compare with the current process,
  then a gradual rollout with a kill switch (a feature flag, see `architecture-design.md`).
- **Monitor:** input drift (feature distributions, population stability index), prediction
  distribution, and the real outcome metric once labels arrive. Alert on missing or null features;
  most model "failures" are upstream data failures (see `data-engineering.md`).
- **Retrain** on a schedule or on a drift trigger, and run the same backtest and slice checks
  before promoting. Keep the previous model one switch away.
- **Small-company reality:** a nightly batch job that writes predictions into a PostgreSQL table
  that the app reads is simpler and more reliable than a model-serving microservice. Start there.
- **Privacy:** training data containing personal information inherits its retention and consent
  rules; a model can memorise and leak rare records. See `security.md`.
