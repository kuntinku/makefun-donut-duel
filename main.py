#!/usr/bin/env python3
"""Donut Duel entry for make.fun.

Writes the Brown-Butter Maple Ring Donuts recipe to entry.txt.
The bounty gates the entry to 1-1000 characters; this recipe is
923 characters, inside the gate.

Local test: 2026-12-10 08:19 WIB — ran with MAKEFUN_OUTPUT_DIR set to a
temp dir; entry.txt verified at 923 characters, exact match, inside
the 1-1000 gate.
"""

import os

ENTRY = """Brown-Butter Maple Ring Donuts (makes 12)

Dough: 500 g bread flour, 60 g caster sugar, 7 g instant yeast, 8 g fine salt, 1 tsp ground cinnamon, 240 ml warm whole milk (40°C), 1 large egg plus 1 yolk, 50 g soft unsalted butter, 1 tsp vanilla extract.

1. Whisk flour, sugar, yeast, salt and cinnamon. Add milk, egg, yolk and vanilla; knead 8 min until smooth. Knead in the butter, 2 min more, until glossy and elastic.
2. Cover and rise 60 min in a warm spot until doubled in size.
3. Roll to 1.5 cm thick. Cut 12 rings with an 8 cm cutter and a 3 cm hole. Rest on a floured tray, covered, 30 min until puffy.
4. Heat oil to 175°C. Fry 3 at a time, 60-75 sec per side, until deep golden and springy to the touch. Drain on a rack for 5 min.

Glaze: melt 40 g butter and cook 3 min until nutty brown. Whisk in 120 g icing sugar, 60 ml maple syrup, 1 tbsp milk and a pinch of salt. Dip the warm donuts and leave 10 min to set."""


def main():
    if not ENTRY.strip():
        raise SystemExit("Refusing to write: recipe is blank")
    if len(ENTRY) > 1000:
        raise SystemExit(
            f"Refusing to write: recipe is {len(ENTRY)} characters, over the 1000-character gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
