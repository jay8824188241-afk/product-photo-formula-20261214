#!/usr/bin/env python3
"""Emit a reusable product-photo prompt formula with one worked example.

The entry is assembled from labelled photographic slots so a seller can
swap only the bracketed words.  A small self-check guards the contest
gate (780 characters, under 120 words) before anything is written.
"""

import sys
from pathlib import Path

GATE_CHARS = 780
WORD_LIMIT = 120

FORMULA_SLOTS = (
    "FORMULA (swap only brackets): Studio e-commerce photo of "
    "[PRODUCT+color/material/finish], centered 1:1 crop, fills 80% of frame, "
    "[ANGLE: 45° three-quarter], [LENS: 85mm, f/8, sharp throughout], "
    "[BACKGROUND: seamless matte-white sweep], [SURFACE: pale smooth "
    "stone], [LIGHTING: big softbox left, white fill right, faint rim "
    "light], [PROP: none/one scale prop], [STYLE: premium catalog, "
    "true color, soft shadow]; no text, hands, logos, clutter."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of matte sage ceramic mug, "
    "centered 1:1 crop, fills 80% of frame, 45° three-quarter, 85mm f/8 sharp "
    "throughout, seamless matte-white sweep, pale smooth stone, big "
    "softbox left, white fill right, faint rim light, no prop, "
    "premium catalog, true color, soft shadow; no text, hands, "
    "logos, clutter."
)


def build_entry() -> str:
    return f"{FORMULA_SLOTS}\n{EXAMPLE}"


def check_gate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > GATE_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_CHARS}")
    words = len(text.split())
    if words >= WORD_LIMIT:
        raise ValueError(f"entry is {words} words, limit is under {WORD_LIMIT}")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    entry = build_entry()
    check_gate(entry)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} chars / {len(entry.split())} words to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
