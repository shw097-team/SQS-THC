#!/usr/bin/env python3
"""Create Chinese-named primary deliverables and a consolidated machine-readable master CSV."""

from __future__ import annotations

import csv
import shutil
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
OUT = RUN / "deliverables"
REPORT_NAME = "全域產品、技術、功能、能力域及外部技術整合_研究報告.md"
TABLE_NAME = "全域產品、技術、功能、能力域及外部技術整合_總表.md"


def main() -> int:
    shutil.copyfile(RUN / "ckrs" / "research-report.md", OUT / REPORT_NAME)
    shutil.copyfile(OUT / "GLOBAL_MASTER_TABLE.md", OUT / TABLE_NAME)
    # Consolidated CSV: product + capability + technical + external + evolution + denominator.
    rows = []
    for fn, kind in [
        ("product_domains.tsv", "product_domain"),
        ("capability_domains_14.tsv", "capability_domain"),
        ("technical_domains.tsv", "technical_domain"),
        ("external_technology_integration.tsv", "external_technology_integration"),
        ("generation_evolution.tsv", "generation_evolution"),
        ("denominator_registry.tsv", "denominator"),
    ]:
        with (OUT / fn).open(encoding="utf-8") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            for r in reader:
                rows.append({
                    "record_kind": kind,
                    "id": r.get("id", ""),
                    "name": r.get("name") or r.get("category") or r.get("axis") or r.get("denominator") or "",
                    "details": " | ".join(f"{k}={v}" for k, v in r.items() if k not in {"id", "name"} and v),
                })
    with (OUT / "GLOBAL_MASTER_TABLE.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_kind", "id", "name", "details"])
        w.writeheader()
        w.writerows(rows)
    print({"ok": True, "rows": len(rows), "report_copy": REPORT_NAME, "table_copy": TABLE_NAME})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
