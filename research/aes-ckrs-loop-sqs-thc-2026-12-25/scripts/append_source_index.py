#!/usr/bin/env python3
"""Append/replace the 487-file source index in the canonical report."""

from __future__ import annotations

import json
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parents[1]
REPORT = RUN_DIR / "ckrs" / "research-report.md"
INV = json.loads((RUN_DIR / "evidence" / "corpus-inventory.json").read_text(encoding="utf-8"))
START = "<!-- SOURCE_INDEX_APPENDIX -->"
END = "<!-- /SOURCE_INDEX_APPENDIX -->"
ROOT_PREFIX = {
    "R6_SWOF_ARCHIVE": "【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG",
    "R1_SQS_THC": "【1】SQS-THC",
    "R2_DESIGN_INTENT": "【2】設計原意",
}


def main() -> int:
    text = REPORT.read_text(encoding="utf-8")
    if START in text:
        text = text.split(START, 1)[0]
    lines = [
        START,
        "",
        "本附錄由 `evidence/corpus-inventory.json` 自動生成，列出所有授權來源檔案；",
        "檔名出現只證明來源被納入 inventory / 導航，不證明逐行語義已深讀。",
        "完整 SHA-256、bytes、lines、headings 與重複群見 inventory JSON。",
        "",
        "| 家族 | 相對路徑 | Lines | SHA-256 (prefix) |",
        "|---|---|---:|---|",
    ]
    for r in sorted(INV["files"], key=lambda x: x["canonical_locator"]):
        rel = f"{ROOT_PREFIX[r['source_root_id']]}/{r['rel_path']}".replace("|", "\\|")
        lines.append(
            f"| {r['source_root_id']} | `{rel}` | {r['lines']} | `{r['sha256'][:16]}` |"
        )
    lines += ["", END, ""]
    appendix = "\n".join(lines)
    if not text.endswith("\n"):
        text += "\n"
    REPORT.write_text(text + "\n" + appendix, encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "report": str(REPORT), "files_listed": len(INV["files"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
