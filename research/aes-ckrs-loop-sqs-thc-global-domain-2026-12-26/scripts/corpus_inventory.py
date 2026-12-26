#!/usr/bin/env python3
"""Deterministic inventory for the complete authorized SQS-THC source corpus (5 roots, 680 files)."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


WORKSPACE = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace")
SOURCE_ROOT = WORKSPACE / "source" / "歷史資料庫"
RUN_DIR = WORKSPACE / "research" / "aes-ckrs-loop-sqs-thc-global-domain-2026-12-26"
OUT_DIR = RUN_DIR / "evidence"

ROOTS = {
    "R4_PRO_TECH_DOC": SOURCE_ROOT / "【4】專業技術文檔",
    "R3_UPGRADE_PLAN": SOURCE_ROOT / "【3】升級規劃",
    "R5_LEGACY_ARCHIVE": SOURCE_ROOT / "【5】舊版封存",
    "R1_SQS_THC": SOURCE_ROOT / "【1】SQS-THC",
    "R2_DESIGN_INTENT": SOURCE_ROOT / "【2】設計原意",
}

KEYWORDS = [
    "SWOF", "FHS", "GENIE", "AES", "CKRS", "PA-ASES", "HARNESS", "LOOP",
    "JIT", "DAG", "PLP", "PH00", "PH01", "PH02", "PH03", "PH04", "WnM",
    "OpenSpec", "Hermes", "Codex", "PIPD", "SQS-THC", "TW-ICT", "FSDT",
    "Financial Truth", "HITL", "fail-closed", "FiveClocks", "Five Clocks",
    "Primary Kinds", "Native199", "440", "513", "54 Golden", "378",
    "AQT", "Taleb", "塔勒布", "ICT", "SMC", "XQ", "XS", "Fabric", "HGK",
    "SPARTOI", "Spartoi", "SEM8", "SEM³", "Aqua", "AQTDT", "SWN-AQTDT",
    "MS-CEP", "TQAEP", "ECP", "FDE", "Blueprint", "TRC", "SBB", "R16", "R18",
    "R09", "R00", "R13", "R02", "Rights", "RuleSnapshot", "NoTrade", "No-Trade",
    "微重構", "升級", "修補", "擴充", "原始意圖", "設計原意", "痛點", "需求",
    "驗收", "能力域", "產品域", "技術選型", "外部輪子", "人工審批", "治理",
]

HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
DATE_RE = re.compile(r"(20\d{2})[-_.]?(\d{2})[-_.]?(\d{2})")
TEXT_EXTS = {".md", ".json", ".csv", ".tsv", ".py", ".txt", ".yaml", ".yml", ".jsonl"}


def detect_encoding(raw: bytes) -> tuple[str, str]:
    for enc in ("utf-8-sig", "utf-8", "utf-16", "big5", "cp950"):
        try:
            text = raw.decode(enc)
            if "\ufffd" not in text:
                return enc, text
        except (UnicodeDecodeError, LookupError):
            continue
    return "latin-1", raw.decode("latin-1", errors="replace")


def generation_for(date_str: str | None) -> str:
    if not date_str:
        return "UNCLASSIFIED_DATE_UNKNOWN"
    if date_str < "2026-09-01":
        return "G0_INITIAL_ORIGIN"
    if date_str < "2026-11-01":
        return "G1_MID_UPGRADE"
    return "G2_CURRENT_LATEST"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    by_hash: dict[str, list[str]] = defaultdict(list)
    keyword_hits: Counter[str] = Counter()
    root_stats: dict[str, dict] = {}
    generation_counts: Counter[str] = Counter()

    for root_id, root in ROOTS.items():
        files = sorted(
            p for p in root.rglob("*")
            if p.is_file() and ".git" not in p.parts and p.name != "state.db"
        )
        total_bytes = total_lines = total_cjk = 0
        for path in files:
            rel_root = path.relative_to(root).as_posix()
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            encoding, text = ("binary", "")
            if path.suffix.lower() in TEXT_EXTS:
                encoding, text = detect_encoding(raw)
            lines = text.splitlines() if text else []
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
            date_name = "-".join(date_m.groups()) if date_m else None
            mtime_date = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).strftime("%Y-%m-%d")
            # Frontmatter/header date signals (first 40 lines only; these are data signals).
            head_dates = []
            for line in lines[:40]:
                dm = re.search(r"(20\d{2})[-/.年](\d{1,2})[-/.月](\d{1,2})", line)
                if dm:
                    y, mo, d = dm.groups()
                    head_dates.append(f"{int(y):04d}-{int(mo):02d}-{int(d):02d}")
                    if len(head_dates) >= 3:
                        break
            eff = date_name or (sorted(head_dates)[0] if head_dates else None) or mtime_date
            gen = generation_for(eff)
            generation_counts[gen] += 1
            rec = {
                "source_root_id": root_id,
                "source_root": str(root),
                "rel_path": rel_root,
                "canonical_locator": f"{root_id}/{rel_root}",
                "bytes": len(raw),
                "lines": len(lines),
                "cjk_chars": cjk,
                "sha256": digest,
                "encoding_detected": encoding,
                "file_date_in_name": date_name,
                "head_dates": head_dates,
                "effective_date": eff,
                "generation_bucket": gen,
                "first_h1": first_h1[:300],
                "headings": headings,
                "kw_counts": {},
            }
            lowered = text.casefold()
            for kw in KEYWORDS:
                count = lowered.count(kw.casefold())
                rec["kw_counts"][kw] = count
                keyword_hits[kw] += count
            records.append(rec)
            by_hash[digest].append(f"{root_id}/{rel_root}")
            total_bytes += len(raw)
            total_lines += len(lines)
            total_cjk += cjk
        root_stats[root_id] = {
            "root": str(root),
            "file_count": len(files),
            "bytes": total_bytes,
            "lines": total_lines,
            "cjk_chars": total_cjk,
        }

    keyword_top: dict[str, list[dict]] = {}
    for kw in KEYWORDS:
        top = sorted(records, key=lambda r: r["kw_counts"].get(kw, 0), reverse=True)[:20]
        keyword_top[kw] = [
            {"locator": r["canonical_locator"], "count": r["kw_counts"][kw], "bytes": r["bytes"]}
            for r in top if r["kw_counts"].get(kw, 0) > 0
        ]
    duplicate_groups = [
        {"sha256": digest, "count": len(paths), "locators": paths}
        for digest, paths in by_hash.items() if len(paths) > 1
    ]
    duplicate_groups.sort(key=lambda g: (-g["count"], -len(g["locators"][0])))
    month_dist = Counter((r["effective_date"] or "UNKNOWN")[:7] for r in records)
    inventory = {
        "schema_version": 1,
        "kind": "AUTHORIZED_SOURCE_CORPUS_INVENTORY_PHASE3",
        "scope_id": "scope:sqs-thc-all-history-2026-12-26",
        "source_roots": root_stats,
        "totals": {
            "files": len(records),
            "bytes": sum(r["bytes"] for r in records),
            "lines": sum(r["lines"] for r in records),
            "cjk_chars": sum(r["cjk_chars"] for r in records),
            "unique_sha256": len(by_hash),
            "duplicate_groups": len(duplicate_groups),
        },
        "generation_buckets": dict(sorted(generation_counts.items())),
        "month_distribution": dict(sorted(month_dist.items())),
        "keyword_totals": dict(keyword_hits),
        "keyword_top_files": keyword_top,
        "duplicate_groups": duplicate_groups,
        "files": records,
    }
    out_json = OUT_DIR / "corpus-inventory.json"
    out_json.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    md = [
        "# Authorized Phase-3 complete corpus map (source/歷史資料庫)",
        "",
        f"- scope: `{inventory['scope_id']}`",
        f"- files: `{inventory['totals']['files']}`",
        f"- unique SHA-256: `{inventory['totals']['unique_sha256']}`",
        f"- duplicate SHA-256 groups: `{inventory['totals']['duplicate_groups']}`",
        f"- lines: `{inventory['totals']['lines']}`",
        f"- CJK chars: `{inventory['totals']['cjk_chars']}`",
        "",
        "## Root totals",
        "",
        "| Root ID | Files | Bytes | Lines | CJK chars |",
        "|---|---:|---:|---:|---:|",
    ]
    for root_id, st in root_stats.items():
        md.append(f"| {root_id} | {st['file_count']} | {st['bytes']} | {st['lines']} | {st['cjk_chars']} |")
    md += [
        "",
        "## Effective-date generation buckets (filename date → header date → mtime)",
        "",
        "| Generation bucket | Files |",
        "|---|---:|",
    ]
    for k, v in sorted(generation_counts.items()):
        md.append(f"| {k} | {v} |")
    md += ["", "## Effective-date month distribution", "", "| Month | Files |", "|---|---:|"]
    for k, v in sorted(month_dist.items()):
        md.append(f"| {k} | {v} |")
    md += ["", "## Keyword totals", "", "| Keyword | Hits | Top files |", "|---|---:|---|"]
    for kw in KEYWORDS:
        tops = ", ".join(f"`{x['locator']}` ({x['count']})" for x in keyword_top[kw][:3]) or "—"
        md.append(f"| {kw} | {keyword_hits[kw]} | {tops} |")
    md += ["", "## Duplicate SHA-256 groups", ""]
    for g in duplicate_groups:
        md.append(f"- `{g['sha256'][:16]}…` × {g['count']}: " + "; ".join(f"`{p}`" for p in g["locators"]))
    md += ["", "## Full file inventory", "", "| Root | Relative path | KB | Lines | Effective date | Generation | First H1 | SHA-256 prefix |", "|---|---|---:|---:|---|---|---|---|"]
    for r in sorted(records, key=lambda x: x["canonical_locator"]):
        h1 = (r["first_h1"] or "").replace("|", "\\|")[:100]
        md.append(f"| {r['source_root_id']} | `{r['rel_path']}` | {r['bytes']/1024:.1f} | {r['lines']} | {r['effective_date'] or '—'} | {r['generation_bucket']} | {h1} | `{r['sha256'][:12]}` |")
    (OUT_DIR / "corpus-map.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({
        "ok": True, "inventory": str(out_json),
        "totals": inventory["totals"], "buckets": inventory["generation_buckets"],
        "months": dict(sorted(month_dist.items())),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
