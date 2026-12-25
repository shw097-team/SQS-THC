# PLAN — SQS-THC AES 1.0.0 × CKRS 0.7.0 LOOP

- Mission: `SQS-THC-AES-LOOP-20261225`
- Goal: `goal-sqs-thc-aes-ckrs-loop`
- Plan: `plan-sqs-thc-aes-ckrs-loop`
- Run dir: `research/aes-ckrs-loop-sqs-thc-2026-12-25`
- Base commit for lane worktrees: `00208e36b8023e25a3e005737c7b62ecf07a3388`
- Created (UTC): `2026-12-25T13:11:14.801462+00:00`

## Flow

`Goal → PLAN/TASKS → CKRS O0–O8 dynamic DAG → 3 parallel source lanes + independent verifier lane → Main cross-synthesis → AES full-stack replacement map → canonical report → evidence axes/challenge → audits/manifests/AES receipts → GitHub push/readback`

## Operating rules

- Main is the sole canonical writer; lane reports are inputs, not canonical truth.
- Sources are read-only and every material claim must bind to a portable locator.
- SWOF/FHS cannot be counted as implemented foundations; their demands are re-expressed through AES 1.0.0 / CKRS 0.7.0 capabilities.
- Evidence axes are reported separately; no majority voting and no upgrade of structural PASS to semantic/host/production PASS.

## Exit / acceptance

- GoalCard verification list is checked in `control/acceptance-summary.json`.
- CKRS report-audit strict coverage; manifest-verify; AES closure/loop audit receipts; GitHub readback.

## Revision note

- `control/execplan.json` is PlanRevision 1 (T01–T12, original primary lane labels).
- `control/execplan-rev2.json` is PlanRevision 2 (same 12 tasks/dependencies; lane
  labels and write scopes aligned to the CKRS-full 4-lane matrix so AES M2
  activation can validate without adding a fifth `main` lane). Receipt:
  `control/receipts/plan-revise-v2.json`.
- The full plan/acceptance truth remains in `TASKS.tsv`, this PLAN, the canonical
  report, and `control/acceptance-summary.json`.
