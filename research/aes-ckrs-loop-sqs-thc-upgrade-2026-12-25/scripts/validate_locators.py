#!/usr/bin/env python3
"""Validate portable R3/R0/R1/R2/R6 locators in Phase-2 deliverables."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
INV = json.loads((RUN / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
BY = {r["canonical_locator"]: r for r in INV["files"]}
ROOT_NAMES = "R3_UPGRADE_PLAN|R0_PRIOR_RESEARCH|R6_SWOF_ARCHIVE|R1_SQS_THC|R2_DESIGN_INTENT"
LOC_RE = re.compile(rf"(?P<root>{ROOT_NAMES})/(?P<path>[^`\n\r]+?):L(?P<start>\d+)(?:-L?(?P<end>\d+))?")


def main(paths: list[str]) -> int:
    total = invalid = abbrev = 0
    files = set()
    by_root: dict[str, int] = {}
    for arg in paths:
        p = Path(arg)
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        for m in LOC_RE.finditer(text):
            total += 1
            key = f"{m.group('root')}/{m.group('path').strip()}"
            if "…" in key or "..." in key:
                abbrev += 1
                continue
            rec = BY.get(key)
            start = int(m.group("start"))
            end = int(m.group("end") or start)
            if rec is None:
                invalid += 1
                continue
            if start < 1 or end < start or end > rec["lines"]:
                invalid += 1
                continue
            files.add(key)
            by_root[rec["source_root_id"]] = by_root.get(rec["source_root_id"], 0) + 1
    out = {
        "ok": invalid == 0,
        "schema_version": 1,
        "kind": "PHASE2_LOCATOR_VALIDATION",
        "checked_files": paths,
        "locator_occurrences": total,
        "editorial_ellipsis_skipped": abbrev,
        "valid_locator_occurrences": total - abbrev - invalid,
        "distinct_cited_source_files": len(files),
        "by_root": by_root,
        "invalid_count": invalid,
        "limitations": "Membership and line bounds only; not semantic entailment.",
    }
    (RUN / "evidence" / "locator-validation.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
