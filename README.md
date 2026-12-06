# Everyday Claude skills

**Free skills that turn Claude into the friend who reads the fine print.** They spot scams, explain
official letters, find forgotten subscriptions, and stop you overpaying for warranties. They work in
the Claude app on your phone, in English and French.

<p align="center">
  <img src="assets/scam-check.gif" width="266" alt="scam-check: a fake parcel-fee text gets the verdict Scam, the warning signs, and what to do now">
  <img src="assets/subscription-checker.gif" width="266" alt="subscription-checker: a bank statement becomes a list of 8 repeat charges, $1,335 a year, with a price increase and a double charge flagged">
  <img src="assets/purchase-advisor.gif" width="266" alt="purchase-advisor: a $189 extended warranty on a dishwasher gets 'skip it', because Quebec law already gives 5 years">
</p>
<p align="center"><sub>Condensed from real answers. The scam text, its link and phone number are made up; the statement is a sample.</sub></p>

## Get one in two minutes

1. **Download** the skill's zip from the table below.
2. In Claude (on the web or the desktop app), go to **Customize → Skills → + → Create skill →
   Upload a skill**, and choose the zip. Code execution must be on (Settings → Capabilities).
3. **Ask normally**, on any device signed in to that account. The skill joins in by itself.

Menus move. If these names have changed, search Claude's help centre for "use skills".

**Claude can't install a skill from a link**: each person uploads the zip once, as above. To
share one, send the zip link from the table and these three steps.

### In Claude Code

Every skill here is also a Claude Code plugin. Install one in a single line, in Claude Code's
terminal on a computer (version 2.1.275 or later). `/plugin` doesn't run in Claude Code sessions
started from the phone or the web: there, upload the zip to your Claude account as above, and
skills enabled on your account load in those sessions too.

```
/plugin install construction-helper --marketplace Mikoman5/claude-skills
```

Or add the whole collection once, then install what you want from it:

```
/plugin marketplace add Mikoman5/claude-skills
/plugin install aquarium-helper@mikoman5-skills
```

Swap in any skill name from the tables below. `/plugin marketplace update mikoman5-skills` pulls
new versions.

## The skills

