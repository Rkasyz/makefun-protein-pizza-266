#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch to /output/entry.txt (created if missing).
Standard library only. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "One kilo of pizza, 150 grams of protein - and it still eats like pizza. "
    "The dough is 250 g bread flour kneaded with 200 g Greek yogurt, so the "
    "crust alone carries 50 g of protein and bakes crisp in a home oven. "
    "A thin tomato sauce, 150 g of mozzarella and 200 g of "
    "grilled chicken breast take it the rest of the way, finished "
    "with oregano and olive oil. No protein powder, no "
    "cardboard crust: the yogurt keeps the base tender, the chicken stays "
    "juicy under the cheese, and every slice pulls and tastes like the real "
    "thing. Bake it tonight - a whole kilo, 150 g of protein, zero compromise."
)


def verify(path):
    """Re-read the written file and check the gate: UTF-8, 1-600 chars."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 600, "gate: %d chars" % len(text)
    assert text.strip() == text, "gate: leading/trailing whitespace"
    assert text == ENTRY, "gate: file differs from ENTRY literal"
    return len(text)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 600):
        raise SystemExit("entry length %d outside 1-600 gate" % len(text))
    if text != text.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    final = os.path.join(out_dir, "entry.txt")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, final)
    print("wrote %s (%d chars)" % (final, verify(final)))


if __name__ == "__main__":
    main()
