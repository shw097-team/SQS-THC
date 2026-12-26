#!/usr/bin/env python3
"""Parse R3 440 external technology rows from the R3 technology selection blueprint."""

from __future__ import annotations

import csv
import json
from pathlib import Path


SOURCE = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【3】升級規劃\【2】PLP_微重構升級\【1】藍圖\SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md")
REL = "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md"
RUN = Path(__file__).resolve().parents[1]
OUT_DIR = RUN / "deliverables"

SECTIONS = [
    ("ECP_TECH43", 5, 1111, 1155),
    ("NOBJ24", 5, 1158, 1183),
    ("DCCF62", 5, 1186, 1249),
    ("GLOBAL_TECH257", 5, 1252, 1510),
    ("TOOL_R2_TECH54", 5, 1513, 1568),
]


def parse_table(lines: list[str], start: int, end: int, namespace: str) -> list[dict]:
    rows = []
    header = None
    for ln in range(start, end + 1):
        raw = lines[ln - 1].strip()
        if not raw.startswith("|"):
            continue
        cells = [c.strip() for c in raw.strip("|").split("|")]
        if header is None:
            if cells and ("ID" in cells[0] or "命名空間" in cells[0]):
                header = cells
            continue
        if all(set(c) <= {"-", ":", " "} for c in cells if c):
            continue
        if len(cells) != len(header):
            rows.append({"_parse_warning": f"line {ln} cells={len(cells)} header={len(header)}", "_raw": raw[:500]})
            continue
        d = dict(zip(header, cells))
        first = d.get(header[0], "")
        ident = first.strip("` ")
        # Some rows have multi-word first key like TOOL54::TECH-001 ↔ REQTECH-001
        if not ident:
            continue
        rows.append({
            "namespace": namespace,
            "id": ident,
            "name": d.get("具名技術/方案", d.get("原始名稱", d.get(header[1], ""))),
            "requiredness": d.get("原Requiredness", ""),
            "action": d.get("不降級Action", ""),
            "consumer_need": d.get("Consumer Need", ""),
            "doc17_initial_selection": d.get("DOC17初選", ""),
            "doc17_provideroff_status": d.get("DOC17 ProviderOff/狀態", ""),
            "r2_decision": d.get("r2裁決（不可自動升主用）", d.get("r2裁決", "")),
            "source_locator": f"{REL}:L{ln}",
            "raw_cells": len(cells),
        })
    return rows


def main() -> int:
    lines = SOURCE.read_text(encoding="utf-8-sig").splitlines()
    all_rows = []
    counts = {}
    warnings = []
    for namespace, _sec, start, end in SECTIONS:
        rows = parse_table(lines, start, end, namespace)
        good = [r for r in rows if "_parse_warning" not in r]
        for r in rows:
            if "_parse_warning" in r:
                warnings.append(r)
        # dedupe by id keeping first
        seen = set()
        dedup = []
        for r in good:
            key = r["id"]
            if key in seen:
                continue
            seen.add(key)
            dedup.append(r)
        counts[namespace] = len(dedup)
        all_rows.extend(dedup)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fields = ["namespace", "id", "name", "requiredness", "action", "consumer_need", "doc17_initial_selection", "doc17_provideroff_status", "r2_decision", "source_locator"]
    with (OUT_DIR / "external_technology_registry_440.tsv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in all_rows:
            w.writerow(r)
    # requiredness/action summary
    from collections import Counter
    summary = {
        "source": REL,
        "counts_by_namespace": counts,
        "total_rows": len(all_rows),
        "requiredness_top": Counter(r["requiredness"] for r in all_rows).most_common(15),
        "action_top": Counter(r["action"] for r in all_rows).most_common(15),
        "warnings": warnings[:20],
    }
    (OUT_DIR / "external_technology_registry_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"ok": True, **{k: summary[k] for k in ["counts_by_namespace", "total_rows", "warnings"]}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
