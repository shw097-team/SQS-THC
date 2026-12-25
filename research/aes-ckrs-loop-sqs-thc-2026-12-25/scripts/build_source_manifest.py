#!/usr/bin/env python3
"""Build CKRS source-manifest.json from the deterministic corpus inventory."""

from __future__ import annotations

import json
import re
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parents[1]
INV = json.loads((RUN_DIR / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
LOC_RE = re.compile(
    r"(?P<root>R6_SWOF_ARCHIVE|R1_SQS_THC|R2_DESIGN_INTENT)/(?P<path>[^`\n\r]+?):L(?P<line>\d+)"
)


def cited_keys() -> set[str]:
    keys = set()
    for rel in ["ckrs/research-report.md", "analysis/cross-source-synthesis.md", "replacement/sw-of-fhs-to-aes-matrix.md"]:
        p = RUN_DIR / rel
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        for m in LOC_RE.finditer(text):
            keys.add(f"{m.group('root')}/{m.group('path').strip()}")
    return keys


def main() -> int:
    cited = cited_keys()
    roots = {}
    sources = []
    for r in INV["files"]:
        root_id = r["source_root_id"]
        entry = roots.setdefault(root_id, {"root_id": root_id, "path": r["source_root"], "files": 0, "bytes": 0, "lines": 0, "cited_files": []})
        entry["files"] += 1
        entry["bytes"] += r["bytes"]
        entry["lines"] += r["lines"]
        if r["canonical_locator"] in cited:
            entry["cited_files"].append(r["rel_path"])
        sources.append({
            "source_id": r["canonical_locator"],
            "root_id": root_id,
            "rel_path": r["rel_path"],
            "sha256": r["sha256"],
            "bytes": r["bytes"],
            "lines": r["lines"],
            "encoding_detected": r["encoding_detected"],
            "first_h1": r["first_h1"],
            "cited_in_canonical_deliverable": r["canonical_locator"] in cited,
        })
    manifest = {
        "schema_version": 1,
        "kind": "CKRS_SourceManifest",
        "scope_id": INV["scope_id"],
        "created_from": "evidence/corpus-inventory.json",
        "totals": {
            "files": len(sources),
            "bytes": sum(s["bytes"] for s in sources),
            "lines": sum(s["lines"] for s in sources),
            "unique_sha256": INV["totals"]["unique_sha256"],
            "duplicate_groups": INV["totals"]["duplicate_groups"],
            "cited_distinct_files": sum(1 for s in sources if s["cited_in_canonical_deliverable"]),
        },
        "roots": list(roots.values()),
        "sources": sources,
        "limitations": [
            "Inventory covers file presence/hash/lines/headings/keyword counts only.",
            "Citation flag is derived from portable locator text in three main deliverables; it is not a semantic coverage metric.",
            "Duplicate SHA-256 groups are listed in evidence/corpus-inventory.json; copies are not independent origins.",
        ],
    }
    out = RUN_DIR / "ckrs" / "source-manifest.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "out": str(out), "totals": manifest["totals"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
