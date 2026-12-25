#!/usr/bin/env python3
"""Validate R6/R1/R2 portable locators in reports and list citation coverage."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parents[1]
INVENTORY = json.loads((RUN_DIR / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
BY_CANON = {r["canonical_locator"]: r for r in INVENTORY["files"]}
LOC_RE = re.compile(
    r"(?P<root>R6_SWOF_ARCHIVE|R1_SQS_THC|R2_DESIGN_INTENT)/(?P<path>[^`\n\r]+?):L(?P<start>\d+)(?:-L(?P<end>\d+))?"
)


def main(paths: list[str]) -> int:
    total = 0
    invalid = []
    editorial_abbreviations = 0
    cited_files = set()
    by_root = {}
    for arg in paths:
        path = Path(arg)
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        for m in LOC_RE.finditer(text):
            total += 1
            key = f"{m.group('root')}/{m.group('path').strip()}"
            if "…" in key or "..." in key:
                editorial_abbreviations += 1
                continue
            start = int(m.group("start"))
            end = int(m.group("end") or start)
            rec = BY_CANON.get(key)
            if rec is None:
                invalid.append({"source": str(path), "locator": m.group(0), "reason": "FILE_NOT_IN_INVENTORY"})
                continue
            if start < 1 or end < start or end > rec["lines"]:
                invalid.append({"source": str(path), "locator": m.group(0), "reason": f"LINE_RANGE_OUT_OF_BOUNDS max={rec['lines']}"})
                continue
            cited_files.add(key)
            by_root[rec["source_root_id"]] = by_root.get(rec["source_root_id"], 0) + 1
    result = {
        "ok": not invalid,
        "schema_version": 1,
        "kind": "LOCATOR_VALIDATION_REPORT",
        "checked_files": paths,
        "locator_occurrences": total,
        "editorial_ellipsis_abbreviations_skipped": editorial_abbreviations,
        "valid_locator_occurrences": total - len(invalid) - editorial_abbreviations,
        "distinct_cited_source_files": len(cited_files),
        "by_root": by_root,
        "invalid": invalid[:100],
        "limitations": "Checks membership, line bounds, and locator syntax only; not semantic entailment.",
    }
    out = RUN_DIR / "evidence" / "locator-validation.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
