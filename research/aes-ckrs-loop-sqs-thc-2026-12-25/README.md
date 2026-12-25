# SQS-THC — AES 1.0.0 × CKRS 0.7.0 JIT/LOOP Research Run

This directory is the self-contained research and process-artifact bundle for the
2026-12-25 authorized study. The canonical report is
[`ckrs/research-report.md`](ckrs/research-report.md).

## Authority and scope

- Sources are limited to three explicitly authorized roots under
  `source/歷史資料庫/`:
  `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG`, `【1】SQS-THC`, and
  `【2】設計原意`.
- AES `1.0.0` (AMBP r14) and CKRS `0.7.0` are the active research/control stack.
- `SWOF` and `FHS` are treated as unimplemented and unproven bases; their
  functional demands are re-expressed using the AES full-stack / full-inner-chain
  package.
- Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; they are not host
  attestation, production readiness, live-trading authorization, or release.

## Entry points

- Canonical report: `ckrs/research-report.md`
- PLAN/TASKS: `PLAN.md`, `TASKS.tsv`, `control/execplan.json`
- CKRS OutcomeContract / JIT DAG: `ckrs/brief.json`, `ckrs/jit-state.json`
- Evidence inventory: `evidence/corpus-inventory.json`, `evidence/corpus-map.md`
- Lane outputs: `lanes/l6-sw-of-archive/lane-report.md`,
  `lanes/l1-sqs-thc/lane-report.md`,
  `lanes/l2-design-intent/lane-report.md`,
  `lanes/l3-verifier/verifier-report.md`
- Delivery manifest: `ckrs/delivery-manifest.json`
