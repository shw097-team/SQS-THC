#!/usr/bin/env python3
"""Create Chinese-named Phase-4 deliverable copies and a consolidated CSV."""

from __future__ import annotations

import csv
import shutil
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
OUT = RUN / "deliverables"
REPORT_NAME = "外部開源整合導入裁決總表_研究報告.md"
TABLE_NAME = "外部開源整合導入裁決總表.md"
CSV_NAME = "外部開源整合導入裁決總表.csv"


def main() -> int:
    shutil.copyfile(RUN / "ckrs" / "research-report.md", OUT / REPORT_NAME)
    shutil.copyfile(OUT / "EXTERNAL_ADOPTION_MASTER_TABLE.md", OUT / TABLE_NAME)
    rows = []
    for fn, kind in [
        ("domain_adoption_decisions.tsv", "domain_adoption_decision"),
        ("external_candidates.tsv", "external_candidate"),
        ("technical_zone_adoption.tsv", "technical_zone_adoption"),
        ("integration_blueprints.tsv", "integration_blueprint"),
        ("minimal_self_build.tsv", "minimal_self_build"),
    ]:
        with (OUT / fn).open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            for r in reader:
                rid = r.get("id") or r.get("domain_id") or r.get("zone_id") or r.get("blueprint_id") or ""
                name = r.get("candidate") or r.get("domain_name") or r.get("zone_name") or r.get("name") or ""
                rows.append({
                    "record_kind": kind,
                    "id": rid,
                    "name": name,
                    "details": " | ".join(f"{k}={v}" for k, v in r.items() if v and k not in {"id", "candidate", "domain_id", "domain_name", "zone_id", "zone_name", "name"}),
                })
    with (OUT / CSV_NAME).open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_kind", "id", "name", "details"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print({"ok": True, "rows": len(rows), "report_copy": REPORT_NAME, "table_copy": TABLE_NAME, "csv": CSV_NAME})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())