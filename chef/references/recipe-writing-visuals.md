# Recipe writing and the visual card: recipe rules, card JSON, dish drawings, step pictures, AI images, delivery

Last checked: December 2026. How to write a recipe that works the first time, and how to turn it
into the visual card: the JSON format `scripts/make_card.py` reads, how to describe the finished
dish so the card can draw it, colour swatches for "what it should look like", optional AI
pictures, and how to hand the card over. The card is one HTML file with no network needs.

## 1. Writing a recipe that works

The test-kitchen standard: a stranger with this page and nothing else gets the same dish.

**Ingredients**
- List them in the order they're used. Group them when a dish has parts ("Sauce", "Topping").
- Give the amount, unit, ingredient, then the prep: `1 medium onion (about 150 g), finely diced`.
  Prep after the name means "measure, then cut". "1 cup chopped walnuts" and "1 cup walnuts,
  chopped" are different amounts.
- Metric and US both. Use grams for baking. Give a count plus weight for produce ("2 medium
  carrots, about 250 g"). For cans and packets, give the size in each region: 796 ml in Canada
  vs 28 oz (794 g) in the US for the large can of tomatoes.
- Name the exact thing that matters: "unsalted butter", "full-fat Greek yogurt", "fine salt"
  vs "kosher salt" (they salt very differently by volume), "large eggs".
- Mark optional ingredients, and give a swap where people commonly lack something.

**Steps**
- One action group per step, in the order the cook does them. Start with anything that takes
  time: preheat, boil water, soak, marinate.
- Every step gets a **cue as well as a time**, because stoves, pans and ingredients differ:
  "until the onions are soft and golden, 8 to 10 minutes", "until a skewer comes out with a few
  moist crumbs".
- Heat as words people's stoves understand: low, medium-low, medium, medium-high, high.
- Give a safe internal temperature for meat, poultry, fish, eggs and reheated leftovers, in both
  units, from `food-safety.md`. Say where to put the thermometer (the thickest part, not touching
  bone).
- Say what to do while waiting ("while the sauce simmers, cook the pasta"). The card has timers;
  give a timer to any step with a fixed wait of a minute or more.
- Put the warning where it matters, inside the step: "careful, the oil will spit".

**Around the recipe**
- Servings or yield, active time and total time, honest difficulty.
- What the finished dish looks, feels and tastes like.
- Storage, reheating and make-ahead, with safe times.
- Allergens it contains. List them; never certify "free from".
- Nutrition only as a labelled estimate, per serving.

**Proportions that rarely fail** (starting points; details in the topic files)

| Thing | Ratio |
|---|---|
| Vinaigrette | 3 parts oil to 1 part acid, plus salt and a little mustard to hold it |
| Roux-thickened sauce | 2 tbsp butter + 2 tbsp flour per 250 ml (1 cup) liquid for a medium sauce (1 tbsp each for thin, 3 for thick) |
| Cornstarch slurry | 1 tbsp cornstarch per 250 ml (1 cup) liquid, mixed into cold water first |
| Long-grain white rice | 1 part rice to 1.5 to 2 parts water by volume, absorption method (rinsed rice needs less; check the bag) |
| Lean bread dough | Flour 100 %, water 65 to 70 %, salt 2 %, instant yeast about 1 % |
| Pancake batter | About 1 cup (120 g) flour to 1 cup (240 ml) milk and 1 egg |
| Custard | About 1 large egg (or 2 to 3 yolks) per 250 ml (1 cup) milk or cream |
| Brine for poultry | About 5 % salt by weight of water for a few hours (`kitchen_calc.py brine`) |

## 2. The card's JSON

Run `python3 scripts/make_card.py --example` for a complete working example. Fields:

| Field | Type | What it does |
|---|---|---|
| `title` | text, required | The dish name |
| `lang` | `"en"`, `"fr"` or any code | `fr` switches the card's labels to French; for other languages pass `labels` |
| `labels` | object | Override any card label, e.g. `{"ingredients": "Ingredientes"}`. Keys: `ingredients`, `steps`, `serves`, `makes`, `prep`, `cook`, `rest`, `total`, `difficulty`, `result`, `look`, `texture`, `taste`, `smell`, `photos`, `start`, `pause`, `resume`, `reset`, `done`, `tip`, `contains`, `labels`, `cookMode`, `screenOn`, `print`, `theme`, `themeLight`, `equipment`, `safety`, `storage`, `makeAhead`, `notes`, `nutrition`, `perServing`, `estimate`, `aiPhoto`, `realPhoto`, `drawing`, `next`, `back`, `finish`, `close`, `step`, `of`, `timerDone`, `metric`, `us`, `optional`, `kcal`, `protein`, `carbs`, `fat`, `fibre`, `sodium`, `stepDone`, `scaleBake`, `footer` |
| `kicker` | text | Small line above the title: "Italian · Weeknight" |
| `description` | text | One or two sentences: what it is, why it's good |
| `servings` | whole number, required | The scaler starts here. For a bake, use what the pan gives (a 23 cm square pan serves about 9) and name the pan in `equipment`; when someone scales a baked recipe, the card reminds them that the pan and baking time change |
| `servings_label` | text | For yields: `"cookies"` shows "Makes 24 cookies" |
| `time` | `{prep, cook, rest, total}` minutes | Total is added up if left out |
| `difficulty` | text | "Easy", "Medium", "Project" |
| `tags` | list | Short chips: "Vegetarian", "Vegan", "Weeknight". Never "X-free" or "safe for": for an allergy write "Made without sesame ingredients", and let `allergens`, the label check and the person decide (`allergies-substitutions.md`) |
| `allergens` | list | Shown as "Contains: ...". Use the person's regional allergen names |
| `dish` | dish spec | The drawing of the finished dish (section 3) |
| `photo` | `{src, kind, alt, caption}` | Replaces the drawing in the header. `kind` is `"ai"` or `"real"` |
| `photo_search` | text | Search words for the "See real photos" link (defaults to the title) |
| `result` | `{look, texture, taste, smell}` | The "What you'll get" panel. Make it specific |
| `ingredients` | list | Items, or groups `{"group": "Sauce", "items": [...]}` |
| `equipment` | list | Tools, shown as chips |
| `steps` | list, required | Section 4 |
| `safety` | list | Food-safety points in a red-edged panel |
| `storage`, `make_ahead` | text | Shown at the end |
| `notes` | list | Swaps, variations, tips |
| `nutrition` | `{per, kcal, protein_g, carbs_g, fat_g, fibre_g, sodium_mg, note}` | Shown as an estimate |
| `source` | text | Credit when adapting a known recipe |
| `units_default` | `"metric"` or `"us"` | Which units the card opens in |
| `theme` | `"light"` or `"dark"` | Opening theme (light by default; the reader can toggle) |

**An ingredient item:** `{"qty": 400, "unit": "g", "name": "dried spaghetti", "prep": "",
"note": "", "us": [14, "oz"], "optional": false, "scale": true}`.
- `qty` is a number (it scales), a `[min, max]` range, or text like `"to taste"` (it doesn't scale).
  Text without a number prints after the name: "vanilla ice cream, to taste".
- `us` gives the US amount, so the card can switch units. Give it for every measured item
  when the person might use cups. Write its unit in English (`cup`, `tbsp`, `tsp`, `oz`, `lb`,
  `inch`) on every card: a French card shows them as "tasse", "c. à soupe", "c. à thé", "lb",
  "oz" and "po", and plurals ("2 cups", "2 tasses") are added for you.
- `"scale": false` for things that don't multiply ("1 bay leaf", "a pinch").
- US cups, spoons, ounces and counts show as fractions (1½); metric is rounded sensibly once scaled.

**Text marks:** `**bold**` works in descriptions, steps, tips and notes. Nothing else does.

## 3. Drawing the finished dish: the `dish` spec

The card draws a flat illustration from a short description. Two views:

- **Top view** (`"view": "top"`, the default): a vessel seen from above with components on it.
  Use it for plates, bowls, pans, trays, pizzas, salads, soups and stir-fries.
- **Side view** (`"view": "side"`): stacked layers on a plate, stand or board, or inside a glass,
  jar or mug. Use it for burgers, sandwiches, layer cakes, pancake stacks, parfaits, drinks and
  coffee.

Add `"hot": true` for steam and `"alt"` for a one-sentence description (screen readers read it).

### Vessels

| View | `vessel` | Notes |
|---|---|---|
| top | `plate` (default), `bowl`, `skillet` (`pan`, `wok`), `pot`, `mug` | Round food area |
| top | `dish` (baking dish), `sheet` (sheet pan), `board` | Rectangular food area |
| top | `square-dish` (`square-pan`, `brownie-pan`) | Square food area: 20 or 23 cm (8 or 9 inch) pans, brownies, pudding cakes, cornbread |
| top | `board-round`, `none` | Round board for pizza, tarts, cheese; `none` puts food straight on the table |
| side | `plate`, `stand` (cake stand), `board`, `glass`, `jar`, `mug`, `none` | Glass and jar clip the layers inside; mug shows the drink on top |

`vessel_color` takes a colour (`"ceramic-blue"`, `"black"`, `"terracotta"`, `"#3E6A8A"`). Use a
coloured bowl for pale food: white rice in a white bowl disappears. Jars take `lid_color`, and
mugs take `foam` (a colour) for latte foam.

### Top-view components

Listed bottom to top; each is drawn over the ones before. Every component takes `color` (a name
from the palette below, or `#hex`), and most take `count`, `size` (1 is normal, 0.5 half, 1.5
bigger) and `place`.

| `kind` | Draws | Good for | Extra options |
|---|---|---|---|
| `base` | A soft filled layer | Mash, hummus, risotto, polenta, a sauce bed, pizza base | `texture`: `soft`, `smooth`, `grainy`; `edge`: crust colour (pizza, pie, tart); `shape: "round"` on a rectangular vessel |
| `liquid` | A glossy pool with a highlight | Soup, curry, broth, sauce, oil in a pan | `swirl`: colour (a cream swirl); `style: "broth"` (fat droplets); `opacity` (0 to 1: oil over a dark pan looks right at 0.45) |
| `strands` | A twirled nest | Spaghetti, noodles, zucchini noodles | `count` about 25 |
| `grain` | Many small grains | Rice, couscous, quinoa | Put a `base` of the same colour under it for full coverage |
| `pieces` | Irregular chunks with a browned patch | Chicken pieces, roast potatoes, tofu, stew meat, whole thighs (`size` 1.6) | `accent`: a darker sear colour, which also adds char spots |
| `cubes` | Small dice | Diced vegetables, croutons, feta cubes | |
| `slices` | Round slices | Tomato, cucumber, sausage, citrus wheels, mushrooms | `style: "citrus"` adds segments; `accent` adds seeds |
| `wedge` | Citrus wedges | Lemon or lime on the side | Placed at the `edge` by default |
| `leaves` | Small herb leaves | Basil, parsley, cilantro, mint, chives | |
| `greens` | Big ruffled leaves | Salad leaves, spinach, kale | |
| `florets` | Broccoli or cauliflower florets | | |
| `sticks` | Long sticks | Fries, asparagus, carrot sticks, green beans | `accent`: a coloured tip |
| `strips` | Wavy strips | Bacon, pepper strips, roasted peppers | `accent`: the stripe colour; `style: "sliced"` draws sliced meat instead (shawarma, gyro, sliced chicken breast, steak strips for fajitas), with `accent` as the char |
| `slab` | A rounded rectangle with a crust edge | Toast, a slice of bread, a tofu or polenta slab | `accent`: crust colour |
| `fillet` | One large piece | Steak, salmon, chicken breast, pork chop, a slice of lasagna | `marks`: `grill`, `flake` (fish), `crumb` (breaded), `slices` (sliced steak); `angle`; `shape: "round"`; `count` up to 3 |
| `balls` | Round shaded balls | Meatballs, falafel, dumplings, olives, peas (small size) | |
| `egg` | A fried egg | Fried egg; `style: "halved"` for a jammy boiled half (ramen, salads); `"scrambled"` (white only) | `color` is the yolk |
| `shrimp` | Curled prawns | Shrimp and prawns | `accent`: tail colour |
| `crumble` | Small irregular bits | Feta, goat cheese, mozzarella pieces (`size` 2 to 3), nuts, crumbs | |
| `rings` | Rings | Red onion, scallion slices (`size` 0.5), peppers | |
| `sprinkle` | Tiny dots | Pepper, parmesan, chilli flakes, seeds | `style`: `dot`, `seed` (sesame), `flake` |
| `drizzle` | A wavy line across | Sauce, oil, yogurt, honey, balsamic | `count` lines; `style: "zigzag"`. A pale sauce on pale food gets a darker edge so it still shows |
| `dollop` | A spoonful, lit from the top left | Sour cream, yogurt, whipped cream, pesto | `style: "scoop"`: a scoop of ice cream with a melting edge (`size` about 2) |

**`place`** puts a component in part of the vessel: `all` (default), `center`, `edge`, `left`,
`right`, `top`, `bottom`. A `base` or `liquid` with `left` or `right` fills exactly that half,
which is how you draw curry beside rice or stew beside mash. A `base` or `liquid` with `edge`
is a ring round the rim: syrup bubbling up round a pudding cake, fruit juice round a crumble.

**Make each picture show its stage.** A step scene earns its place by showing what that step
changes, so two scenes in a row should never look alike. Marinating: the raw pieces sitting in
a coloured marinade (`liquid`, then `pieces` without `accent`). Roasting: the same pieces on a
`sheet` with `accent` char. Pouring a sauce: the batter with the sauce over one half
(`"place": "left"`). Light food needs contrast: a dark or coloured vessel, or a darker sauce.

### Side-view layers

`layers` are listed **bottom to top**. Each has `kind`, `color`, and optional `h` (height in
pixels on a 300-high picture), `w` (width as a fraction, e.g. 0.8 for a smaller pancake) and
`gap`.

| `kind` | Draws | Default height |
|---|---|---|
| `bun-bottom`, `bun-top` | Burger buns; `accent` on `bun-top` adds sesame seeds | 26, 48 |
| `patty` | A burger patty or a thick slab | 24 |
| `cheese` | A melted slice with drips | 8 |
| `lettuce` (or `wavy`) | A ruffled leaf layer, wider than the stack | 12 |
| `layer` | A plain flat layer (tomato, ham, jam, filling) | 22 |
| `sponge` | Cake with a crumb texture | 44 |
| `cream` | Frosting or whipped cream with a piped top | 16 |
| `drip` | A glaze with drips over the layer below (ganache, maple, caramel) | 10 |
| `pancake` | A rounded pancake | 16 |
| `toast`, `filling`, `crust` | Bread, a thick filling, a crimped pie crust | 22, 40, 16 |
| `liquid` | A drink filling the glass or jar (about 150 fills most of a glass) | 120 |
| `foam` | Foam with bubbles | 20 |
| `ice` | Ice cubes inside the liquid below it (`count`) | no height |

**Toppers** (`toppers`, side view) sit on top: `berry` and `cherry` (`count`), `leaves` or
`mint`, `sprinkle`, `dollop` (whipped cream), `drizzle`, `straw` (glass), `wheel` (a citrus
wheel on the rim).

### Food colours

Use these names instead of hex where you can; they're tuned to look right together. Run
`make_card.py --palette` for the hex values.

- **Starches:** pasta, pasta-in-sauce, noodles, rice, brown-rice, couscous, quinoa, bread,
  toast, crust, pie-crust, tortilla, dough, pancake, potato, roast-potato, fries, sweet-potato
- **Sauces and soups:** tomato-sauce, marinara, pesto, cream-sauce, cheese-sauce, gravy,
  sauce-brown, soy-glaze, curry, red-curry, green-curry, dal, broth, soup, pumpkin-soup,
  pea-soup, miso
- **Protein:** chicken, chicken-seared, chicken-roast, beef, beef-seared, beef-rare, pork,
  bacon, sausage, lamb, meatball, salmon, salmon-raw, white-fish, shrimp, tofu, tofu-fried,
  tempeh, egg-white, yolk, chickpea, lentils, black-beans, kidney-beans
- **Vegetables:** broccoli, green-beans, peas, spinach, kale, lettuce, arugula, cabbage,
  red-cabbage, carrot, mushroom, onion, onion-golden, red-onion, garlic, garlic-golden,
  pepper-red, pepper-yellow, pepper-green, chili, corn, zucchini, eggplant, asparagus, cucumber,
  avocado, olive, beet, squash, tomato
- **Herbs:** basil, parsley, cilantro, mint, dill, chives, scallion, rosemary
- **Fruit:** lemon, lime, orange, apple, banana, strawberry, raspberry, blueberry, blackberry,
  cherry, mango, peach, pineapple, pomegranate, grape
- **Dairy:** cheese, cheddar, parmesan, mozzarella, feta, cream, sour-cream, yogurt, butter,
  milk, whipped-cream, ice-cream
- **Sweet:** chocolate, milk-chocolate, white-chocolate, caramel, honey, maple, jam, frosting,
  pink-frosting, sponge, chocolate-sponge, custard, oats, granola
- **Toppings:** nuts, almonds, peanuts, sesame, black-sesame, black-pepper, chili-flakes,
  paprika, herbs-dried, breadcrumbs, croutons, salt-flakes
- **Drinks:** water, ice, coffee, espresso, latte, foam, tea, green-tea, red-wine, white-wine,
  beer, lemonade, orange-juice, smoothie-berry, smoothie-green, cola, olive-oil, oil
- **Vessels:** plate, bowl, wood, cast-iron, steel, ceramic-blue, ceramic-green, terracotta, black

### Recipes for common dishes

Copy and adjust. These are tested to look right.

```json
{"view":"top","vessel":"bowl","hot":true,"components":[
 {"kind":"liquid","color":"tomato-sauce"},{"kind":"strands","color":"pasta-in-sauce","count":30},
 {"kind":"sprinkle","color":"parmesan","count":70,"size":1.3,"place":"center"},
 {"kind":"leaves","color":"basil","count":6,"size":1.6,"place":"center"}]}
```
Pasta in tomato sauce. For a cream sauce, use `cream-sauce` and `pasta`. For pesto, use
`pesto` and `pasta`.

```json
{"view":"top","vessel":"bowl","components":[
 {"kind":"base","color":"rice","place":"left","texture":"smooth"},{"kind":"grain","color":"rice","place":"left"},
 {"kind":"liquid","color":"curry","place":"right"},{"kind":"pieces","color":"chicken-seared","count":5,"place":"right"},
 {"kind":"leaves","color":"cilantro","count":7,"place":"right"}]}
```
Curry with rice. The same layout works for stew with mash, or chili with rice.

```json
{"view":"top","vessel":"plate","components":[
 {"kind":"fillet","color":"beef-seared","marks":"grill","place":"left"},
 {"kind":"sticks","color":"fries","count":12,"place":"right"},
 {"kind":"leaves","color":"parsley","count":5,"place":"left"}]}
```
Steak and fries. For salmon, use `"color":"salmon","marks":"flake"`. For breaded chicken, use
`"color":"chicken-roast","marks":"crumb"`.

```json
{"view":"top","vessel":"sheet","components":[
 {"kind":"fillet","color":"salmon","marks":"flake","count":2,"place":"center","size":0.8},
 {"kind":"florets","color":"broccoli","count":10,"place":"left"},
 {"kind":"pieces","color":"roast-potato","count":10,"place":"right","size":0.8},
 {"kind":"wedge","color":"lemon","count":2}]}
```
Sheet-pan dinner. Rectangular vessels hold about twice as much as a plate, so raise the counts.

```json
{"view":"top","vessel":"board-round","components":[
 {"kind":"base","color":"tomato-sauce","edge":"crust"},
 {"kind":"crumble","color":"mozzarella","count":18,"size":3,"place":"center"},
 {"kind":"leaves","color":"basil","count":6,"size":1.3,"place":"center"}]}
```
Pizza margherita. Add `slices` of `sausage` at size 0.7 for pepperoni.

```json
{"view":"top","vessel":"bowl","vessel_color":"ceramic-blue","components":[
 {"kind":"greens","color":"lettuce","count":14},
 {"kind":"slices","color":"cucumber","accent":"#E8F0C8","count":6,"size":0.9},
 {"kind":"cubes","color":"tomato","count":10,"size":1.3},{"kind":"rings","color":"red-onion","count":4},
 {"kind":"balls","color":"olive","count":6,"size":0.5},{"kind":"crumble","color":"feta","count":20,"size":1.4}]}
```
Salad.

```json
{"view":"top","vessel":"bowl","hot":true,"components":[
 {"kind":"liquid","color":"pumpkin-soup","swirl":"cream"},
 {"kind":"cubes","color":"croutons","count":7,"place":"edge","size":1.4},
 {"kind":"sprinkle","color":"black-pepper","count":30},{"kind":"leaves","color":"chives","count":6,"size":0.9}]}
```
Smooth soup.

```json
{"view":"top","vessel":"bowl","vessel_color":"black","hot":true,"components":[
 {"kind":"liquid","color":"broth","style":"broth"},{"kind":"strands","color":"noodles","count":14,"place":"left"},
 {"kind":"egg","style":"halved","count":2,"place":"right","size":0.9},
 {"kind":"slices","color":"pork","count":2,"size":1.8,"place":"top"},
 {"kind":"rings","color":"scallion","count":10,"size":0.5,"place":"bottom"}]}
```
Ramen or pho. For pho, use rice `noodles`, `beef-rare` slices, `leaves` of basil, and a lime
`wedge`.

```json
{"view":"top","vessel":"wok","components":[
 {"kind":"strands","color":"noodles","count":26},{"kind":"shrimp","color":"shrimp","count":7},
 {"kind":"florets","color":"broccoli","count":4,"size":0.8},
 {"kind":"sprinkle","style":"seed","color":"sesame","count":40}]}
```
Stir-fry.

```json
{"view":"top","vessel":"plate","components":[
 {"kind":"egg","place":"left","size":1.1},{"kind":"strips","color":"bacon","count":3,"place":"right"},
 {"kind":"slab","color":"toast","accent":"crust","count":2,"place":"bottom","size":0.9}]}
```
Breakfast plate.

```json
{"view":"top","vessel":"bowl","vessel_color":"ceramic-blue","components":[
 {"kind":"base","color":"rice","texture":"smooth"},{"kind":"grain","color":"rice"},
 {"kind":"strips","style":"sliced","color":"chicken-roast","accent":"#6E3516","count":9,"place":"right"},
 {"kind":"cubes","color":"cucumber","count":9,"place":"top"},{"kind":"cubes","color":"tomato","count":9,"place":"bottom"},
 {"kind":"rings","color":"red-onion","count":4,"place":"left"},{"kind":"drizzle","color":"yogurt","count":2},
 {"kind":"leaves","color":"parsley","count":8},{"kind":"wedge","color":"lemon"}]}
```
Shawarma or grain bowl. For a burrito bowl, swap in `beef-seared` slices, `balls` coloured
`black-beans` (`size` 0.4), `corn` cubes (`size` 0.6) and a `sour-cream` `dollop`.

```json
{"view":"top","vessel":"square-dish","vessel_color":"terracotta","hot":true,"components":[
 {"kind":"base","color":"#D9A55A","texture":"soft"},
 {"kind":"liquid","color":"maple","place":"edge","style":"broth"},
 {"kind":"dollop","style":"scoop","color":"ice-cream","place":"right","size":2}]}
```
Pudding cake (pouding chômeur), cobbler or self-saucing pudding. For brownies, use a
`chocolate-sponge` base, no liquid, and a `crumble` of `nuts`; for a fruit crumble, a golden
`crumble` topping (`size` 2) over a `base`, with the cooked fruit's colour as a `liquid` at the
`edge` (`caramel` for apples, `blueberry` or `raspberry` for berries; not `apple`, which is the
green skin).

```json
{"view":"side","vessel":"plate","layers":[
 {"kind":"bun-bottom","color":"bread"},{"kind":"patty","color":"beef-seared","h":28},
 {"kind":"cheese","color":"cheddar"},{"kind":"layer","color":"tomato","h":8},
 {"kind":"lettuce","color":"lettuce"},{"kind":"bun-top","color":"bread","accent":"sesame"}]}
```
Burger. For a sandwich, use `toast` layers.

```json
{"view":"side","vessel":"stand","layers":[
 {"kind":"sponge","color":"chocolate-sponge","h":38},{"kind":"layer","color":"frosting","h":12},
 {"kind":"sponge","color":"chocolate-sponge","h":38},{"kind":"cream","color":"frosting","h":14},
 {"kind":"drip","color":"chocolate","h":8}],"toppers":[{"kind":"berry","color":"raspberry","count":3}]}
```
Layer cake.

```json
{"view":"side","vessel":"plate","layers":[
 {"kind":"pancake","color":"pancake","w":0.8},{"kind":"pancake","color":"pancake","w":0.82},
 {"kind":"pancake","color":"pancake","w":0.78},{"kind":"drip","color":"maple","w":0.8,"h":6}],
 "toppers":[{"kind":"berry","color":"blueberry","count":3}]}
```
Pancakes.

```json
{"view":"side","vessel":"glass","layers":[
 {"kind":"liquid","color":"smoothie-berry","h":150},{"kind":"foam","color":"#D57FA3","h":14}],
 "toppers":[{"kind":"straw"},{"kind":"berry","color":"blueberry","count":2}]}
```
Smoothie. For a parfait, use a `jar` with stacked `layer`s of yogurt, granola and jam. For a
cold drink, add `ice` after the liquid.

```json
{"view":"side","vessel":"mug","foam":"foam","hot":true,"layers":[{"kind":"liquid","color":"latte"}]}
```
Coffee or hot chocolate.

## 4. Steps: icons, timers, "look for" swatches and step pictures

A step is `{"title", "text", "icon", "timer", "temp", "look", "tip", "warn", "scene", "image"}`.
Only `text` is required.

- **`icon`**: chop, boil, simmer, fry, bake, whisk, mix, rest, temp, heat, chill, pour, season,
  blend, grill, steam, roll, knead, serve, strain, stir, grate, measure. Everyday words map onto
  them too (sauté, sear, roast, preheat, fold, beat, drain, dice, slice, mince, melt, toast,
  broil, marinate, proof, reduce, poach, purée, garnish, plate...). An unknown word draws a
  chef's hat.
- **`timer`**: seconds (`600` = 10 minutes), for any fixed wait. Tapping starts a countdown that
  beeps and vibrates. Several timers can run at once, and they show in a bar at the bottom.
- **`temp`**: a target as text, both units: `"74 °C (165 °F) in the thickest part"`.
- **`look`**: `{"color": ..., "label": ...}` or a list of them. This is the "what it should look
  like" swatch. Make the label concrete and sensory: "pale gold, never brown", "deep amber like
  maple syrup", "glossy, coats the spoon".
- **`tip`**: the small trick. **`warn`**: a safety warning in red ("hot oil spits: lower the food
  away from you").
- **`scene`**: a small drawing of the pan or bowl at this stage, using the same spec as `dish`.
  Use it on the two or three steps where the look matters most: onions at the right colour, the
  sauce thickened, the dough after rising. Don't put one on every step.
- **`image`**: `{"src", "kind", "caption"}` for an AI picture or the person's own photo
  (section 5). It replaces the scene.

### Colour cues that help most

| Stage | Colour name or hex | Label idea |
|---|---|---|
| Onions sweated | `onion` | Soft and translucent, no colour |
| Onions golden | `onion-golden` | Soft, golden at the edges |
| Onions caramelised | `#8A4B22` | Deep brown and jammy |
| Garlic just cooked | `garlic-golden` | Pale gold and fragrant. Brown means bitter |
| White roux | `#EBD9A6` | Pale, smells like cooked pastry |
| Blond roux | `#D9B26F` | Peanut-butter colour |
| Brown or dark roux | `#7A4A24` | Milk chocolate to dark chocolate |
| Caramel | `caramel` | Amber like maple syrup |
| Seared meat | `beef-seared` | Deep brown crust, not grey |
| Golden crust (bread, pastry, fried food) | `#C98A3E` | Deep golden brown |
| Butter browned | `#B07A3A` | Hazelnut brown, nutty smell, brown specks |
| Water at a simmer | `#D6E6EE` | Small bubbles breaking gently |
| Water at a rolling boil | `#D6E6EE` | Big bubbles that don't stop when stirred |
| Tomato sauce reduced | `tomato-sauce` | Thick; a spoon drawn through leaves a trail |
| Custard thickened | `custard` | Coats the back of a spoon; a finger line stays clean |

Use a cue together with a temperature or time, never instead of a safety temperature.

## 5. Pictures from an image generator

The drawing shows the idea. A realistic picture helps when the person wants to see the real
thing.

- **Only with a connected image tool**, and only after asking if it costs them credits or money.
  One picture of the finished dish is usually enough. Key stages (up to three) only if they ask.
- **Write the prompt from the recipe**, so the picture matches what they'll make: the vessel,
  every visible ingredient and garnish actually in the recipe and nothing that isn't, realistic
  portion size, natural home-kitchen light. Use a 45-degree angle for plated food, or top-down
  for bowls and flat dishes. No text, logos or hands unless asked. Example: "Home-cooked
  spaghetti al pomodoro in a white ceramic bowl, glossy red tomato sauce clinging to the pasta,
  torn fresh basil leaves and finely grated parmesan on top, natural window light, wooden table,
  45-degree angle, realistic food photography, no text".
- **Save it next to the recipe JSON** and set `"photo": {"src": "dish.jpg", "kind": "ai", "alt":
  "..."}`. A step picture goes in that step's `image` the same way. `make_card.py` embeds the
  file so the card stays self-contained. Keep each image under about 1 MB (about 1200 px wide
  is plenty).
- **Label it truthfully.** `"kind": "ai"` makes the card say "AI illustration of the expected
  result. Yours will look a little different." Use `"kind": "real"` only for a real photo, such
  as one the person took. The script sets any unlabelled image to `ai`.
- **Never** generate a picture presented as the person's own result, a customer's photo, a
  review, or a famous restaurant's dish.
- **Real photos:** the card's "See real photos of this dish" link opens an image search for
  `photo_search` (or the title). Make it specific: "spaghetti al pomodoro" beats "pasta".

## 6. Building and handing over the card

1. Write the JSON to a file (the working folder, or a temporary folder for one-off cards).
2. `python3 scripts/make_card.py recipe.json -o <dish-name>.html`. Fix any `error:` lines, and
   read the `warning:` lines (unknown colour names and kinds are skipped).
3. **Look at it if you can** (open it in a browser tool or render a screenshot): does the drawing
   read as the dish? Is anything missing?
4. Hand it over in the best way the environment allows:
   - A tool that publishes or previews HTML (an artifact or page tool): publish the file and give
     the link.
   - A file the person can download: say "open it in any browser". On a phone, it works offline
     once saved, and Cook mode keeps the screen awake.
   - In chat only: give the recipe as text with **Look for:** lines, and mention the card.
5. In the message, say in one or two lines what they're making, the total time, and anything to
   start early. Don't paste the whole recipe again under a card that already shows it.

**Changing a card:** edit the JSON and rebuild. Never hand-edit the HTML.

**Languages:** set `"lang": "fr"` for French labels (Quebec French: "Portions", "Préparation",
"Mode cuisine"). For any other language, write the recipe in that language and pass `labels`
for the interface words.
