#!/usr/bin/env python3
"""Generate control/acceptance-summary.json from actual Phase-3 artifacts/receipts."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]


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
    checks = {}
    checks["T01"] = inv.get("totals", {}).get("files") == 680 and exists("evidence/generation-corrections.md")
    checks["T02"] = jit.get("status") == "COMPLETE" and len(list((RUN / "ckrs" / "searches").glob("*/query-ledger.json"))) >= 16
    checks["T03"] = exists("lanes/l1-professional-domain/lane-report.md") and exists("lanes/l1-professional-domain/claims.json")
    checks["T04"] = exists("lanes/l2-original-design/lane-report.md") and exists("lanes/l2-original-design/claims.json")
    checks["T05"] = exists("lanes/l3-upgrade-evolution/lane-report.md") and exists("lanes/l3-upgrade-evolution/claims.json")
    checks["T06"] = exists("taxonomy/domain_taxonomy.md") and exists("deliverables/GLOBAL_MASTER_TABLE.json")
    checks["T07"] = exists("deliverables/external_technology_registry_440.tsv") and exists("replacement/sw-of-fhs-to-aes-phase3-matrix.md")
    checks["T08"] = all(exists("deliverables/" + f) for f in [
        "product_domains.tsv", "capability_domains_14.tsv", "technical_domains.tsv",
        "external_technology_integration.tsv", "generation_evolution.tsv", "denominator_registry.tsv",
        "capability_registry_39.tsv", "product_feature_registry_16.tsv", "role_registry_20.tsv", "base_asset_registry_18.tsv",
    ])
    checks["T09"] = exists("ckrs/research-report.md") and exists("deliverables/全域產品、技術、功能、能力域及外部技術整合_研究報告.md")
    rereview = (RUN / "lanes/l4-verifier/rereview.md")
    checks["T10"] = rereview.is_file() and "PASS_WITH_FINDINGS" in rereview.read_text(encoding="utf-8", errors="ignore")
    checks["T11"] = bool(audit.get("ok")) and len(ver.get("cases", [])) == 2 and all(c.get("claim_status") == "VERIFIED" for c in ver.get("cases", []))
    checks["T12"] = all(exists("control/receipts/" + f) for f in [
        "plan-import.json", "ckrs-v050-binding.json", "grant-verify-T01.json", "aes-loop-audit.json",
        "ckrs-manifest-verify.json",
    ]) and exists("control/activation.json") and exists("ckrs/delivery-manifest.json")
    rb = RUN / "control/receipts/github-readback.json"
    t13 = False
    if rb.is_file():
        try:
            rbd = json.loads(rb.read_text(encoding="utf-8"))
            t13 = bool(rbd.get("ok")) and bool(rbd.get("all_listed_files_match"))
        except Exception:
            t13 = False
    checks["T13"] = t13
    recs = {
        "aes_doctor": "control/receipts/aes-doctor.json",
        "ckrs_report_audit": "ckrs/report-audit.json",
        "ckrs_verification_summary": "ckrs/verification/verification-summary.json",
        "ckrs_manifest_verify": "control/receipts/ckrs-manifest-verify.json",
        "ckrs_binding": "control/receipts/ckrs-v050-binding.json",
        "aes_activation": "control/activation.json",
        "aes_grant_verify": "control/receipts/grant-verify-T01.json",
        "aes_loop_audit": "control/receipts/aes-loop-audit.json",
        "github_readback": "control/receipts/github-readback.json",
        "locator_validation": "evidence/locator-validation.json",
        "verifier_rereview": "lanes/l4-verifier/rereview.md",
    }
    out = {
        "schema_version": 1,
        "kind": "RESEARCH_ACCEPTANCE_SUMMARY",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "mission_id": "SQS-THC-AES-GLOBALDOMAIN-20261226",
        "claim_ceiling": "SOURCE_BASED_DESIGN_ANALYSIS_ONLY_AND_LOCAL_STRUCTURAL_RECEIPTS",
        "host_authenticity_verified": False,
        "checks": checks,
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "ok": all(checks.values()),
        "receipt_hashes": {k: h(v) for k, v in recs.items() if h(v)},
        "limitations": [
            "Checks are local structural/file checks only; not semantic truth, runtime or production acceptance.",
            "AES packaged loop audit FAIL_CLOSED is preserved separately and not hidden by this summary.",
            "Internal verifier lane is same-model, not external R16/R18 or host attestation.",
            "CKRS overall research_status=BLOCKED because coverage channels are empty; only 2 material claims are claim-level VERIFIED.",
            "GitHub readback proves remote path presence and SHA-256 equality only, not release or host attestation.",
            "All source corpus files are author-side design/research documents; R3/R5 contain AES/CKRS literal 0.",
        ],
    }
    (RUN / "control" / "acceptance-summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": out["ok"], "passed": out["passed"], "total": out["total"], "failed": [k for k, v in checks.items() if not v]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
