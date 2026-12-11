#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The recipe is a single fixed text: it runs with no arguments, no network,
no randomness, so two runs write byte-identical output.
"""

import os

RECIPE = """Baccarat Rouge 540, at home \u2014 inspired-by EDP, 10 ml

Shop at Perfumer's Apprentice or Pell Wall: absolutes, ambroxan crystals, perfumer's alcohol, a 10 ml amber spray bottle. Use 10% dilutions in alcohol for everything except ambergris tincture (3%). Warm alcohol gently to dissolve ambroxan crystals.

Concentrate, 100 drops \u2248 5 ml \u2014 base first, then heart, top last, swirl after each: fir balsam 12, cedarwood Virginia 12, ethyl maltol 12, oakmoss 4; amberwood 18, ambroxan 24, ambergris 4; jasmine 10, saffron 4.

Dilute 2 ml concentrate (40 drops) with 8 ml perfumer's alcohol: 10 ml at 20%, EDP strength.

Macerate 4 weeks in a cool dark cupboard, shaking weekly. Ready when the sharp alcohol edge fades and the scent turns smooth, sweet-amber, faintly smoky on a blotter.

Wear 2 sprays on warm pulse points after a patch test; lasts 8\u201312 hours. Store in amber glass, cool and dark, use within a year. Oakmoss stays a trace for IFRA limits; saffron stays low because it stains and dominates."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
