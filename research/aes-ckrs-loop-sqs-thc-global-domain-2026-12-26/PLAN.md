# PLAN — SQS-THC 全域產品/技術/功能/能力域與外部技術整合（Phase 3）

- Mission: `SQS-THC-AES-GLOBALDOMAIN-20261226`
- Goal: `goal-sqs-thc-global-domain-loop`
- Plan: `plan-sqs-thc-global-domain-loop`
- Base commit: `82d610f721cda6b138bfeec83235193406257e49`
- Created: 2026-12-26 (Asia/Taipei)

## Flow

`Goal/PLAN/TASKS → CKRS brief/O0–O8 dynamic DAG → 3 parallel source lanes (R4 professional / R1+R2 origin / R3+R5 evolution) + Main synthesis → global taxonomy & master tables → canonical report → fresh l4-verifier → fixes → CKRS/AES receipts → workspace research canonical + repo mirror commit/push/readback`

## Operating rules

- Source scope is `source/歷史資料庫` 【1】–【5】 (680 files); Phase1/2 (workspace research folders) are baseline angle only.
- Main is the only canonical writer; `TASKS.tsv` lane is coordination/research lane; subagents write only their `lanes/<lane>/` outputs in their own worktree.
- `SWOF`/`FHS` are unimplemented, unverified bases; needs are replaced by AES full-stack/full-inner-chain or verified external tools.
- Preserve financial authority: `src/kernel/fsdt`, R02/R09/R00/R13/R16/R18; `FIN_ORDER=DENY`.
- All local receipts `TEST_ENV_ONLY`, `host_authenticity_verified=false`; no production/live/host attestation/R16/R18 claim.
- External web search evidence must record URL/date/limits and keep fresh vs R3-secondary separate.

## Exit

All T01–T13 artifacts + CKRS strict audit/manifest + AES activation/grant/verify + workspace research canonical + GitHub push/readback.
