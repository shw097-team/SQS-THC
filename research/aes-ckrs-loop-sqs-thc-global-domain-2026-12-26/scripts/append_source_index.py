#!/usr/bin/env python3
"""Append the complete 680-file source index to the canonical report."""

from __future__ import annotations

import json
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
REPORT = RUN / "ckrs" / "research-report.md"
INV = json.loads((RUN / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
MARK = "<!-- ALL_680_SOURCE_INDEX -->"
FOLDERS = {
    "R1_SQS_THC": "【1】SQS-THC",
    "R2_DESIGN_INTENT": "【2】設計原意",
    "R3_UPGRADE_PLAN": "【3】升級規劃",
    "R4_PRO_TECH_DOC": "【4】專業技術文檔",
    "R5_LEGACY_ARCHIVE": "【5】舊版封存",
}


def main() -> int:
    text = REPORT.read_text(encoding="utf-8")
    if MARK in text:
        text = text.split(MARK, 1)[0].rstrip() + "\n"
    rows = INV["files"]
    lines = [
        MARK,
        "",
        "| Root | Relative path | Lines | Bytes | Generation | Effective date | SHA-256 prefix |",
        "|---|---|---:|---:|---|---|---|",
    ]
    for r in sorted(rows, key=lambda x: x["canonical_locator"]):
        rel = (FOLDERS[r["source_root_id"]] + "/" + r["rel_path"]).replace("|", "\\|")
        lines.append(
            f"| {r['source_root_id']} | `{rel}` | {r['lines']} | {r['bytes']} | "
            f"{r['generation_bucket']} | {r['effective_date'] or '—'} | `{r['sha256'][:16]}` |"
        )
    lines += ["", "<!-- /ALL_680_SOURCE_INDEX -->", ""]
    REPORT.write_text(text + "\n".join(lines), encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "files_listed": len(rows), "report_bytes": REPORT.stat().st_size}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
