# Reverse Audit / 反證與聲稱上限

## 1. Claim-ceiling 反查

| 可能被過度宣稱的主張 | 反證 | 處置 |
|---|---|---|
| 「SWOF/FHS 已是可行基座」 | SWOF master `claim_ceiling: DESIGN_DRAFT_AUTHOR_STATIC_CHECK`、`owner_approval: UNBOUND`、`repo_context: NOT_LATE_BOUND`、`checker_execution_receipt: NOT_AVAILABLE`; SST_PLP `AUTHOR_DESIGN_ONLY`/`REPO_UNBOUND`/`FIN_ORDER: DENY`; SPEC_LEDGER explicitly not PI_READY/LIVE/PRODUCTION | 拒絕；只以 design obligations 使用 |
| 「AES/CKRS 已被三來源採納」 | corpus keyword: CKRS 0、AES-CKRS 0、PA-ASES 0、AES 30 scattered; FHS 54 only in latest SST_PLP | 標為新研究映射，需 Owner CR |
| 「SQS-THC 已經 runtime/paper/shadow/live」 | R1 DOC-00/12 author-side status: runtime/paper/shadow NOT_RUN; live BLOCKED; NRTV NOT_RUN; replacement FAIL_REPLACEMENT | 只到 `DOC_CLAIMED`/`L1`, 不作本次 PASS |
| 「AES loop audit PASS」 | actual CLI output `FAIL_CLOSED` due packaged TRC/JIT/EDL/FSOC evidence missing | 保留失敗；不造假修補；本研究以 CKRS O0–O8 為 research loop |
| 「487 檔全部已語義深讀」 | 253MB/1.68M lines; this run produces full metadata/hash/keyword map plus targeted deep reading lanes | 明確標示非逐行語義覆蓋；不得把 heuristic coverage 1.0 當 reading proof |
| 「C10 evidence-verify 表示全部主張 VERIFIED」 | CKRS only checks one material claim C10; research_status still `BLOCKED` (memory/web not configured); coverage_verify not run | 只呈報 C10 四軸與其限制 |
| 「AES 取代全部 SQS-THC」 | FSDT kernel single-writer; R09/R00/R13/R16/R18; PIT/Rights/RuleSnapshot; live DENY | 拒絕；AES 只取代 SWOF/FHS 工程基座/控制面需求 |
| 「同一模型多角色等於獨立審查」 | R1 DOC-05/09/10 TT-INDEP/SOD OPEN；SST_PLP L74/L174 自限 | 明確標為內部 verifier，非外部/人類獨立簽章 |

## 2. Search for contrary evidence

- Real CKRS `evidence-challenge` executed with prior `C02-design-only` and query
  `production: PASS` over 14 source lines. Outcome: `RESISTED` (no match).
- Real CKRS `evidence-challenge` executed for `C10-single-financial-writer` with
  query `second financial writer: ALLOWED` over 2 source lines. Outcome:
  `RESISTED`.
- Both are literal local scans; they do not prove absence of every possible
  counterexample outside the 14/2 tested lines.

## 3. Open Owner/TT decisions

1. Whether AES thin control is formally admitted as the research/engineering
   control layer while HG-KSEOS remains sole formal governance.
2. Which Five Clocks schema is canonical:
   `event_time / observed_at / technical_ready_at / authorized_available_at /
   decision_time` (ECP DOC-03 → FSDT DOC-06) vs older aliases; formal owner
   closure needed.
3. Which of R6 Q01–Q03 and H01–H12 Owner choices are accepted; R6 says 0/50
   owner resolutions.
4. How the 8 SWOF ports (especially SW-04 risk summary and SW-08 external fact)
   are represented as read-only evidence without becoming new financial authority.
5. How to remediate the packaged AES `loop audit` missing evidence without
   fabricating TRC/JIT/EDL/FSOC receipts.
6. Formal repo late binding (`HEAD`, ACL, dirty state, PolicyEpoch), market data
   rights, and XQ/Windows host qualification.

## 4. Decision status

- Research conclusion: **supported by corpus evidence within stated limits**.
- Engineering adoption: **HOLD for Owner/HGK scoped WorkOrder**.
- Live trading / broker write / production: **DENY / NOT_AUTHORIZED**.
