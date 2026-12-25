#!/usr/bin/env python3
"""Create a derived copy view of ONLY the 65 R3 authorized files for strict CKRS audit."""

from __future__ import annotations

import json
import shutil
from pathlib import Path


WORKSPACE = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace")
SRC = WORKSPACE / "source" / "歷史資料庫" / "【3】升級規劃"
VIEW = WORKSPACE / "audit-view-phase2" / "R3"
RUN = WORKSPACE / "repo" / "SQS-THC" / "research" / "aes-ckrs-loop-sqs-thc-upgrade-2026-12-25"
INV = RUN / "evidence" / "corpus-inventory.json"


def main() -> int:
    data = json.loads(INV.read_text(encoding="utf-8"))
    rows = [r for r in data["files"] if r["source_root_id"] == "R3_UPGRADE_PLAN"]
    copied = 0
    for r in rows:
        src = (SRC / r["rel_path"]).resolve()
        src.relative_to(SRC.resolve())
        dst = VIEW / r["rel_path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(src, dst)
            copied += 1
    print(json.dumps({"ok": True, "view": str(VIEW), "files": len(rows), "copied": copied}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
