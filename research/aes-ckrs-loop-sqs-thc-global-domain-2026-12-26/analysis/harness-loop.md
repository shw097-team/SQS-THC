# HARNESS + LOOP + Dynamic DAG Trace — Phase 3（SQS-THC 全域域與外部技術整合）

> 人可讀執行軌跡；**不是** AES 簽發之 host attestation、release 或 runtime 證明。
> 權威 machine receipts：`control/state.db`、`control/activation.json`、
> `control/receipts/*.json`、`ckrs/jit-state.json`。全部 `TEST_ENV_ONLY`、
> `host_authenticity_verified=false`。

## 1. Goal → PLAN/TASKS → Activation

- **Goal**：thread `01a2ad4c-fc0f-7c12-a5b5-ef4586750678` 的 active goal（本次 Phase 3），
  portable GoalCard `control/goal-card.json`：Mission `SQS-THC-AES-GLOBALDOMAIN-20261226`，
  Goal `goal-sqs-thc-global-domain-loop`。
- **PLAN/TASKS**：`PLAN.md`、`TASKS.tsv`、`control/execplan.json`（13 tasks T01–T13）。
  為讓 AES lane 授權對齊，`scripts/fix_plan_lanes.py` 把任務 write scope 收斂至 4 條互斥
  read-only lane；原 plan state 已存檔 `control/archive-state-pre-lane-fix.db`，
  重新 import-native 後重新 bind 與 activate（receipt 覆寫並保留最終有效版）。
- **Lanes / Worktrees**：4 條 read-only lane（3 source/research + 1 verifier）：
  `l1-professional-domain` (wt-u1)、`l2-original-design` (wt-u2)、
  `l3-upgrade-evolution` (wt-u3)、`l4-verifier` (wt-u4)，皆位於 `research/_worktrees/`；
  base commit `82d610f`；worktree isolation basis = `DECLARED_PLANNED_PATHS_ONLY_NOT_FILESYSTEM_ATTESTED`。
- **AES control receipts**：
  `control/receipts/aes-doctor.json`（AES 1.0.0 + CKRS 0.7.0 VERIFIED_READBACK）、
  `plan-import.json`（ACTIVE PlanRevision 1）、`ckrs-v050-binding.json`（ok）、
  `control/activation.json`（M2 LOCAL_TEST_ENV_ONLY，activation_id `act2-9aeffa1ca5428752`）、
  `dispatch-ticket-T01.json`、`execution-grant-T01.json`、`grant-verify-T01.json`（`decision=ALLOW`）。

## 2. Dynamic JIT DAG（CKRS O0–O8）

| Node | 目的 | 實際狀態 |
|---|---|---|
| O0 | corpus map / prompt obligations | DONE：680 檔 inventory、capability/range map |
| O1 | parallel targeted retrieval | DONE：16 scoped exact-lexical ledgers（`ckrs/searches/`） |
| O2 | coverage outline | DONE：`ckrs/coverage-outline.md`（13 dims/12 domains） |
| O3 | deep read/synthesis | DONE：3 lane reports（l1 117→73 claims、l2 416→55、l3 147→78） |
| O4 | coverage gap check | DONE：strict report-audit ok=true、13/13 dims、680-file coverage 1.0 heuristic；0 invalid locator |
| O5 | material-claim evidence axes | DONE：2 claims claim-level VERIFIED（3 origins each、quote-bound、challenge RESISTED）；overall research_status BLOCKED（coverage channels 空） |
| O6 | triggered challenge / independent check | triggered=true；DONE：verifier l4 first review FAIL（4 P0）→ Main fix → rereview PASS_WITH_FINDINGS（P0 all CLOSED） |
| O1b/O3b | gap re-read | 未觸發（O4 audit 無 gap） |
| O7 | single canonical report | DONE：`ckrs/research-report.md`（13 dims + 680 index） |
| O8 | coverage/citations/manifest/consistency | DONE：report-audit、source-manifest、verification summary、locator validation |

## 3. 並行子代理與整合

