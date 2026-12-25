# HARNESS + LOOP + Dynamic DAG Trace（Phase 2 升級研究）

> 本檔是人可讀的執行軌跡，**不是** AES 簽發的 JIT routing receipt，也**不是**把
> mounted AES `loop audit` 的失敗改寫成 PASS。機器可讀的權威回執在
> `control/state.db`、`control/receipts/*.json`、`ckrs/jit-state.json`。
> 所有 local receipts：`TEST_ENV_ONLY`、`host_authenticity_verified=false`。

## 1. Goal → PLAN/TASKS → Activation

- **Goal**：`goals__create_goal`（thread `01a2ad4c-fc0f-7c12-a5b5-ef4586750678`）；
  portable goal `control/goal-card.json` 的 `goal-sqs-thc-aes-upgrade-loop`
  （mission `SQS-THC-AES-UPGRADE-20261225`）。
- **PLAN**：`PLAN.md` / `TASKS.tsv` → `control/execplan.json` 12 tasks `T01..T12`；
  `aes plan import-native` 產生唯一 ACTIVE PlanRevision（`control/receipts/plan-import.json`）。
  *註：`aes plan validate` 的 legacy 形狀要求 `task.id`/`task.lane`；本 run 的
  execplan 用 `task_id`/`lane_id`，由 `plan import-native` 的 normalizer 正確轉換後
  通過 legacy DAG 驗證；原樣 `plan validate` 會回 `task.id 必須是非空字串`，此點
  如實記錄，不改寫 receipt。*
- **Lanes**：4 條 disjoint read-only lanes（`l3-upgrade-blueprint`、
  `l1-upgrade-intent`、`l2-tech-selection`、`l4-verifier`），4 個真實 git worktrees
  `wt2/wt-u1..u4`，base commit `ff0a732`；`aes lanes validate --ckrs-full` 回
  `ok=true`、`lane_count=4`、`worktree_isolation_verified=true`
  （basis 為 `DECLARED_PLANNED_PATHS_ONLY_NOT_FILESYSTEM_ATTESTED`）。
- **Host probe**：`control/host-receipt.json` 為 `LOCAL_PROCESS_PROBE`（git/codex/
  git worktree 可讀），非 host attestation。
- **Activation**：`bind-ckrs-v050` → `orchestrate activate --mode M2 --ckrs-full`
  → `orchestrate next` → `orchestrate grant` → `orchestrate verify-grant`；
  實際結果見 `control/receipts/`、`control/activation.json`。

## 2. Dynamic JIT DAG（CKRS O0–O8）

由 `ckrs jit-init` 建立、僅用 `ckrs jit-advance` 推進（`ckrs/jit-state.json`）：

| Node | 目的 | 本次實際狀態 |
|---|---|---|
| O0 | corpus map / prompt obligations | DONE：664 files inventory / R3 65 主標的 |
| O1 | parallel targeted retrieval | DONE：12 scoped exact-lexical ledgers（`ckrs/searches/`） |
| O2 | coverage outline across 12 dimensions | DONE：`ckrs/coverage-outline.md` |
| O3 | deep read / cross-document synthesis | DONE：3 lanes + patch + replacement |
| O4 | coverage gap check | DONE：strict report-audit `ok=true`、12 dimensions、coverage 1.0（無 O1b/O3b gap） |
| O5 | material-claim provenance/evidence axes | DONE：2 material claims VERIFIED（claim-level）；overall research_status BLOCKED（coverage channel 空） |
| O6 | triggered challenge / independent check | triggered=true；`l4-verifier` fresh lane + 2 CKRS challenge receipts（見下） |
| O1b/O3b | gap re-read / gap synthesis | 未觸發（O4 無 gap） |
| O7 | single canonical report | `ckrs/research-report.md` 定稿（含 65 檔 R3 索引） |
| O8 | coverage/citations/manifest/consistency | report-audit + ledger-summary + manifest-build/verify + AES receipts |

