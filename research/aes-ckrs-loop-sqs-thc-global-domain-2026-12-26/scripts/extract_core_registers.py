#!/usr/bin/env python3
"""Extract product features, capabilities, roles and base assets from R3 domain audit report."""

from __future__ import annotations

import csv
import json
from pathlib import Path


REL = "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md"
SOURCE = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【3】升級規劃") / REL.split("/", 1)[1]
RUN = Path(__file__).resolve().parents[1]
OUT = RUN / "deliverables"

TABLES = [
    ("product_feature_registry_16.tsv", 53, 70, 7, "feature_id"),
    ("capability_registry_39.tsv", 90, 130, 6, "capability_id"),
    ("role_registry_20.tsv", 386, 407, 6, "role_id"),
    ("base_asset_registry_18.tsv", 445, 464, 7, "base_id"),
]


def main() -> int:
    lines = SOURCE.read_text(encoding="utf-8-sig").splitlines()
    OUT.mkdir(parents=True, exist_ok=True)
    summary = {}
    for filename, start, end, ncols, key in TABLES:
        rows = []
        header = None
        for ln in range(start, end + 1):
            raw = lines[ln - 1].strip()
            if not raw.startswith("|"):
                continue
            cells = [c.strip() for c in raw.strip("|").split("|")]
            if header is None:
                header = cells
                continue
            if all(set(c) <= {"-", ":", " "} for c in cells if c):
                continue
            if len(cells) != ncols:
                continue
            row = dict(zip(header, cells))
            row["source_locator"] = f"{REL}:L{ln}"
            rows.append(row)
        with (OUT / filename).open("w", encoding="utf-8", newline="") as fh:
            fields = (header or []) + ["source_locator"]
            w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        summary[filename] = {"rows": len(rows), "fields": header, "source": REL}
    (OUT / "core_registers_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({k: v["rows"] for k, v in summary.items()}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
