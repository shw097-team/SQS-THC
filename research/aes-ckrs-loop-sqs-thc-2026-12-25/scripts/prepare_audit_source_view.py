#!/usr/bin/env python3
"""Create a read-only-equivalent NTFS hardlink view containing ONLY the three
authorized source subtrees, so CKRS strict coverage does not walk the large
parent 歷史資料庫 root (which contains other, non-authorized directories).

The view is a derived locator mirror, not new evidence. Hardlinks share bytes
with the original files; nothing is modified. The view lives outside the repo
and is intentionally not committed.
"""

from __future__ import annotations

import json
import os
from pathlib import Path


WORKSPACE = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace")
SOURCE = WORKSPACE / "source" / "歷史資料庫"
VIEW = WORKSPACE / "audit-view" / "source"
INV = WORKSPACE / "repo" / "SQS-THC" / "research" / "aes-ckrs-loop-sqs-thc-2026-12-25" / "evidence" / "corpus-inventory.json"
ROOT_PREFIX = {
    "R6_SWOF_ARCHIVE": "【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG",
    "R1_SQS_THC": "【1】SQS-THC",
    "R2_DESIGN_INTENT": "【2】設計原意",
}


def main() -> int:
    data = json.loads(INV.read_text(encoding="utf-8"))
    created = linked = copied = 0
    for row in data["files"]:
        rel = f"{ROOT_PREFIX[row['source_root_id']]}/{row['rel_path']}"
        src = (SOURCE / rel).resolve()
        src.relative_to(SOURCE.resolve())
        if not src.is_file() or src.is_symlink():
            raise SystemExit(f"unsafe or missing source: {src}")
        dst = (VIEW / rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            continue
        try:
            os.link(src, dst)
            linked += 1
        except OSError:
            dst.write_bytes(src.read_bytes())
            copied += 1
        created += 1
    print(json.dumps({"ok": True, "view": str(VIEW), "created": created, "linked": linked, "copied": copied}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
