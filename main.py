#!/usr/bin/env python3
"""Kitchen perfumery inspired by Good Girl's public notes.

Only the published notes are used: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao, vanilla.
Grams are given for a small 30 g beginner batch in
perfumer's alcohol, with mixing order (base first),
a two-week cure, and patch-test safety, under 1000
characters so a beginner can follow it at a glance.
"""

import os

LIMIT = 1000
LINE = (
    "Good Girl-inspired kitchen perfume (30 g batch): perfumer's "
    "alcohol 24 g; vanilla extract 2.0 g, cacao absolute 1.2 g, "
    "tonka bean absolute 0.8 g, coffee absolute 0.7 g, jasmine "
    "sambac absolute 0.5 g, tuberose absolute 0.4 g, bitter almond "
    "oil 0.4 g. Steps: warm the alcohol gently, stir in vanilla, "
    "cacao and tonka until dissolved, add coffee, then the florals, "
    "almond last; bottle in dark glass, shake daily. Cure 14 days "
    "in a cool dark place, then rest 2 days. Safety: patch-test a "
    "drop on the inner elbow for 24 h before wearing; keep off "
    "broken skin and away from flame; inspired-by only, not the "
    "original fragrance."
)


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 21: grams re-added to a 30 g batch and
# the cure time double-checked; output unchanged.
