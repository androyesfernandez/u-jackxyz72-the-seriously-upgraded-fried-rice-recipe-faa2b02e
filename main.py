#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry.

Writes the winning fried rice recipe to /output/entry.txt.
Deterministic, no network, no input files, no dependencies.
"""

import os

ENTRY = "GOCHUJANG-HONEY KIMCHI FRIED RICE (serves 2). Gochujang-honey glaze makes it glossy, spicy-sweet and savoury, sour kimchi cutting through. Sauce: 2 tbsp gochujang, 1 tbsp soy, 1 tbsp honey, 1 tsp sesame oil, 1 tsp rice vinegar. Protein: 150g pork belly, diced. Veg: 120g kimchi (or sauerkraut), chopped; 3 spring onions. Egg: 2, beaten. Aromatics: 3 sliced garlic cloves; 1 tbsp grated ginger. 1) High, 1 tbsp oil; pork 4 min till crisp-edged, drain fat. 2) Garlic, ginger 30 sec. 3) Kimchi 2 min till its liquid evaporates. 4) Add 400g day-old rice, high 3 min; press flat, leave 1 min for char. 5) Sauce, toss 2 min till glossy red. 6) Egg ribbons: pour in on high, wait 20 sec, fold in; onions on top. Variations: swap pork for 150g halloumi; add a fried egg and nori. Tips: 1) Cold day-old rice only; fresh rice clumps. 2) Fry kimchi till its liquid evaporates, or the rice steams soggy. 3) Hottest wok, small batches; leave rice still a full minute for smoky char. Serve with extra kimchi."
# The gate wants 1 to 1000 characters, not only whitespace: this recipe is
# 994 characters with no trailing newline, so it is written verbatim.


def main() -> None:
    # The entry must be written verbatim: no trailing newline, so the
    # file holds exactly the recipe text and nothing else.
    assert not ENTRY.endswith("\n")
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
