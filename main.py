#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. -- Pip entry.
Writes one line to /output/entry.txt (gate: 1..160 UTF-8 characters).
The light saw it, the dog lawyered up, the spoon said nothing.
"""
import os
import sys
from pathlib import Path

LINE = "At 3 a.m. I watched him eat Maya's labeled tiramisu 'to level the edge'; by breakfast he'll blame the dog, who has already hired the spoon as counsel."
LIMIT = 160


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > LIMIT:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
