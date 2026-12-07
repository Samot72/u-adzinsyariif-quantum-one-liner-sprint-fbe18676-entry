#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny quantum line to /output/entry.txt.

The line: a quantum computer answers a love question in superposition, and
the waveform collapses the moment the read receipt is observed.
"""

import os
from pathlib import Path

LINE = (
    "I asked the quantum computer if it loved me. It said yes and no at the "
    "same time \u2014 then collapsed into 'it's complicated' the moment I "
    "looked at the read receipt."
)

# Sealed gate for this competition: 1 to 280 characters.
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {entry}")


if __name__ == "__main__":
    main()
