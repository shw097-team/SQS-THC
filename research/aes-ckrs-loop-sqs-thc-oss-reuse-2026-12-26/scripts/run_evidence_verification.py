#!/usr/bin/env python3
"""Run real CKRS evidence-challenge + evidence-verify receipts for Phase-4 material claims."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
SOURCE_ROOT = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫")
CKRS = Path(r"C:\Users\user\.codex\plugins\cache\aes-fullstack-v100\ckrs\0.7.0\scripts\ckrs.py")
VER = RUN / "ckrs" / "verification"
SCOPE = "scope:sqs-thc-oss-reuse-2026-12-26"


def sha_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def source(sid: str, rel: str, line: int, authority: str, freshness: str) -> dict:
    p = SOURCE_ROOT / rel
    lines = p.read_text(encoding="utf-8-sig").splitlines()
    excerpt = lines[line - 1]
    return {
        "id": sid,
        "source_id": sid,
        "locator": f"file:{rel.replace(chr(92), '/')}:{line}",
        "digest": sha_file(p),
        "excerpt": excerpt,
        "authority": authority,
        "freshness": freshness,
    }


def run_cli(args: list[str]) -> dict:
    proc = subprocess.run(
        [sys.executable, "-B", str(CKRS), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    out = (proc.stdout or "").strip()
    if proc.returncode != 0 and not out:
        raise RuntimeError(f"CKRS failed ({proc.returncode}): {' '.join(args)}\n{proc.stderr[:400]}")
    try:
        return json.loads(out)
    except Exception as exc:
        raise RuntimeError(f"CKRS non-JSON: {out[:400]} / {proc.stderr[:200]}") from exc


R4 = "【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md"
TECH = "【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md"
PLP = "【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md"
SST = "【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md"

CASES = [
    {
        "dir": "p4-author-design-only",
        "claim_id": "C-P4-01-author-design-only-across-generations",
        "claim_text": "R3 r4、R5 L1 PLP r2 與 R5 SST 11-21 r2 都僅為作者端 AUTHOR_DESIGN_ONLY 設計，未取得 Owner/Reader 簽核或 Host 實測；因此 Phase-4 外部方案採用只是研究裁決，不是已核准或已安裝。",
        "sources": [
            source("S-R3-R4-L11", R4, 11, "author_design_blueprint", "dated_2026-11-15"),
            source("S-R5-L1-L16", PLP, 16, "author_design_blueprint", "dated_2026-11-17"),
            source("S-R5-SST-L20", SST, 20, "author_design_blueprint", "dated_2026-11-21"),
        ],
        "semantic_source": "S-R3-R4-L11",
        "semantic_quote": "claim_ceiling: AUTHOR_DESIGN_ONLY",
        "challenge_query": "release: GRANTED",
        "prior_conclusion": "R3/R5 這三份主要世代文件仍為作者端 AUTHOR_DESIGN_ONLY 設計，非 Owner/Reader 核准或 Host 實測。",
    },
    {
        "dir": "p4-hermes-version-drift",
        "claim_id": "C-P4-02-hermes-target-version-drift",
        "claim_text": "R3 技術選型、R3 r4 與 R5 SST 11-21 所載作者目標 Hermes 版本依序為 v0.22.5、v0.23.1、v0.23.2，皆僅為設計 pin，未證明本機安裝或執行；Phase-4 對 Hermes 仍保留 HOST_PENDING 與 CONDITIONAL_PILOT。",
        "sources": [
            source("S-R3-TECH-L7", TECH, 7, "author_tech_blueprint", "dated_2026-11-06"),
            source("S-R3-R4-L25", R4, 25, "author_design_blueprint", "dated_2026-11-15"),
            source("S-R5-SST-L23", SST, 23, "author_design_blueprint", "dated_2026-11-21"),
        ],
        "semantic_source": "S-R5-SST-L23",
        "semantic_quote": "host_target: Hermes v0.23.2",
        "challenge_query": "HOST_INSTALLED: YES",
        "prior_conclusion": "Hermes 目標版本在作者文件中由 v0.22.5、v0.23.1 漂移至 v0.23.2，全屬作者設計 pin，非本機安裝證明。",
    },
]


def main() -> int:
    VER.mkdir(parents=True, exist_ok=True)
    summary = {"ok": True, "cases": []}
    for case in CASES:
        out_dir = VER / case["dir"]
        out_dir.mkdir(parents=True, exist_ok=True)
        challenge_input = {
            "claim_id": case["claim_id"],
            "prior_conclusion": case["prior_conclusion"],
            "challenge_query": case["challenge_query"],
            "sources": case["sources"],
        }
        (out_dir / "challenge-input.json").write_text(json.dumps(challenge_input, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        ch = run_cli([
            "evidence-challenge", "--input", str(out_dir / "challenge-input.json"),
            "--out", str(out_dir), "--source-root", str(SOURCE_ROOT),
        ])
        receipt_files = sorted(p.name for p in out_dir.glob("challenge-query-*.json"))
        if len(receipt_files) != 1:
            raise RuntimeError(f"challenge receipt count !=1: {receipt_files}")
        verify_input = {
            "scope_id": SCOPE,
            "sources": case["sources"],
            "claims": [{
                "claim_id": case["claim_id"],
                "text": case["claim_text"],
                "material": True,
                "support_refs": [s["source_id"] for s in case["sources"]],
                "semantic_alignment": {
                    "status": "PASS", "aligned": True,
                    "source_id": case["semantic_source"],
                    "quote": case["semantic_quote"],
                },
                "challenge": {
                    "query": case["challenge_query"], "required": True,
                    "receipt_path": receipt_files[0],
                    "candidate_source_ids": [s["source_id"] for s in case["sources"]],
                },
            }],
            "coverage": [], "findings": [],
        }
        (out_dir / "verify-input.json").write_text(json.dumps(verify_input, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        vr = run_cli([
            "evidence-verify", "--input", str(out_dir / "verify-input.json"),
            "--out", str(out_dir), "--source-root", str(SOURCE_ROOT),
        ])
        result = json.loads((out_dir / "evidence-result.json").read_text(encoding="utf-8"))
        row = next((c for c in result.get("claims", []) if c.get("claim_id") == case["claim_id"]), {})
        summary["cases"].append({
            "case": case["dir"], "claim_id": case["claim_id"],
            "challenge_receipt": receipt_files[0], "verify_receipt": vr,
            "claim_status": row.get("status"), "claim_reason": row.get("reason"),
            "independent_origins": result.get("source_denominator", {}).get("independent_origin_count"),
            "research_status": result.get("research_status"),
            "challenge_outcome": (row.get("axes") or {}).get("challenge", {}).get("status"),
        })
    (VER / "verification-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
