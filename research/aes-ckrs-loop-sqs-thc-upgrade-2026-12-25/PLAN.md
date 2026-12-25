# PLAN — SQS-THC 升級版 AES/CKRS LOOP（Phase 2）

- Mission: `SQS-THC-AES-UPGRADE-20261225`
- Goal: `goal-sqs-thc-aes-upgrade-loop`
- Plan: `plan-sqs-thc-aes-upgrade-loop`
- Base commit: `e9f06de31ea807f9f56b1d2762d74f57f4cc7a93`
- Created: `2026-12-25T14:30:14.078943+00:00`

## Flow

`Goal → PLAN/TASKS → CKRS O0–O8 DAG → 3 parallel lanes (blueprint/intent/tech) + fresh verifier → Main upgrade/patch synthesis → AES/External replacement map → canonical report → strict audit/manifest/AES activation/grant → push/readback`

## Operating rules

- R3 is the target corpus; Phase-1 research is the principal baseline; original R1/R2/R6 are secondary continuity checks.
- SWOF/FHS remain unverified; no requirement may be marked satisfied merely by naming them.
- External web results are supplementary tool-selection evidence only; URLs and access dates must be recorded.
- **Writer model（P1-03 釐清）**：Main 是唯一 canonical writer，負責所有 `ckrs/`、`analysis/`、
  `evidence/`、`patch/`、`replacement/`、`control/`、README/PLAN/TASKS 的最終寫入與
  receipts。`TASKS.tsv` 的 `lane` 欄是**協調／審查 lane**（`canonical_writer` 欄固定為
  `Main`），不是把 canonical 寫入權授予子代理。子代理只可在自己的 disjoint worktree
  寫 `lanes/<lane>/` 下的 lane report/claims，再由 Main cherry-pick；`control/lanes.json`
  的 write_scope 是 AES lane 任務範圍宣告（read-only researcher/verifier matrix），
  `canonical_writer=false` 與 Main 單一 canonical writer 一致。l4-verifier 只讀審查，
  其 report/claims 是輸入；control receipts 與 push/readback 由 Main 執行。

## Exit

All T01–T12 artifacts, CKRS strict audit/manifest, AES activation/grant/verify receipts, GitHub push/readback; claim ceiling TEST_ENV_ONLY.
