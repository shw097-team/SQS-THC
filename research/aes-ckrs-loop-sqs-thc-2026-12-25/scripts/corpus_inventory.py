#!/usr/bin/env python3
"""Deterministic inventory for the three authorized SQS-THC research roots.

The script only reads the explicitly authorized roots and writes derived
inventory artifacts inside the AES/CKRS run directory.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


WORKSPACE = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace")
SOURCE_ROOT = WORKSPACE / "source" / "歷史資料庫"
RUN_DIR = WORKSPACE / "repo" / "SQS-THC" / "research" / "aes-ckrs-loop-sqs-thc-2026-12-25"
OUT_DIR = RUN_DIR / "evidence"

ROOTS = {
    "R6_SWOF_ARCHIVE": SOURCE_ROOT / "【6】舊版封存" / "SWOF_SQS-THC_PIPD-LS-PKG",
    "R1_SQS_THC": SOURCE_ROOT / "【1】SQS-THC",
    "R2_DESIGN_INTENT": SOURCE_ROOT / "【2】設計原意",
}

KEYWORDS = [
    "SWOF", "FHS", "AES", "AES-CKRS", "CKRS", "PA-ASES", "FDE", "HARNESS",
    "LOOP", "JIT", "DAG", "SQS-THC", "TW-ICT", "FSDT", "HG-KSEOS",
    "Financial Truth", "Financial Contract Kernel", "HITL", "fail-closed",
    "原始意圖", "設計原意", "痛點", "需求", "驗收", "不可降級", "全棧", "全內鏈",
]

HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
DATE_RE = re.compile(r"(20\d{2})[-_.]?(\d{2})[-_.]?(\d{2})")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def detect_encoding(raw: bytes) -> tuple[str, str]:
    for enc in ("utf-8-sig", "utf-8", "utf-16", "big5", "cp950"):
        try:
            text = raw.decode(enc)
            if "\ufffd" not in text:
                return enc, text
        except (UnicodeDecodeError, LookupError):
            continue
    return "latin-1", raw.decode("latin-1", errors="replace")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    by_hash: dict[str, list[str]] = defaultdict(list)
    keyword_hits: Counter[str] = Counter()
    keyword_top: dict[str, list[dict]] = {}
    root_stats: dict[str, dict] = {}

    for root_id, root in ROOTS.items():
        files = sorted(p for p in root.rglob("*") if p.is_file())
        total_bytes = 0
        total_lines = 0
        total_cjk_chars = 0
        for path in files:
            rel_root = path.relative_to(root).as_posix()
            raw = path.read_bytes()
            enc, text = detect_encoding(raw)
            lines = text.splitlines()
            headings = []
            first_h1 = ""
            for idx, line in enumerate(lines, start=1):
                m = HEADING_RE.match(line)
                if m:
                    level = len(m.group(1))
                    title = m.group(2).strip()
                    if not first_h1 and level == 1:
                        first_h1 = title
                    if level <= 2 and len(headings) < 24:
                        headings.append({"line": idx, "level": level, "text": title[:300]})
            cjk = sum(1 for ch in text if "\u3400" <= ch <= "\u9fff")
            date_m = DATE_RE.search(path.name)
            file_date = "-".join(date_m.groups()) if date_m else None
            digest = hashlib.sha256(raw).hexdigest()
            rec = {
                "source_root_id": root_id,
                "source_root": str(root),
                "rel_path": rel_root,
                "canonical_locator": f"{root_id}/{rel_root}",
                "bytes": len(raw),
                "lines": len(lines),
                "cjk_chars": cjk,
                "sha256": digest,
                "encoding_detected": enc,
                "file_date_in_name": file_date,
                "first_h1": first_h1[:300],
                "headings": headings,
                "kw_counts": {},
            }
            lowered = text.lower()
            for kw in KEYWORDS:
                count = lowered.count(kw.lower())
                rec["kw_counts"][kw] = count
                keyword_hits[kw] += count
            records.append(rec)
            by_hash[digest].append(f"{root_id}/{rel_root}")
            total_bytes += len(raw)
            total_lines += len(lines)
            total_cjk_chars += cjk
        root_stats[root_id] = {
            "root": str(root),
            "file_count": len(files),
            "bytes": total_bytes,
            "lines": total_lines,
            "cjk_chars": total_cjk_chars,
        }

    for kw in KEYWORDS:
        top = sorted(records, key=lambda r: r["kw_counts"].get(kw, 0), reverse=True)[:20]
        keyword_top[kw] = [
            {
                "locator": r["canonical_locator"],
                "count": r["kw_counts"][kw],
                "bytes": r["bytes"],
            }
            for r in top
            if r["kw_counts"].get(kw, 0) > 0
        ]

    duplicate_groups = [
        {"sha256": digest, "count": len(paths), "locators": paths}
        for digest, paths in by_hash.items()
        if len(paths) > 1
    ]
    duplicate_groups.sort(key=lambda g: (-g["count"], -len(g["locators"][0])))

    inventory = {
        "schema_version": 1,
        "kind": "AUTHORIZED_SOURCE_CORPUS_INVENTORY",
        "scope_id": "scope:sqs-thc-authorized-3-roots-2026-12-25",
        "source_roots": root_stats,
        "totals": {
            "files": len(records),
            "bytes": sum(r["bytes"] for r in records),
            "lines": sum(r["lines"] for r in records),
            "cjk_chars": sum(r["cjk_chars"] for r in records),
            "unique_sha256": len(by_hash),
            "duplicate_groups": len(duplicate_groups),
        },
        "keyword_totals": dict(keyword_hits),
        "keyword_top_files": keyword_top,
        "duplicate_groups": duplicate_groups,
        "files": records,
    }
    out_json = OUT_DIR / "corpus-inventory.json"
    out_json.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    md = [
        "# Authorized corpus map",
        "",
        f"- scope: `{inventory['scope_id']}`",
        f"- files: `{inventory['totals']['files']}`",
        f"- unique SHA-256 objects: `{inventory['totals']['unique_sha256']}`",
        f"- duplicate SHA-256 groups: `{inventory['totals']['duplicate_groups']}`",
        f"- total lines: `{inventory['totals']['lines']}`",
        f"- total CJK characters: `{inventory['totals']['cjk_chars']}`",
        "",
        "## Root totals",
        "",
        "| Root ID | Files | Bytes | Lines | CJK chars |",
        "|---|---:|---:|---:|---:|",
    ]
    for root_id, st in root_stats.items():
        md.append(f"| {root_id} | {st['file_count']} | {st['bytes']} | {st['lines']} | {st['cjk_chars']} |")
    md += ["", "## Keyword totals", "", "| Keyword | Hits | Top source files |", "|---|---:|---|"]
    for kw in KEYWORDS:
        tops = ", ".join(f"`{x['locator']}` ({x['count']})" for x in keyword_top[kw][:3]) or "—"
        md.append(f"| {kw} | {keyword_hits[kw]} | {tops} |")
    md += ["", "## Duplicate SHA-256 groups", ""]
    if not duplicate_groups:
        md.append("- None")
    else:
        for g in duplicate_groups:
            md.append(f"- `{g['sha256'][:16]}…` × {g['count']}: " + "; ".join(f"`{p}`" for p in g["locators"]))
    md += ["", "## Full file inventory", "", "| Root | Relative path | KB | Lines | First H1 | SHA-256 prefix |", "|---|---|---:|---:|---|---|"]
    for r in sorted(records, key=lambda x: x["canonical_locator"]):
        first_h1 = (r["first_h1"] or "").replace("|", "\\|")[:120]
        md.append(
            f"| {r['source_root_id']} | `{r['rel_path']}` | {r['bytes']/1024:.1f} | "
            f"{r['lines']} | {first_h1} | `{r['sha256'][:12]}` |"
        )
    (OUT_DIR / "corpus-map.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "inventory": str(out_json), "totals": inventory["totals"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