## 3. 多子代理並行（實際）

| Lane | worktree / branch | 實際產物 | commit |
|---|---|---|---|
| `l3-upgrade-blueprint` | `wt2/wt-u3` @ `upgrade/l3-blueprint` | `lanes/l3-upgrade-blueprint/lane-report.md`、71 claims | `3e41481` |
| `l1-upgrade-intent` | `wt2/wt-u1` @ `upgrade/l1-intent` | `lanes/l1-upgrade-intent/lane-report.md`、99 claims | `ef73ec8` |
| `l2-tech-selection` | `wt2/wt-u2` @ `upgrade/l2-tech` | `lanes/l2-tech-selection/lane-report.md`、54 claims、`web-evidence.json` | `ebe0d26` |
| `l4-verifier` | `wt2/wt-u4` @ `upgrade/l4-verifier` | `lanes/l4-verifier/verifier-report.md`、claims | 見 lane commit / 本 run 收斂 |

Main 是唯一 canonical writer；3 條來源 lane 的 commit 由 Main cherry-pick 整合，
Main 再做 patch/replacement/report 合成。子代理皆只寫自己的 disjoint scope。

## 4. HARNESS 七項職責對照

1. **邊界/權限**：scope 以 `control/scope.json`、`control/lanes.json`、AES
   Grant/write_scope 界定；子代理只讀/只寫獲配路徑。
2. **計畫/依賴**：`TASKS.tsv`/`execplan` 依賴 DAG；AES `orchestrate next` 只發
   可執行 ticket，`verify-grant` 每次重新驗 grant/lease/plan。
3. **證據/可追溯**：每個 lane 有精確 locator + claim kind；CKRS evidence-verify/
   challenge 真跑；web-evidence 分 fresh/R3-secondary。
4. **驗收**：`analysis/acceptance-cases.tsv`；只依實際 receipt 填 COMPLETED；
   未驗證者保留 IN_PROGRESS/PLANNED。
5. **停止/恢復**：`control/state.db` 保存 PlanRevision/ticket/grant；CKRS
   `jit-state.json` 保存節點/事件；`control/stop`/resume 與 effect UNKNOWN 概念保留。
6. **復原/回滾**：git commit 可 revert；worktrees 隔離；來源 bytes 不改寫；
   R3 的 rollback/reconcile 屬設計義務，非本輪執行。
7. **不冒充**：所有 receipts `TEST_ENV_ONLY`；host_authenticity_verified=false；
   無 R16/R18/外部 attestation；`aes loop audit` 失敗如實保留。

## 5. LOOP 結果（只依 receipt 摘要）

- AES doctor：`VERIFIED_READBACK`（AES 1.0.0 / AMBP 2026.12.23-r14 + CKRS 0.7.0；
  CKRS tree pin `25df2984…e8a7a`）。
- CKRS：12 query ledgers、36,903 total hits（exact-lexical，不是語義判決）；
  strict report-audit `ok=true`；manifest verify 見 receipt。
- CKRS verification：`C-P2-01`、`C-P2-02` 各 `VERIFIED`（3 獨立檔、quote-bound、
  challenge RESISTED）；整體 `research_status=BLOCKED`（coverage channels 空）。
- AES：plan import-native、lanes validate、host-probe、bind-ckrs-v050、activation M2、
  ticket、grant、verify-grant receipts 見 `control/receipts/`；AES `loop audit`
  packaged runtime 結果以 `control/receipts/aes-loop-audit.json` 為準，不修改。

## 6. 明確未達 / 不可宣稱

- 無 L4 runtime/host/真正獨立 checker；無 L5 production/live/release。
- `l4-verifier` 為同模型內部 lane，不是組織或模型獨立認證。
- `aes loop audit` 不是 PASS（見 receipt）；CKRS `research_status` 仍 BLOCKED
  （coverage channels 空），不得誤讀全部 claim 已驗證。
- 本檔與所有 receipt 不含憑證/token。
