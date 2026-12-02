"""Funniest One-Line Programmer Horoscope (rev2, tournament winner).

Entry for make.fun bounty "Funniest One-Line Programmer Horoscope"
(u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7). The entry text is
124 characters: a forecast that a stranger will approve your pull request
at 2 a.m., and the stranger turns out to be you, signed in from a laptop
you sold in 2023.
"""

import os

TEXT = "Your horoscope says a stranger will approve your pull request at 2 a.m. It is you, signed in from a laptop you sold in 2023."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
