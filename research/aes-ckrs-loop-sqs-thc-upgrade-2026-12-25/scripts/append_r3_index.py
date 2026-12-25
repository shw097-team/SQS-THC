#!/usr/bin/env python3
"""Append/replace the complete 65-file R3 source index in the canonical report."""

from __future__ import annotations

import json
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
REPORT = RUN / "ckrs" / "research-report.md"
INV = json.loads((RUN / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
ROWS = [r for r in INV["files"] if r["source_root_id"] == "R3_UPGRADE_PLAN"]
START = "<!-- R3_SOURCE_INDEX_APPENDIX -->"


def main() -> int:
    text = REPORT.read_text(encoding="utf-8")
    if START in text:
        text = text.split(START, 1)[0].rstrip() + "\n"
    lines = [
        START,
        "",
        "本附錄由 `evidence/corpus-inventory.json` 自動生成，列出 R3 全部 65 個授權來源檔。",
        "檔名出現只證明已納入 inventory/導航，不證明逐行語義已深讀。",
        "",
        "| R3 相對路徑 | Lines | KB | SHA-256 prefix |",
        "|---|---:|---:|---|",
    ]
    for r in sorted(ROWS, key=lambda x: x["rel_path"]):
        rel = r["rel_path"].replace("|", "\\|")
        lines.append(f"| `{rel}` | {r['lines']} | {r['bytes']/1024:.1f} | `{r['sha256'][:16]}` |")
    lines += ["", "<!-- /R3_SOURCE_INDEX_APPENDIX -->", ""]
    REPORT.write_text(text + "\n" + "\n".join(lines), encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "r3_files_listed": len(ROWS)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
