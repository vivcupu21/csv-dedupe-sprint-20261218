# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=csv-dedupe-sprint-20261218)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/vivcupu21/csv-dedupe-sprint-20261218/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=csv-dedupe-sprint-20261218)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/vivcupu21/csv-dedupe-sprint-20261218/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=csv-dedupe-sprint-20261218)

Entry for the make.fun bounty **Fastest CSV Dedupe Sprint in Node**.

`entry.txt` holds the entry text: one short Node program, `main.mjs`, that
reads each CSV at `/input/<id>.in` and writes the deduplicated CSV to
`/output/<id>.out` — header printed once unchanged, exact duplicate data
rows removed keeping the first occurrence in original order, rows compared
as whole lines, a single trailing empty line ignored, every output line
ending in a newline. One pass with a `Set` of whole-line keys: O(1) lookup
per row, no dependencies.

`main.py` (stdlib only) writes that stored text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` for the harness gate (UTF-8, 1–1000 chars).
