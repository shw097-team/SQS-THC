#!/usr/bin/env python3
"""Read back GitHub branch HEAD and key Phase-3 files; compare SHA-256 with local tree.

Requires GH_TOKEN in environment (never persisted). Usage:
  python -B scripts/github_readback.py --out control/receipts/github-readback.json
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote


RUN = Path(__file__).resolve().parents[1]
REPO_ROOT = RUN.parents[1] / "repo" / "SQS-THC"
REPO = "shw097-team/SQS-THC"
BRANCH = "published-20261015"
RUN_REL = "research/" + RUN.name

KEY_FILES = [
    ("report", "ckrs/research-report.md"),
    ("closeout", "CLOSEOUT.md"),
    ("handoff", "HANDOFF.md"),
    ("hygiene", "ENGINEERING_HYGIENE.md"),
    ("report_zh", "deliverables/外部開源整合導入裁決總表_研究報告.md"),
    ("master_table", "deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md"),
    ("master_table_json", "deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json"),
    ("master_table_zh", "deliverables/外部開源整合導入裁決總表.md"),
    ("master_table_csv", "deliverables/外部開源整合導入裁決總表.csv"),
    ("adoption_summary", "deliverables/adoption_summary.json"),
    ("external_candidates", "deliverables/external_candidates.tsv"),
    ("domain_adoption_decisions", "deliverables/domain_adoption_decisions.tsv"),
    ("technical_zone_adoption", "deliverables/technical_zone_adoption.tsv"),
    ("integration_blueprints", "deliverables/integration_blueprints.tsv"),
    ("minimal_self_build", "deliverables/minimal_self_build.tsv"),
    ("replacement_matrix", "replacement/sw-of-fhs-to-aes-phase4-matrix.md"),
    ("taxonomy", "taxonomy/adoption_taxonomy.md"),
    ("inventory", "evidence/corpus-inventory.json"),
    ("generation_corrections", "evidence/generation-corrections.md"),
    ("locator_validation", "evidence/locator-validation.json"),
    ("report_audit", "ckrs/report-audit.json"),
    ("ckrs_delivery_manifest", "ckrs/delivery-manifest.json"),
    ("ckrs_source_manifest", "ckrs/source-manifest.json"),
    ("ckrs_query_summary", "ckrs/query-summary.json"),
    ("ckrs_verification_summary", "ckrs/verification/verification-summary.json"),
    ("ckrs_evidence_ledger", "ckrs/evidence-ledger.md"),
    ("ckrs_coverage_matrix", "ckrs/coverage-matrix.csv"),
    ("ckrs_reverse_audit", "ckrs/reverse-audit.md"),
    ("ckrs_intent_quotes", "ckrs/intent-quotes.md"),
    ("lane_l1_report", "lanes/l1-external-adoption/lane-report.md"),
    ("lane_l1_claims", "lanes/l1-external-adoption/claims.json"),
    ("lane_l2_report", "lanes/l2-minimal-core/lane-report.md"),
    ("lane_l2_claims", "lanes/l2-minimal-core/claims.json"),
    ("lane_l3_report", "lanes/l3-source-wheels/lane-report.md"),
    ("lane_l3_claims", "lanes/l3-source-wheels/claims.json"),
    ("verifier_report", "lanes/l4-verifier/verifier-report.md"),
    ("verifier_rereview", "lanes/l4-verifier/rereview.md"),
    ("tools_evidence", "tools/external-tool-evidence-phase4.md"),
    ("web_evidence", "tools/web-evidence-phase4.json"),
    ("harness_loop", "analysis/harness-loop.md"),
    ("cross_source", "analysis/cross-source-synthesis.md"),
    ("acceptance_cases", "analysis/acceptance-cases.tsv"),
    ("acceptance_summary", "control/acceptance-summary.json"),
    ("aes_loop_audit", "control/receipts/aes-loop-audit.json"),
    ("ckrs_v050_binding", "control/receipts/ckrs-v050-binding.json"),
    ("grant_verify", "control/receipts/grant-verify-T01.json"),
    ("plan_import", "control/receipts/plan-import.json"),
    ("activation", "control/activation.json"),
    ("aes_delivery_manifest", "AES-DELIVERY-MANIFEST.json"),
]


def gh_api(endpoint: str) -> dict:
    proc = subprocess.run(
        ["gh", "api", endpoint], capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"gh api failed: {endpoint}: {proc.stderr.strip()[:300]}")
    return json.loads(proc.stdout)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ns = ap.parse_args()
    out_path = Path(ns.out)
    if not out_path.is_absolute():
        out_path = RUN / out_path
    ref = gh_api(f"repos/{REPO}/git/ref/heads/{BRANCH}")
    remote_commit = ref["object"]["sha"]
    commit = gh_api(f"repos/{REPO}/commits/{remote_commit}")
    local_commit = subprocess.check_output(["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], text=True).strip()
    checks = []
    for cid, rel in KEY_FILES:
        local_path = RUN / rel
        payload = gh_api(f"repos/{REPO}/contents/{quote(RUN_REL + '/' + rel)}?ref={remote_commit}")
        if payload.get("content"):
            remote_bytes = base64.b64decode(payload["content"])
        else:
            # GitHub Contents API returns empty content for files > 1 MB; use git blob API.
            blob = gh_api(f"repos/{REPO}/git/blobs/{payload['sha']}")
            remote_bytes = base64.b64decode(blob["content"])
        remote_sha = sha256_bytes(remote_bytes)
        if local_path.is_file():
            local_bytes = local_path.read_bytes()
            local_sha = sha256_bytes(local_bytes)
            match = local_sha == remote_sha and len(local_bytes) == len(remote_bytes)
            local_status = "PRESENT"
        else:
            local_sha = None
            match = False
            local_status = "NOT_PRESENT_IN_LOCAL_SNAPSHOT"
        checks.append({
            "id": cid, "path": f"{RUN_REL}/{rel}", "local_sha256": local_sha,
            "remote_sha256": remote_sha, "match": match,
            "bytes": len(remote_bytes), "local_status": local_status,
        })
    receipt = {
        "ok": True, "kind": "GITHUB_PUSH_READBACK",
        "repo": REPO, "branch": BRANCH, "remote_commit": remote_commit,
        "local_head_at_readback": local_commit, "head_matches": remote_commit == local_commit,
        "commit_message": commit.get("commit", {}).get("message", "").splitlines()[0],
        "commit_date": commit.get("commit", {}).get("committer", {}).get("date"),
        "read_at": datetime.now(timezone.utc).isoformat(),
        "checked_paths": checks,
        "all_listed_files_match": all(c["match"] for c in checks if c["local_status"] == "PRESENT"),
        "claim_ceiling": "REMOTE_READBACK_ONLY_NOT_RELEASE_OR_HOST_ATTESTATION",
        "limitation": "Remote readback proves GitHub branch/content presence and SHA-256 equality for listed paths at the read commit; not production/host/R16/R18 attestation.",
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({
        "ok": True, "remote_commit": remote_commit, "local_head": local_commit,
        "head_matches": receipt["head_matches"], "checked": len(checks),
        "mismatches": [c["id"] for c in checks if c["local_status"] == "PRESENT" and not c["match"]],
        "not_present_local": [c["id"] for c in checks if c["local_status"] != "PRESENT"],
    }, ensure_ascii=False, indent=2))
    return 0 if receipt["head_matches"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
