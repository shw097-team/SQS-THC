#!/usr/bin/env python3
"""Read back GitHub branch HEAD and key files, compare SHA-256 with local tree.

Requires GH_TOKEN in the environment (never written to any artifact).
Usage: python github_readback.py --out control/receipts/github-readback.json
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote


RUN = Path(__file__).resolve().parents[1]
REPO_ROOT = RUN.parents[1]
REPO = "shw097-team/SQS-THC"
BRANCH = "published-20261015"
RUN_REL = "research/" + RUN.name

KEY_FILES = [
    ("report", "ckrs/research-report.md"),
    ("ckrs_delivery_manifest", "ckrs/delivery-manifest.json"),
    ("report_audit", "ckrs/report-audit.json"),
    ("evidence_ledger", "ckrs/evidence-ledger.md"),
    ("coverage_matrix", "ckrs/coverage-matrix.csv"),
    ("source_manifest", "ckrs/source-manifest.json"),
    ("reverse_audit", "ckrs/reverse-audit.md"),
    ("intent_quotes", "ckrs/intent-quotes.md"),
    ("verification_summary", "ckrs/verification/verification-summary.json"),
    ("replacement_matrix", "replacement/sw-of-fhs-to-aes-upgrade-matrix.md"),
    ("verifier_report", "lanes/l4-verifier/verifier-report.md"),
    ("verifier_rereview", "lanes/l4-verifier/rereview.md"),
    ("harness_loop", "analysis/harness-loop.md"),
    ("acceptance_cases", "analysis/acceptance-cases.tsv"),
    ("aes_loop_audit", "control/receipts/aes-loop-audit.json"),
    ("ckrs_v050_binding", "control/receipts/ckrs-v050-binding.json"),
    ("activation", "control/activation.json"),
]


def gh_api(endpoint: str) -> dict:
    proc = subprocess.run(
        ["gh", "api", endpoint],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"gh api failed: {endpoint}: {proc.stderr.strip()[:300]}")
    return json.loads(proc.stdout)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out_path = (RUN / args.out).resolve()

    ref = gh_api(f"repos/{REPO}/git/ref/heads/{BRANCH}")
    remote_commit = ref["object"]["sha"]
    commit = gh_api(f"repos/{REPO}/commits/{remote_commit}")
    local_commit = subprocess.check_output(
        ["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], text=True
    ).strip()

    checks = []
    for cid, rel in KEY_FILES:
        local_path = RUN / rel
        payload = gh_api(
            f"repos/{REPO}/contents/{quote(RUN_REL + '/' + rel)}?ref={remote_commit}"
        )
        remote_bytes = base64.b64decode(payload["content"])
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
            "id": cid,
            "path": f"{RUN_REL}/{rel}",
            "local_sha256": local_sha,
            "remote_sha256": remote_sha,
            "match": match,
            "bytes": len(remote_bytes),
            "local_status": local_status,
        })
    receipt = {
        "ok": True,
        "kind": "GITHUB_PUSH_READBACK",
        "repo": REPO,
        "branch": BRANCH,
        "remote_commit": remote_commit,
        "local_head_at_readback": local_commit,
        "head_matches": remote_commit == local_commit,
        "commit_message": commit.get("commit", {}).get("message", "").splitlines()[0],
        "commit_date": commit.get("commit", {}).get("committer", {}).get("date"),
        "read_at": datetime.now(timezone.utc).isoformat(),
        "checked_paths": checks,
        "all_listed_files_match": all(c["match"] for c in checks if c["local_status"] == "PRESENT"),
        "claim_ceiling": "REMOTE_READBACK_ONLY_NOT_RELEASE_OR_HOST_ATTESTATION",
        "limitation": (
            "Remote readback proves GitHub branch/content presence and SHA-256 equality "
            "for the listed paths at the read commit; it is not production/host/R16/R18 attestation."
        ),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "ok": True, "remote_commit": remote_commit, "local_head": local_commit,
        "head_matches": receipt["head_matches"],
        "checked": len(checks), "mismatches": [c["id"] for c in checks if c["local_status"] == "PRESENT" and not c["match"]],
        "not_present_local": [c["id"] for c in checks if c["local_status"] != "PRESENT"],
    }, ensure_ascii=False, indent=2))
    return 0 if receipt["head_matches"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
