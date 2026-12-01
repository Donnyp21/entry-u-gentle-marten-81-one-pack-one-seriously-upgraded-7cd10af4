"""One Pack, One Seriously Upgraded Bowl — a complete upgraded recipe
for ONE pack of instant noodles, 1000 characters or fewer: exact
amounts for broth boost, protein, vegetables, egg and toppings, timed
steps with heat levels, two variations, three tips.

v1: Smoky Miso Butter Ramen. The inventive turn is miso whisked in
off the boil plus chilli crisp and lime — savoury depth, heat and acid
layered over the pack's own flavour, no cheese slice, no soy sauce.

REVISION (v1 -> v2): two real fixes. (1) The title promised butter
the recipe never used — 1 tsp butter now joins the broth boost.
(2) Cooking order: miso was whisked in first and then boiled with
the chicken, which kills its aroma — now the chicken and noodles
cook first and the miso + butter go in off the heat at the end,
where they belong. Tip 1 updated to match.
"""

import os

RECIPE = (
    "Smoky Miso Butter Ramen — one pack instant noodles. Broth boost: "
    "1 tbsp white miso, 1 tsp butter, 1 tsp sesame oil, 1 tsp chilli "
    "crisp, 1/2 tsp sugar, juice of 1/2 lime. Protein: 80g thin-sliced "
    "chicken thigh. Vegetables: 60g mushrooms, 40g spinach. Egg: "
    "1 soft egg. Toppings: 1 spring onion, 1 tsp toasted sesame seeds. "
    "1. Boil 400ml water; simmer chicken 3 min on medium-high heat. "
    "2. Add noodles, cook 2 min, add mushrooms 1 min. "
    "3. Off heat, whisk in miso and butter until melted, stir in "
    "spinach 30 sec. "
    "4. Rest 1 min, top with halved egg, spring onion, sesame. "
    "Variations: swap chicken for 100g firm tofu + 1 tsp peanut butter; "
    "swap lime for 1 tbsp rice vinegar + pickled ginger. "
    "Tips: 1. Never boil miso — it kills the aroma. "
    "2. Cook noodles 30 sec short; they finish in the hot broth. "
    "3. Eat at once — noodles drink broth fast."
)

assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
assert RECIPE.strip() == RECIPE

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(f"wrote entry ({len(RECIPE)} chars)")
