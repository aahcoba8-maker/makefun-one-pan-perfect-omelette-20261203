"""One Pan, One Perfect Omelette — entry writer.

Writes a single complete omelette recipe as plain text to
``<output>/entry.txt`` (``MAKEFUN_OUTPUT_DIR`` when set, else ``/output``).
Deterministic, stdlib-only, no network.
"""

import os

RECIPE = """Silky Herb Omelette

Ingredients: 3 large eggs; 1 tbsp water; 1/4 tsp salt; pinch black pepper; 1 tbsp butter; 1 tbsp chives; 1 tbsp parsley; 1 tsp tarragon.

1. Whisk eggs, water, salt and pepper 30 seconds until just blended.
2. Melt butter in an 8-inch pan over medium-low heat for 1 minute until foaming.
3. Add eggs and stir gently over medium-low heat for 1 minute until soft curds form.
4. Stop stirring; tilt pan, cook 30 seconds over low heat until the top is glossy.
5. Scatter herbs over one half, fold in thirds, slide onto a plate, serve at once.

Variations: (1) Smoked salmon: 2 oz smoked salmon and 1 tsp dill with the herbs. (2) Garden: saute 1/2 cup mushrooms, 1 cup spinach and 1 garlic clove for 3 minutes, then add eggs.

Tips: (1) Low heat keeps eggs fluffy; high heat makes them dry and rubbery. (2) Pull the pan off the heat while the top still shines; it sets on the plate. (3) Salt just before whisking; the curds stay tender."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
