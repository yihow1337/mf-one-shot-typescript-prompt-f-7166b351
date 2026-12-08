#!/usr/bin/env python3
"""Write the competition artifact (entry.txt) to the output directory.

The artifact is the prompt formula a developer hands an AI coding agent to
ship a clean, zero-bug TypeScript app in one pass. The text lives in the
sibling file entry.txt so the formula is the single source of truth; this
program just copies those exact bytes to $MAKEFUN_OUTPUT_DIR (or /output),
producing identical output on every run.
"""
from pathlib import Path
import os


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    text = source.read_text(encoding="utf-8")

    # Practice what the formula preaches: verify before shipping. The gate
    # accepts UTF-8 text of 1-1000 characters that is not only whitespace.
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError(f"entry.txt violates the gate: {len(text)} chars")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