| Skill | Try saying | What you get | |
|---|---|---|---|
| [**scam-check**](scam-check/SKILL.md) | "Is this a scam?" + a screenshot | A calm verdict, the warning signs it found, what to do now, where to report it. Already clicked or paid? It goes straight to limiting the damage. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/scam-check.zip) |
| [**paperwork-helper**](paperwork-helper/SKILL.md) | "What does this letter mean?" | Plain words, **the deadline first**, your options, then the letter to push back: billing disputes, insurance appeals, fines, flight compensation, demand letters. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/paperwork-helper.zip) |
| [**subscription-checker**](subscription-checker/SKILL.md) | "What am I paying for every month?" + a bank export | Every repeat charge, price increases, double charges, the yearly total, and the words to cancel or negotiate. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/subscription-checker.zip) |
| [**purchase-advisor**](purchase-advisor/SKILL.md) | "Which dishwasher should I buy?" | The real cost per year, fake-review and warranty traps, your consumer rights, and a shortlist of three. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/purchase-advisor.zip) |
| [**conversation-practice**](conversation-practice/SKILL.md) | "Help me practise asking for a raise" | Claude plays your boss, landlord or family, then coaches you and gives you three lines to remember. Great in voice mode. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/conversation-practice.zip) |
| [**meal-planner**](meal-planner/SKILL.md) | A photo of your fridge + "plan our dinners" | A week of meals that uses up what you have, and one grocery list by store aisle. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/meal-planner.zip) |
| [**job-search**](job-search/SKILL.md) | "Tailor my CV for this job" | A CV and cover letter matched to the posting (never inventing experience), interview prep, a mock interview, follow-ups. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/job-search.zip) |
| [**homework-helper**](homework-helper/SKILL.md) | A photo of the homework + "how do I help?" | How the school teaches it now, in plain words, and hints that guide your child without giving the answer. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/homework-helper.zip) |
| [**moving-helper**](moving-helper/SKILL.md) | "We're moving July 1, what do we do?" | A dated checklist, everyone who needs your new address, mover red flags, and lease rules. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/moving-helper.zip) |
| [**aquarium-helper**](aquarium-helper/SKILL.md) | "My fish has white spots" + a photo | The whole hobby in one skill: freshwater, planted, reef, brackish and ponds. Sick fish and corals (water first), which animals live together, reef chemistry and dosing, equipment, aquascape designs with a sketch and shopping list, breeding, and DIY builds from stands to sumps. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/aquarium-helper.zip) |
| [**construction-helper**](construction-helper/SKILL.md) | "Is this crack serious?" + a photo, or "Price this bathroom remodel" | For trades and contractors in Canada and the US: how-tos with the standards to hit, photos read for defects, remodel layouts, codes and permits, estimates and quotes, pricing and margins, invoicing and tax, job costing (a script reads your job spreadsheet), contracts, licensing and site safety. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/construction-helper.zip) |
| [**car-mechanic**](car-mechanic/SKILL.md) | "My check engine light is on, code P0420" or a photo of a leak | For drivers, DIYers, techs and shops in Canada, the US, UK and EU: warning lights and codes, repairs with the specs to look up, maintenance, EVs and hybrids, buying used, inspections and warranties, tuning, coding, builds, engineering and running a garage. A script decodes any VIN. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/car-mechanic.zip) |
| [**accountant**](accountant/SKILL.md) | "How much tax will I owe?" or a photo of a tax slip | For people and businesses in Canada, the US, UK and EU: tax estimates with the year's figures, RRSP/TFSA/401k/ISA choices, incorporating, sales tax and VAT, payroll, bookkeeping, statements, audits, estates and tax notices. A script does mortgages (Canadian compounding), NPV/IRR and break-even. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/accountant.zip) |
| [**medical-advisor**](medical-advisor/SKILL.md) | "What do my blood test results mean?" | Health information for Canada, the US, UK and EU: emergencies first, symptoms and when to get care, conditions, medicines and safe OTC doses, lab and imaging reports, screening and vaccines, and the health system. A script converts lab units and computes eGFR. Not a doctor, and says so. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/medical-advisor.zip) |
| [**legal-advisor**](legal-advisor/SKILL.md) | "Can my landlord do this?" | Legal information for Canada (Quebec civil law in depth), the US, UK and EU: deadlines first, rights, housing, work, family, consumer, contracts, business, criminal, immigration, estates, courts, and demand letters (mises en demeure). Says when you need a lawyer and where to find free help. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/legal-advisor.zip) |
| [**aviation-advisor**](aviation-advisor/SKILL.md) | "How do I become an airline pilot in Canada?" | Aviation for Canada, the US, UK and EU: every career and licence (pilots, mechanics and engineers, controllers, dispatchers, cabin and ground crew, drone pilots), training and medicals, maintenance, engines, systems and avionics, aerodynamics and aerospace engineering, weather and flight planning, airports, owning aircraft, aviation businesses and passenger rights. Decodes METARs and does crosswind, density altitude and weight and balance. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/aviation-advisor.zip) |
| [**software-engineer**](software-engineer/SKILL.md) | "Find why this endpoint is slow" | A staff-level engineer in any language: debugging by method, code review, testing, algorithms and maths, Python, TypeScript, FastAPI, PostgreSQL (multi-tenant and row-level security), Redis, React and PWAs, mobile, security, DevOps, architecture, and AI engineering with the Claude API (tools, agents, RAG, evals, prompt-injection defence). Maps an unfamiliar repo in seconds. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/software-engineer.zip) |
| [**chef**](chef/SKILL.md) | "Give me a recipe for butter chicken" or a photo of your fridge | A friendly kitchen guide for Canada, the US and the UK/EU. Every recipe comes as a **visual card**: a drawing of the finished dish, pictures of the key steps, colour swatches of what each stage should look like, tap-to-start timers, a servings scaler, metric and US units and a hands-free cook mode (plus a realistic AI picture if you have an image tool, always labelled). Also techniques, baking, food safety, nutrition and diets, allergies and swaps, world cuisines, and fixing what went wrong. A script converts cups to grams and scales recipes. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/chef.zip) |
| [**financial-advisor**](financial-advisor/SKILL.md) | "How do I get from zero to a million?" or "Should I buy this stock?" | A money adviser for Canada (Quebec in depth), the US and the UK/EU: budgets and debt, TFSA/RRSP/401k/ISA choices, investing, stock analysis, trading and options, crypto, property, retirement and FIRE, taxes on investments, insurance, estates, building a business and running it like a CEO. Honest about the odds: a script runs 10,000 simulations to show your real chance of hitting a goal, and does position sizing, fees, debt payoff, mortgages and valuations. Never promises returns, and names scams. | [zip](https://github.com/Mikoman5/claude-skills/raw/main/downloads/financial-advisor.zip) |

Every skill answers in your language, never logs into your accounts, and never sends or pays
anything for you. They are not legal, financial or medical advice, and they say when you need a
real person.

## Why these

Most AI use is now personal, not work: an OpenAI and Harvard study of 1.5 million ChatGPT
conversations found over 70% are non-work, mostly practical guidance and writing. Surveys of what
people want to hand to an AI keep naming the same recurring hassles: bills and renewals, returns,
travel, meals. These skills take the most common of those and make Claude handle them the way a
careful, well-informed friend would.

Sources: [OpenAI: How people are using ChatGPT](https://openai.com/index/how-people-are-using-chatgpt/) ·
[NBER working paper 34255](https://www.nber.org/papers/w34255) ·
[Accenture Consumer Pulse 2026](https://www.accenture.com/en/insights/consulting/talk-my-ai-agent) ·
[Adobe: agentic AI acceptance curve](https://business.adobe.com/blog/agentic-ai-acceptance-curve)

## How they're built

A skill is a set of instructions Claude follows. Most prompts you find online are a paragraph long;
these are built and tested like small products.

- **An answer shape for every job.** The scam check always gives a verdict, the warning signs it
  actually saw, and what to do now. The letter helper always puts the deadline first. People read
  these on a phone, often stressed.
- **Facts checked against official sources, with dates.** Canada's flight delay compensation, the
  US airline refund rule, the UK's new Report Fraud service, Quebec's 2026 legal warranty
  durations and its 2024 lease changes. Each one carries a "last checked" date and points to the
  official page, because these rules change.
- **Tested by a second AI reading them cold.** For each skill, a separate agent that hasn't seen
  the design is given the instructions and a real request, answers it, then lists everything that
  was unclear or wrong. That caught real problems: a moving checklist that missed that Quebec leases
  renew automatically, a roleplay whose stage directions would have been read aloud in voice mode,
  a shopping table that assumed web search.
- **Lines they don't cross.** No invented facts, numbers or experience. No logging in, paying or
  sending. Clear hand-offs to a real person for court papers, eviction, medical diets or anyone in
  danger.
- **Code where it helps.** The subscription checker includes a small script that reads CSV exports
  from almost any bank (with or without headers, debit/credit columns, `12,99` or `12.99`,
  day/month or month/day dates). It's tested on three bank formats.

Found an outdated rule or a wrong number? [Open an issue](https://github.com/Mikoman5/claude-skills/issues).

## For builders

Two more skills, from building and marketing a real SaaS product and the small-business websites
around it. They're for [Claude Code](https://claude.com/claude-code): install them as plugins
(`/plugin install web-studio --marketplace Mikoman5/claude-skills`), or drop the folder into
`~/.claude/skills/`.

| Skill | What it does |
|---|---|
| [**web-studio**](web-studio/SKILL.md) | A creative director and front-end engineer in one. Designs, builds, animates and repairs websites, and audits any site with a read-only crawler (`scripts/site_audit.cjs`). Built around a screenshot review loop: it looks at the result instead of trusting the code. Includes `scripts/render.cjs`, which renders animated HTML to an exact-frame MP4; it made the GIFs above. |
| [**google-growth-review**](google-growth-review/SKILL.md) | A recurring Google Ads + GA4 + Search Console + local SEO review for a local service business. It saves each run, diffs it against the last one, grades whether last run's advice was done and whether it worked, and writes a short, ranked plan. Read-only. Uses Google's official [Ads](https://github.com/googleads/google-ads-mcp) and [Analytics](https://github.com/googleanalytics/google-analytics-mcp) MCP servers. |

```bash
# web-studio
npm i playwright && npx playwright install chromium
node web-studio/scripts/site_audit.cjs https://example.com --max-pages 20 --out ./audit
node web-studio/scripts/render.cjs card.html out.mp4 10          # needs ffmpeg

# subscription-checker (Python 3.9+, standard library only)
python subscription-checker/scripts/find_recurring.py statement.csv [more.csv ...] [--json]

# google-growth-review: Search Console pull (pip install google-auth requests)
python google-growth-review/scripts/gsc.py --site "sc-domain:example.com" --targets growth/target_keywords.txt
```

`google-growth-review` writes your account ids and business numbers to `growth/` in your project.
Keep that folder out of any public repo.

After changing an everyday skill, rebuild its download with `pwsh tools/build-downloads.ps1`.

## License

MIT. See [LICENSE](LICENSE). Made by [@Mikoman5](https://github.com/Mikoman5).
