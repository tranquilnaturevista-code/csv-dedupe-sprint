#!/usr/bin/env python3
"""Fastest CSV Dedupe Sprint in Node - entry program.

This is a judged-text bounty: the harness runs this program, which
writes the entered Node program (main.mjs, kept byte-identical in
this repo) to /output/entry.txt for the house judge. The gate is
UTF-8 text of 1-1000 characters, not only whitespace.

The Node program dedupes in a single pass: it scans the input with
indexOf instead of splitting, reads it as latin1 so bytes map 1:1
to chars and rows compare exactly with no UTF-8 decode, probes a
Set once per row (size growth means first occurrence), seeds the
header first so it prints exactly once, ignores a single trailing
empty line (a final newline ends the scan), and ends every output
line with a newline.
"""

import os
import sys

ENTRY = "// One-pass CSV dedupe: exact lines, first occurrence wins.\nimport{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';\nconst inDir=process.env.MAKEFUN_INPUT_DIR??'/input';\nconst outDir=process.env.MAKEFUN_OUTPUT_DIR??'/output';\nmkdirSync(outDir,{recursive:true});\nfor(const name of readdirSync(inDir)){\n if(!name.endsWith('.in'))continue;\n // latin1: bytes map 1:1 to chars, so rows compare exactly.\n const text=readFileSync(`${inDir}/${name}`,'latin1');\n const seen=new Set(),kept=[]; // header first: printed once\n let start=0;\n while(start<text.length){\n  const nl=text.indexOf('\\n',start),end=nl<0?text.length:nl;\n  const line=text.slice(start,end),size=seen.size;\n  seen.add(line); // one Set probe per row; growth = first occurrence\n  if(seen.size>size)kept.push(line);\n  if(nl<0)break;\n  start=nl+1; // final newline ends loop: no trailing empty row\n }\n writeFileSync(`${outDir}/${name.slice(0,-3)}.out`,\n  kept.length?kept.join('\\n')+'\\n':'','latin1');\n}"


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 1000:
        print("entry fails the 1-1000 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, "rb") as handle:
        if handle.read() != ENTRY.encode("utf-8"):
            print("entry on disk differs from ENTRY", file=sys.stderr)
            return 1
    print("Wrote entry.txt: %d characters" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
