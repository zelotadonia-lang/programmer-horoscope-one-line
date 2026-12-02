"""Funniest One-Line Programmer Horoscope.

Entry for make.fun bounty "Funniest One-Line Programmer Horoscope"
(u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7). The entry text is
130 characters: a full-moon forecast for a programmer on call, whose 3 a.m.
page comes from a service retired in April, twice.
"""

import os

TEXT = "A full moon rises over your on-call shift: the 3 a.m. page will be for a service you retired in April, and it will page you twice."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
