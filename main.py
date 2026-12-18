#!/usr/bin/env python3
"""Write the entry text (the main.mjs CSV dedupe program) to entry.txt."""
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "entry.txt"), "rb") as fh:
    text = fh.read()
assert 1 <= len(text.decode("utf-8")) <= 1000  # gate: 1-1000 UTF-8 chars
out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
    fh.write(text)
