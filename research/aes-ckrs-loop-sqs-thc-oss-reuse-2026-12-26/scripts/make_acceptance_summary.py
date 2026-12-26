#!/usr/bin/env python3
"""Generate control/acceptance-summary.json from actual Phase-4 artifacts/receipts."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
WORKSPACE = RUN.parents[1]


def h(rel: str) -> str | None:
    p = RUN / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def exists(rel: str) -> bool:
    return (RUN / rel).is_file()


def read_json(rel: str):
    return json.loads((RUN / rel).read_text(encoding="utf-8"))


def main() -> int:
    inv = read_json("evidence/corpus-inventory.json")
    jit = read_json("ckrs/jit-state.json")
    audit = read_json("ckrs/report-audit.json")
    ver = read_json("ckrs/verification/verification-summary.json")
    summary = read_json("deliverables/adoption_summary.json")
    checks: dict[str, bool] = {}
    checks["T01"] = inv.get("totals", {}).get("files") == 680 and exists("evidence/generation-corrections.md")
    checks["T02"] = jit.get("status") == "COMPLETE" and len(list((RUN / "ckrs" / "searches").glob("*/query-ledger.json"))) >= 12
    checks["T03"] = exists("lanes/l1-external-adoption/lane-report.md") and exists("lanes/l1-external-adoption/claims.json")
    checks["T04"] = exists("lanes/l2-minimal-core/lane-report.md") and exists("lanes/l2-minimal-core/claims.json")
    checks["T05"] = exists("lanes/l3-source-wheels/lane-report.md") and exists("lanes/l3-source-wheels/claims.json")
    checks["T06"] = all(exists(p) for p in [
        "taxonomy/adoption_taxonomy.md", "deliverables/domain_adoption_decisions.tsv",
        "deliverables/technical_zone_adoption.tsv", "deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json",
    ])
    checks["T07"] = all(exists(p) for p in [
        "deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md", "deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json",
        "deliverables/external_candidates.tsv", "deliverables/integration_blueprints.tsv",
        "deliverables/minimal_self_build.tsv", "deliverables/adoption_summary.json",
        "replacement/sw-of-fhs-to-aes-phase4-matrix.md", "tools/external-tool-evidence-phase4.md",
    ])
    checks["T08"] = all(exists(p) for p in [
        "ckrs/research-report.md", "deliverables/外部開源整合導入裁決總表_研究報告.md",
        "deliverables/外部開源整合導入裁決總表.md",
    ])
    rereview = RUN / "lanes/l4-verifier/rereview.md"
    checks["T09"] = exists("lanes/l4-verifier/verifier-report.md") and exists("lanes/l4-verifier/claims.json") and rereview.is_file() and "PASS_WITH_FINDINGS" in rereview.read_text(encoding="utf-8", errors="ignore")
    checks["T10"] = all(exists(p) for p in [
        "ckrs/evidence-ledger.md", "ckrs/coverage-matrix.csv", "ckrs/reverse-audit.md",
        "ckrs/intent-quotes.md", "ckrs/source-manifest.json", "ckrs/delivery-manifest.json",
        "ckrs/query-summary.json", "ckrs/verification/verification-summary.json",
    ]) and bool(audit.get("ok")) and len(ver.get("cases", [])) == 2 and all(c.get("claim_status") == "VERIFIED" for c in ver.get("cases", []))
    receipt_names = [
        "plan-import.json", "ckrs-v050-binding.json", "dispatch-ticket-T01.json",
        "execution-grant-T01.json", "grant-verify-T01.json", "aes-loop-audit.json",
        "ckrs-manifest-verify.json",
    ]
    checks["T11"] = all(exists("control/receipts/" + f) for f in receipt_names) and exists("control/activation.json") and exists("AES-DELIVERY-MANIFEST.json")
    rb = RUN / "control/receipts/github-readback.json"
    t12 = False
    if rb.is_file():
        try:
            rbd = json.loads(rb.read_text(encoding="utf-8"))
            t12 = bool(rbd.get("ok")) and bool(rbd.get("head_matches")) and bool(rbd.get("all_listed_files_match"))
        except Exception:
            t12 = False
    checks["T12"] = t12
    recs = {
        "aes_version": "control/receipts/aes-version.json",
        "aes_doctor": "control/receipts/aes-doctor.json",
        "ckrs_version": "control/receipts/ckrs-version.json",
        "ckrs_report_audit": "ckrs/report-audit.json",
        "ckrs_source_manifest": "ckrs/source-manifest.json",
        "ckrs_verification_summary": "ckrs/verification/verification-summary.json",
        "ckrs_delivery_manifest": "ckrs/delivery-manifest.json",
        "ckrs_manifest_verify": "control/receipts/ckrs-manifest-verify.json",
        "ckrs_binding": "control/receipts/ckrs-v050-binding.json",
        "aes_plan_import": "control/receipts/plan-import.json",
        "aes_activation": "control/activation.json",
        "aes_grant_verify": "control/receipts/grant-verify-T01.json",
        "aes_loop_audit": "control/receipts/aes-loop-audit.json",
        "github_readback": "control/receipts/github-readback.json",
        "locator_validation": "evidence/locator-validation.json",
        "verifier_report": "lanes/l4-verifier/verifier-report.md",
        "verifier_rereview": "lanes/l4-verifier/rereview.md",
    }
    out = {
        "schema_version": 1,
        "kind": "PHASE4_RESEARCH_ACCEPTANCE_SUMMARY",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "mission_id": "SQS-THC-AES-OSSREUSE-20261226",
        "claim_ceiling": "SOURCE_BASED_DESIGN_ANALYSIS_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY",
        "host_authenticity_verified": False,
        "checks": checks,
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "ok": all(checks.values()),
        "artifact_facts": {
            "corpus_files": inv.get("totals", {}).get("files"),
            "candidate_rows": summary.get("candidate_count"),
            "domain_count": summary.get("domain_count"),
            "zone_count": summary.get("zone_count"),
            "blueprint_count": summary.get("blueprint_count"),
            "minimal_self_build_count": summary.get("minimal_self_build_count"),
            "decision_counts": summary.get("decision_counts"),
            "jit_status": jit.get("status"),
            "ckrs_overall_research_status": "BLOCKED" if any(c.get("research_status") == "BLOCKED" for c in ver.get("cases", [])) else (ver.get("research_status") or "UNKNOWN"),
        },
        "receipt_hashes": {k: h(v) for k, v in recs.items() if h(v)},
        "limitations": [
            "Checks are local structural/file checks only; not semantic truth, runtime or production acceptance.",
            "AES packaged loop audit FAIL_CLOSED is preserved separately and not hidden by this summary.",
            "Internal verifier lane is same-model, not external R16/R18 or host attestation.",
            "CKRS overall research_status=BLOCKED because coverage channels are empty; only 2 material claims are claim-level VERIFIED.",
            "GitHub readback proves remote path presence and SHA-256 equality only, not release or host attestation.",
            "All source corpus files are author-side design/research documents; R3/R5 contain AES/CKRS literal 0.",
            "External tools are adoption candidates only: not installed, not license-cleared, not Windows-probed, not qualified.",
        ],
    }
    (RUN / "control" / "acceptance-summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": out["ok"], "passed": out["passed"], "total": out["total"], "failed": [k for k, v in checks.items() if not v]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
