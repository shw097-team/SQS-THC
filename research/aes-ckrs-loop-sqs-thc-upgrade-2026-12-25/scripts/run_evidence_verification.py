#!/usr/bin/env python3
"""Build and run real CKRS evidence-challenge + evidence-verify receipts for Phase 2.

Sources are read from the authorized R3 root; excerpts, line numbers and digests
are computed from the actual files (no fabricated receipts).
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
R3 = Path(r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【3】升級規劃")
CKRS = Path(r"C:\Users\user\.codex\plugins\cache\aes-fullstack-v100\ckrs\0.7.0\scripts\ckrs.py")
VER_DIR = RUN / "ckrs" / "verification"

R4 = "【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md"
SCHEME = "【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md"
STAGE4 = "【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md"

SCOPE = "scope:sqs-thc-upgrade-r3-authorized-2026-12-25"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def source(sid: str, rel: str, line: int, authority: str, freshness: str) -> dict:
    p = R3 / rel
    lines = p.read_text(encoding="utf-8-sig").splitlines()
    actual = lines[line - 1]
    assert actual.strip(), (rel, line)
    return {
        "id": sid,
        "source_id": sid,
        "locator": f"file:{rel.replace(chr(92), '/')}:{line}",
        "digest": sha256_file(p),
        "excerpt": actual,
        "authority": authority,
        "freshness": freshness,
    }


def run_cli(args: list[str]) -> dict:
    proc = subprocess.run(
        [sys.executable, "-B", str(CKRS), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if proc.returncode != 0 and not out:
        raise RuntimeError(f"CKRS failed ({proc.returncode}): {' '.join(args)}\n{err}")
    try:
        return json.loads(out)
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(f"CKRS non-JSON output: {out[:800]}\nERR: {err[:400]}") from exc


CASES = [
    {
        "dir": "p2-release-ceiling",
        "claim_id": "C-P2-01-r3-author-design-only",
        "claim_text": (
            "R3 升級規劃的 r4 藍圖、r1 方案與四階段藍圖均自限 AUTHOR_DESIGN_ONLY "
            "（claim_ceiling），不是 Owner/Reader 核准、不是 native host 已探測、"
            "不是獨立 checker 已跑、不是 release 已授予，金融下單仍 DENY。"
        ),
        "sources": [
            source("S-R3-R4-L11", R4, 11, "author_design_blueprint", "dated_2026-11-15"),
            source("S-R3-SCHEME-L8", SCHEME, 8, "author_design_solution", "dated_2026-11-15"),
            source("S-R3-4STAGE-L6", STAGE4, 6, "author_design_blueprint", "dated_2026-11-05"),
        ],
        "semantic_source": "S-R3-R4-L11",
        "semantic_quote": "claim_ceiling: AUTHOR_DESIGN_ONLY",
        "challenge_query": "release: GRANTED",
        "prior_conclusion": "R3 升級規劃文件只是 AUTHOR_DESIGN_ONLY 作者端設計，未取得 release 或 runtime 資格。",
    },
    {
        "dir": "p2-five-narrow-waists",
        "claim_id": "C-P2-02-five-narrow-waists-listed",
        "claim_text": (
            "R3 三份主要文件明列五個語義窄腰：Intent、Method/Analysis、Risk/NoTrade、"
            "External Execution Facts、Evidence/Reconciliation；r4 並明言五對五不是微服務拓撲、"
            "不改原 Source-of-Truth。"
        ),
        "sources": [
            source("S-R3-R4-L126", R4, 126, "author_design_blueprint", "dated_2026-11-15"),
            source("S-R3-SCHEME-L156", SCHEME, 156, "author_design_solution", "dated_2026-11-15"),
            source("S-R3-4STAGE-L63", STAGE4, 63, "author_design_blueprint", "dated_2026-11-05"),
        ],
        "semantic_source": "S-R3-R4-L126",
        "semantic_quote": "語義五窄腰",
        "challenge_query": "五對五是微服務拓撲",
        "prior_conclusion": "五窄腰在 R3 是語義能力缺口清單，不是五套新微服務，也不改原金融 Source-of-Truth。",
    },
]


def main() -> int:
    summary = {"ok": True, "cases": []}
    for case in CASES:
        out_dir = VER_DIR / case["dir"]
        out_dir.mkdir(parents=True, exist_ok=True)
        # 1) challenge first, so a real challenge receipt exists before verify.
        challenge_input = {
            "claim_id": case["claim_id"],
            "prior_conclusion": case["prior_conclusion"],
            "challenge_query": case["challenge_query"],
            "sources": case["sources"],
        }
        (out_dir / "challenge-input.json").write_text(
            json.dumps(challenge_input, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        ch = run_cli([
            "evidence-challenge",
            "--input", str(out_dir / "challenge-input.json"),
            "--out", str(out_dir),
            "--source-root", str(R3),
        ])
        receipt_files = sorted(p.name for p in out_dir.glob("challenge-query-*.json"))
        if len(receipt_files) != 1:
            raise RuntimeError(f"expected one challenge query receipt, got {receipt_files}")
        # 2) verify input references the challenge receipt and real support sources.
        verify_input = {
            "scope_id": SCOPE,
            "sources": case["sources"],
            "claims": [
                {
                    "claim_id": case["claim_id"],
                    "text": case["claim_text"],
                    "material": True,
                    "support_refs": [s["source_id"] for s in case["sources"]],
                    "semantic_alignment": {
                        "status": "PASS",
                        "aligned": True,
                        "source_id": case["semantic_source"],
                        "quote": case["semantic_quote"],
                    },
                    "challenge": {
                        "query": case["challenge_query"],
                        "required": True,
                        "receipt_path": receipt_files[0],
                        "candidate_source_ids": [s["source_id"] for s in case["sources"]],
                    },
                }
            ],
            "coverage": [],
            "findings": [],
        }
        (out_dir / "verify-input.json").write_text(
            json.dumps(verify_input, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        vr = run_cli([
            "evidence-verify",
            "--input", str(out_dir / "verify-input.json"),
            "--out", str(out_dir),
            "--source-root", str(R3),
        ])
        result = json.loads((out_dir / "evidence-result.json").read_text(encoding="utf-8"))
        claim_row = next((c for c in result.get("claims", []) if c.get("claim_id") == case["claim_id"]), {})
        summary["cases"].append({
            "case": case["dir"],
            "claim_id": case["claim_id"],
            "challenge_receipt": receipt_files[0],
            "verify_receipt": vr,
            "claim_status": claim_row.get("status"),
            "claim_reason": claim_row.get("reason"),
            "source_denominator": result.get("source_denominator", {}).get("independent_origin_count"),
            "research_status": result.get("research_status"),
        })
    (VER_DIR / "verification-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
