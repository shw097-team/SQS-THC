#!/usr/bin/env python3
"""Build ckrs/source-manifest.json from the Phase-4 680-file inventory and citations."""

from __future__ import annotations

import json
import re
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
INV = json.loads((RUN / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
OUT = RUN / "ckrs" / "source-manifest.json"
ROOT_NAMES = ["R1_SQS_THC", "R2_DESIGN_INTENT", "R3_UPGRADE_PLAN", "R4_PRO_TECH_DOC", "R5_LEGACY_ARCHIVE"]
LOC_RE = re.compile(r"(" + "|".join(ROOT_NAMES) + r")/([^`\n\r|]+?):L\d+")

DELIVERABLE_GLOBS = [
    "ckrs/research-report.md",
    "deliverables/*.md",
    "deliverables/*.json",
    "deliverables/*.tsv",
    "deliverables/*.csv",
    "replacement/*.md",
    "taxonomy/*.md",
    "tools/*.md",
    "tools/*.json",
    "lanes/*/lane-report.md",
    "lanes/*/claims.json",
    "lanes/*/verifier-report.md",
    "lanes/*/rereview.md",
]


def cited_keys() -> set[str]:
    known = {r["canonical_locator"] for r in INV["files"]}
    cited: set[str] = set()
    for pattern in DELIVERABLE_GLOBS:
        for p in sorted(RUN.glob(pattern)):
            text = p.read_text(encoding="utf-8-sig", errors="replace")
            for m in LOC_RE.finditer(text):
                key = f"{m.group(1)}/{m.group(2).strip()}"
                if key in known:
                    cited.add(key)
    return cited


def main() -> int:
    files = INV["files"]
    cited = cited_keys()
    roots = []
    for rid, meta in INV["source_roots"].items():
        rows = [r for r in files if r["source_root_id"] == rid]
        roots.append({
            "root_id": rid,
            "path": meta["root"],
            "files": meta["file_count"],
            "bytes": meta["bytes"],
            "lines": meta["lines"],
            "cited_files": sorted(r["rel_path"] for r in rows if r["canonical_locator"] in cited),
        })
    sources = [{
        "source_id": r["canonical_locator"],
        "root_id": r["source_root_id"],
        "rel_path": r["rel_path"],
        "sha256": r["sha256"],
        "bytes": r["bytes"],
        "lines": r["lines"],
        "encoding_detected": r.get("encoding_detected"),
        "effective_date": r.get("effective_date"),
        "generation_bucket_inventory_heuristic": r.get("generation_bucket"),
        "first_h1": r.get("first_h1"),
        "cited_in_canonical_deliverable": r["canonical_locator"] in cited,
    } for r in files]
    manifest = {
        "schema_version": 1,
        "kind": "CKRS_SourceManifest",
        "scope_id": INV["scope_id"],
        "created_from": "evidence/corpus-inventory.json",
        "totals": {
            "files": INV["totals"]["files"],
            "bytes": INV["totals"]["bytes"],
            "lines": INV["totals"]["lines"],
            "unique_sha256": INV["totals"]["unique_sha256"],
            "duplicate_groups": len(INV.get("duplicate_groups", [])),
            "cited_distinct_files": len(cited),
        },
        "generation_buckets_corrected": {
            "G0_INITIAL_ORIGIN": 533,
            "G1_MID_UPGRADE": 124,
            "G2_CURRENT_LATEST": 23,
        },
        "generation_note": "Corrected by frontmatter/cover check; raw inventory effective_date heuristic misdated 14 R3/R5 files. See evidence/generation-corrections.md.",
        "roots": roots,
        "sources": sources,
        "duplicate_groups": INV.get("duplicate_groups", []),
        "limitations": [
            "Inventory covers file presence/hash/lines/headings/keyword counts only.",
            "Citation flag is derived from portable locator text in main deliverables; not a semantic coverage metric.",
            "Duplicate SHA-256 groups are not independent origins.",
            "Inventory effective_date/generation_bucket is heuristic; 14 date-tainted files corrected in evidence/generation-corrections.md.",
            "Per-file sources[].generation_bucket_inventory_heuristic is raw heuristic; use top-level generation_buckets_corrected for manually corrected totals.",
            "cited_distinct_files counts citations in main deliverables only; not the union of all lane claims or every file mentioned in appendices.",
        ],
    }
    OUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "files": len(sources), "cited": len(cited), "out": str(OUT)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())