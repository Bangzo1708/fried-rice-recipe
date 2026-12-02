"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (plain text, deterministic) to
/output/entry.txt. Stdlib only, no network, no randomness.
"""

import os

RECIPE = (
    "MISO BROWN-BUTTER FRIED RICE (1). 2 cups cold day-old rice. "
    "SAUCE: 1 tbsp white miso, 1 tbsp brown butter, 1 tbsp light soy, 1 tsp dark soy, "
    "1 tsp oyster sauce, 1 tsp sesame oil, 1/2 tsp sugar, pinch pepper. "
    "PROTEIN: 60g lap cheong, diced. VEG: 50g peas, 40g carrot. "
    "EGG: 2, beaten, pinch salt. AROMATICS: 3 garlic cloves, 15g ginger, "
    "2 spring onions. "
    "Brown butter 1 min till nutty; whisk in. "
    "Wok HIGH 2 min till smoking. 1 tbsp oil; fry lap cheong 90 sec till crisp. "
    "Push aside; scramble eggs 30 sec, remove. "
    "1 tsp oil; garlic+ginger 20 sec; peas+carrot 1 min. "
    "Add rice; press flat, leave 60 sec to char (wok hei). "
    "Sauce round edges, toss 2 min on high. "
    "Fold eggs, lap cheong, greens; toss 30 sec. "
    "VARIATIONS: (1) 80g chorizo + paprika instead; "
    "(2) veggie: 80g shiitake + extra miso. "
    "TIPS: (1) Day-old fridge-cold rice only; warm rice clumps. "
    "(2) Don't crowd the wok; small batches fry, not steam. "
    "(3) Sauce on the hot wok edge, not the rice — grains stay dry, smoky."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
