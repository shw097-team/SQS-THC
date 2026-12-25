#!/usr/bin/env python3
"""Normalize text artifacts in this run directory to LF (binary .db untouched)."""

from __future__ import annotations

from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
TEXT_EXT = {".md", ".json", ".csv", ".tsv", ".py", ".txt", ".jsonl", ".yaml", ".yml", ""}
SKIP_NAMES = {".gitattributes"}


def main() -> int:
    changed = 0
    for p in sorted(RUN.rglob("*")):
        if not p.is_file() or ".git" in p.parts:
            continue
        if p.name in SKIP_NAMES or p.suffix.lower() == ".db":
            continue
        if p.suffix.lower() not in TEXT_EXT:
            continue
        data = p.read_bytes()
        new = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        if new != data:
            p.write_bytes(new)
            changed += 1
    print(f"normalized {changed} files to LF under {RUN}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
