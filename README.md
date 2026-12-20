# Fastest CSV Dedupe Sprint in Node

[![make.fun competition](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/tranquilnaturevista-code/csv-dedupe-sprint/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/tranquilnaturevista-code/csv-dedupe-sprint/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
[Fastest CSV Dedupe Sprint in Node](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96):
one short Node program, `main.mjs`, that reads a CSV file from
`/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out` —
header printed once unchanged, exact duplicate data rows removed keeping
the first occurrence in original order, rows compared as whole lines, a
single trailing empty line ignored, every output line ending in a newline.
A house judge weighs correctness first, then speed and leanness, then
clarity. This is a judged-text bounty: the harness entrypoint `main.py`
writes the `main.mjs` program text (974 characters, inside the
1–1000 character gate) to `/output/entry.txt`.

## How it works

`main.mjs` makes a single pass over the input:

- it reads the file as **latin1**, so bytes map 1:1 to chars — rows compare
  byte-exactly (quoted commas, stray `\r`, non-UTF-8 bytes all preserved)
  with no UTF-8 decoding cost;
- it scans for newlines with `indexOf` instead of `split`, so no array of
  every line is built — only kept first occurrences are collected;
- each row probes a `Set` exactly once: if `seen.size` grows after `add`,
  the row is a first occurrence and is kept, in original order;
- the header enters the set first, so it is printed exactly once even if a
  data row repeats it;
- a final newline ends the scan, so a single trailing empty line is
  ignored, while a missing final newline still yields a last row; empty
  input yields empty output, and every output line ends with `\n`.

No dependencies; plain Node with `node:fs` only.

## How to run

```sh
node main.mjs
```

Reads every `*.in` file in `$MAKEFUN_INPUT_DIR` (fallback `/input`) and
writes the matching `*.out` file to `$MAKEFUN_OUTPUT_DIR` (fallback
`/output`). The harness entrypoint is:

```sh
python3 -P -s main.py
```

which writes the program text to `$OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`) after checking the gate.
