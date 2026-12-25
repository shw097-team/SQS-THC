#!/usr/bin/env python3
"""Build ckrs/source-manifest.json from the Phase-2 corpus inventory."""

from __future__ import annotations

import json
import re
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
INV_PATH = RUN / "evidence" / "corpus-inventory.json"
OUT = RUN / "ckrs" / "source-manifest.json"

DELIVERABLES = [
    RUN / "ckrs" / "research-report.md",
    RUN / "lanes" / "l1-upgrade-intent" / "lane-report.md",
    RUN / "lanes" / "l2-tech-selection" / "lane-report.md",
    RUN / "lanes" / "l3-upgrade-blueprint" / "lane-report.md",
    RUN / "patch" / "phase1-to-phase2-delta.md",
    RUN / "patch" / "decision-register.md",
    RUN / "replacement" / "sw-of-fhs-to-aes-upgrade-matrix.md",
    RUN / "tools" / "external-tool-evidence.md",
]

ROOT_NAMES = ["R3_UPGRADE_PLAN", "R0_PRIOR_RESEARCH", "R6_SWOF_ARCHIVE", "R1_SQS_THC", "R2_DESIGN_INTENT"]
LOC_RE = re.compile(r"(" + "|".join(ROOT_NAMES) + r")/([^`\n\r]+?):L\d+")


def main() -> int:
    inv = json.loads(INV_PATH.read_text(encoding="utf-8"))
    files = inv["files"]
    known = {r["canonical_locator"] for r in files}
    cited: set[str] = set()
    if (RUN / "ckrs" / "research-report.md").exists():
        lv = RUN / "evidence" / "locator-validation.json"
        # locator-validation stores only counts; scan deliverables directly.
        for p in DELIVERABLES:
            if not p.exists():
                continue
            text = p.read_text(encoding="utf-8-sig", errors="replace")
            for m in LOC_RE.finditer(text):
                key = f"{m.group(1)}/{m.group(2).strip()}"
                if key in known:
                    cited.add(key)
    roots = []
    for root_id, meta in inv["source_roots"].items():
        rows = [r for r in files if r["source_root_id"] == root_id]
        roots.append({
            "root_id": root_id,
            "path": meta["root"],
            "files": meta["file_count"],
            "bytes": meta["bytes"],
            "lines": meta["lines"],
            "cited_files": sorted(r["rel_path"] for r in rows if r["canonical_locator"] in cited),
        })
    sources = []
    for r in files:
        sources.append({
            "source_id": r["canonical_locator"],
            "root_id": r["source_root_id"],
            "rel_path": r["rel_path"],
            "sha256": r["sha256"],
            "bytes": r["bytes"],
            "lines": r["lines"],
            "encoding_detected": r.get("encoding_detected"),
            "first_h1": r.get("first_h1"),
            "cited_in_canonical_deliverable": r["canonical_locator"] in cited,
        })
    manifest = {
        "schema_version": 1,
        "kind": "CKRS_SourceManifest",
        "scope_id": inv["scope_id"],
        "created_from": "evidence/corpus-inventory.json",
        "totals": {
            "files": inv["totals"]["files"],
            "bytes": inv["totals"]["bytes"],
            "lines": inv["totals"]["lines"],
            "unique_sha256": inv["totals"]["unique_sha256"],
            "duplicate_groups": len(inv.get("duplicate_groups", [])),
            "cited_distinct_files": len(cited),
        },
        "roots": roots,
        "sources": sources,
        "duplicate_groups": inv.get("duplicate_groups", []),
        "limitations": [
            "Inventory covers file presence/hash/lines/headings/keyword counts only.",
            "Citation flag is derived from portable locator text in main deliverables; it is not a semantic coverage metric.",
            "Duplicate SHA-256 groups are listed and are not independent origins.",
            "R3_UPGRADE_PLAN has zero literal occurrences of AES, CKRS or PA-ASES; the AES/CKRS replacement is a Phase-2 inference, not an R3 decision.",
        ],
    }
    OUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "files": len(sources), "cited": len(cited), "out": str(OUT)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