| Lane | Worktree / branch | Commit | 產出 |
|---|---|---|---|
| l1-professional-domain | `research/_worktrees/wt-u1` / `phase3/l1-professional-domain` | `472a7c1`（Main cherry-pick `6814b52`） | lane-report 17,701 CJK；claims 73（69 FACT/3 GAP/1 INFERENCE） |
| l2-original-design | `research/_worktrees/wt-u2` / `phase3/l2-original-design` | `336ac61`（Main `85af5b5`） | lane-report 14,424 CJK；claims 55（48 FACT/7 GAP） |
| l3-upgrade-evolution | `research/_worktrees/wt-u3` / `phase3/l3-upgrade-evolution` | `d4b0bfd`（Main `691e245`） | lane-report 15,482 CJK；claims 78（68 FACT/9 GAP/1 INFERENCE） |
| l4-verifier | `research/_worktrees/wt-u4` / `phase3/l4-verifier` | `f521e5b`（Main `9ec07be`）；rereview `ecca0c4`（Main `611e426`） | verifier-report 32KB/25 claims；rereview 8.6KB，PASS_WITH_FINDINGS |

Main 唯一 canonical writer；3 lane 只寫各自 `lanes/<lane>/`；Main cherry-pick 後同步 canonical
`research/aes-ckrs-loop-sqs-thc-global-domain-2026-12-26/` 並 push repo mirror。

## 4. HARNESS 七項職責

1. **Context**：680 檔 inventory→3 lanes→master table；Prompt/來源均為授權路徑。
2. **Skill**：AES 1.0.0 全棧 + CKRS 0.7.0 skill workflow；未用其他未授權憑證。
3. **Harness**：Main+sources 並行；read-only lanes；worktree disjoint；max active children=3。
4. **Trajectory**：`ckrs/searches/` 16 ledgers、`lanes/*/claims.json` 206 claims、
   `evidence/generation-corrections.md` 14 檔校正、`ckrs/jit-state.json` O0–O8。
5. **ToolRealization**：AES doctor/plan/lanes/host-probe/activation/grant/verify、CKRS
   brief/jit/search/evidence-verify/challenge/report-audit/manifest-build/verify 均當地實際執行。
6. **Verification**：fresh l4-verifier 第一輪 FAIL（4 P0：stale report-audit、佔位字串、
   N-04 欄數、N-08 假 provenance）→ 修補 → rereview PASS_WITH_FINDINGS（4 P0 全 CLOSED）；
   2 material claims claim-level VERIFIED，overall research_status BLOCKED。
7. **Evolution**：衝突/缺口保留 §10、reverse-audit；無 Owner 核准或 production claim；
   後續 U0–U7 波次 proposal（report §12）。

## 5. LOOP 結果（只依 receipt）

- AES doctor/version：`VERIFIED_READBACK`；CKRS tree pin `25df2984…e8a7a`。
- CKRS searches：16 ledgers、164,299 hits（exact-lexical，非語義判決）。
- CKRS verification：`C-P3-01`、`C-P3-02` 各 `VERIFIED`（3 sources/3 origins、quote-bound、
  challenge RESISTED）；overall `research_status=BLOCKED`（coverage channels 空）。
- CKRS report audit：`ok=true`、13/13 dims、680-file source coverage 1.0 heuristic、0 errors。
- Locator validation：827/827 valid、106 distinct cited files、0 invalid（membership only）。
- AES：plan-import、lanes validate、host-probe、activation M2、ticket/grant/verify-grant ALLOW；
  `aes loop audit` 為 `FAIL_CLOSED`（DOP/RCC/TRC/JIT/EDL/FSOC 缺件），保留於
  `control/receipts/aes-loop-audit.json`，不造假。
- CKRS delivery manifest：`ckrs/delivery-manifest.json`（file_count 54、manifest verify 0 issues）。
- AES root manifest：`AES-DELIVERY-MANIFEST.json`（finalization 生成並 verify）。
- GitHub：commit `e952b43` 已 push 並讀回 39/39 關鍵檔 SHA-256 全匹配
  （`control/receipts/github-readback.json`）；最終 delivery commit 的讀回見外部
  `FINAL_REMOTE_READBACK_PHASE3.json`。

## 6. 不可宣稱

無 L4 runtime/host/independent checker；無 L5 production/live/release。AES/CKRS local
receipts 全部 TEST_ENV_ONLY；verifier 是同模型內部 lane；report-audit/locator validation
不是語義真理或 Owner 核准。
