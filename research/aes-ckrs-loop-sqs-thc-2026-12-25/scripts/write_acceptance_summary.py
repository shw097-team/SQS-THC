#!/usr/bin/env python3
"""Compute task/acceptance summary from actual files and receipts (fail-closed)."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]


def sha(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig")) if path.is_file() else {}


def main() -> int:
    inv = load(RUN / "evidence" / "corpus-inventory.json")
    jit = load(RUN / "ckrs" / "jit-state.json")
    audit = load(RUN / "ckrs" / "report-audit.json")
    manifest_verify = load(RUN / "control" / "receipts" / "ckrs-manifest-verify.json")
    binding = load(RUN / "control" / "receipts" / "ckrs-v050-binding.json")
    activation = load(RUN / "control" / "activation.json")
    grant_verify = load(RUN / "control" / "receipts" / "grant-verify-T01.json")
    readback = load(RUN / "control" / "receipts" / "github-readback.json")

    checks = {
        "T01": inv.get("totals", {}).get("files") == 487 and (RUN / "evidence" / "corpus-map.md").is_file(),
        "T02": (RUN / "ckrs" / "brief.json").is_file() and jit.get("status") == "COMPLETE",
        "T03": (RUN / "lanes" / "l6-sw-of-archive" / "lane-report.md").is_file()
        and (RUN / "lanes" / "l6-sw-of-archive" / "claims.json").is_file(),
        "T04": (RUN / "lanes" / "l1-sqs-thc" / "lane-report.md").is_file()
        and (RUN / "lanes" / "l1-sqs-thc" / "claims.json").is_file(),
        "T05": (RUN / "lanes" / "l2-design-intent" / "lane-report.md").is_file()
        and (RUN / "lanes" / "l2-design-intent" / "claims.json").is_file(),
        "T06": (RUN / "analysis" / "cross-source-synthesis.md").is_file(),
        "T07": (RUN / "replacement" / "sw-of-fhs-to-aes-matrix.md").is_file(),
        "T08": (RUN / "ckrs" / "research-report.md").is_file() and audit.get("ok") is True,
        "T09": (RUN / "lanes" / "l3-verifier" / "verifier-report.md").is_file(),
        "T10": all(
            (RUN / "ckrs" / n).is_file()
            for n in [
                "evidence-ledger.md",
                "coverage-matrix.csv",
                "source-manifest.json",
                "reverse-audit.md",
                "intent-quotes.md",
            ]
        )
        and (RUN / "README.md").is_file(),
        "T11": manifest_verify.get("ok") is True
        and binding.get("ok") is True
        and activation.get("ok") is True
        and grant_verify.get("decision") == "ALLOW",
        "T12": readback.get("ok") is True and readback.get("remote_commit") is not None,
    }
    summary = {
        "schema_version": 1,
        "kind": "RESEARCH_ACCEPTANCE_SUMMARY",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "mission_id": "SQS-THC-AES-LOOP-20261225",
        "claim_ceiling": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "host_authenticity_verified": False,
        "checks": checks,
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "ok": all(checks.values()),
        "receipt_hashes": {
            "aes_doctor": sha(RUN / "control" / "receipts" / "aes-doctor.json"),
            "ckrs_report_audit": sha(RUN / "ckrs" / "report-audit.json"),
            "ckrs_manifest_verify": sha(RUN / "control" / "receipts" / "ckrs-manifest-verify.json"),
            "ckrs_binding": sha(RUN / "control" / "receipts" / "ckrs-v050-binding.json"),
            "aes_activation": sha(RUN / "control" / "activation.json"),
            "aes_grant_verify": sha(RUN / "control" / "receipts" / "grant-verify-T01.json"),
            "github_readback": sha(RUN / "control" / "receipts" / "github-readback.json"),
        },
        "limitations": [
            "Checks are local structural/file checks only.",
            "AES packaged loop audit FAIL_CLOSED is preserved separately and not hidden by this summary.",
            "Internal verifier lane is not external independent acceptance.",
        ],
    }
    out = RUN / "control" / "acceptance-summary.json"
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
