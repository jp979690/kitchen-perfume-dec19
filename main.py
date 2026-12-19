#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe for beginners.

Built only from the publicly known notes: black coffee, vanilla,
white flowers (jasmine, orange blossom), pear, pink pepper,
patchouli and cedar. Grams are for a small 30 g batch.
"""
import os

TEXT = (
    "Midnight Roast, a 30 g beginner batch inspired by Black Opium's public "
    "notes. Weigh into a clean glass bottle: perfumer's alcohol 24.0 g, "
    "vanilla absolute (10% dilution) 1.8 g, coffee absolute (10%) 1.2 g, "
    "jasmine absolute (10%) 0.9 g, orange blossom absolute (10%) 0.6 g, "
    "pear ester accord 0.5 g, pink pepper essential oil 0.3 g, patchouli "
    "essential oil 0.4 g, cedarwood essential oil 0.3 g. Add the absolutes "
    "and oils to the alcohol, swirl gently (never shake hard), cap, and "
    "rest it dark and cool for 14 days, swirling once a day; then chill "
    "24 hours, filter through a coffee filter into a spray bottle, and "
    "cure 7 more days before wearing; label the bottle with the date. "
    "Safety: patch-test on the inner elbow and wait 24 hours, keep off "
    "broken skin and out of eyes, never "
    "ingest, keep away from flame while making it, and skip it if you are "
    "pregnant or sensitive to fragrance allergens."
)

# Gate: 1..1000 characters including the trailing newline.
assert len(TEXT) + 1 <= 1000


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
