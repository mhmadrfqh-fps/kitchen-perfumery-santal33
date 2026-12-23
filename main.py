#!/usr/bin/env python3
"""Write the Kitchen Perfumery formula entry to /output/entry.txt."""

import os

ENTRY = """Inspired-by Santal 33 (not the original). 10.00 g concentrate, 0.01 g scale.
TOP 0.80 g: bergamot FCF EO 0.40, cardamom EO 0.30, violet leaf abs. 0.10.
HEART 3.00 g: Iso E Super 1.50, Atlas cedarwood EO 0.80, cypriol EO 0.50, iris butter 0.20.
BASE 6.20 g: sandalwood EO 2.00, Ebanol 1.30, Javanol 0.90, ethylene brassylate 1.00, Ambrofix 0.70, Suederal LT leather 0.30.
Sandalwood trio = 42%: creamy wood leads; cardamom/violet lift, cypriol (papyrus-like) + leather give dry smoke, musk softens.
Dilute 20%: +40.00 g perfumer's alcohol (96%) = 50.00 g parfum. Dissolve Ambrofix, brassylate and iris in the alcohol at 35-40 C, cool, stir in base, then heart, then top. Amber bottle, dark/cool: macerate 3 weeks (shake daily week 1), rest 48 h, paper-filter if hazy.
Safety: patch-test 1 spray inner elbow, wait 24-48 h; stop if red/itchy. Not on broken skin/eyes; flammable until dry; keep from children. Check supplier SDS/IFRA limits; label date + ingredients.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
