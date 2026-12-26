# HARNESS / LOOP / JIT Orchestration Trace — Phase 4

## 1. Goal / Plan / TASKS

- Mission: `SQS-THC-AES-OSSREUSE-20261226`
- Goal: `goal-sqs-thc-oss-reuse-loop`
- Plan: `plan-sqs-thc-oss-reuse-loop`
- Base commit: `8c8c4484eae422df8b3ec2ff42645b60c693bd30` (Phase 3 final)
- GoalCard: `control/goal-card.json`
- ExecPlan: `control/execplan.json`（T01–T12、write scopes、acceptance refs、rollback refs）
- Lane matrix: `control/lanes.json`（3 research lanes + 1 verifier lane、disjoint worktrees）
- Acceptance ledger: `analysis/acceptance-cases.tsv`（AC-01..AC-12，对应 T01–T12）

## 2. JIT + HARNESS + LOOP + Dynamic DAG

1. CKRS `brief` 建立 OutcomeContract：13 requested dimensions、source inventory required、minimum_depth=multi_lane；`ckrs/brief.json`。
2. `jit-init` 建立 O0–O8 動態 DAG；`jit-advance` 依實際 artifact 推進，不用靜態清單假完成。
3. O0：680 檔 corpus inventory / generation correction / Phase1–3 lineage。
4. O1：12 scoped exact-lexical query ledgers（字面檢索，非語義判決）。
5. O2：13 dimensions + 七模式 taxonomy outline。
6. O3：三條研究 lane 並行 + Main 合成；所有 lane 以 disjoint worktree 與寫入範圍隔離。
7. O4：coverage gap check（13/13 dims、0 missing dims、strict report-audit coverage）。
8. O5：material claim provenance + evidence axes；CKRS evidence-verify/challenge 2 個 material claims。
9. O6：triggered challenge / independent check（本次由 `l4-verifier` fresh lane 執行；triggered=true，不得 SKIPPED）。
10. O7：single canonical report finalization（`ckrs/research-report.md` + 中文副本）。
11. O8：coverage / citations / source manifest / delivery manifest / budget / consistency 檢查。

## 3. Parallel lane execution

| Lane | Worktree | Branch | Output | Claims | 狀態 |
|---|---|---|---|---|---:|---|
| `l1-external-adoption` | `research/_worktrees/wt-p4-u1` | `phase4/l1-external-adoption` | `lanes/l1-external-adoption/lane-report.md` + `claims.json` | 72 | DONE + cherry-pick |
| `l2-minimal-core` | `research/_worktrees/wt-p4-u2` | `phase4/l2-minimal-core` | `lanes/l2-minimal-core/lane-report.md` + `claims.json` | 50 | DONE + cherry-pick |
| `l3-source-wheels` | `research/_worktrees/wt-p4-u3` | `phase4/l3-source-wheels` | `lanes/l3-source-wheels/lane-report.md` + `claims.json` | 65 | DONE + cherry-pick |
| `l4-verifier` | `research/_worktrees/wt-p4-u4` | `phase4/l4-verifier` | `lanes/l4-verifier/verifier-report.md` + `claims.json` + `rereview.md` | 20 | verifier report commit `0b9b14e`; rereview commit `6e1744e`; verdict PASS_WITH_FINDINGS; P0=0 |

Research lane commits：
- l1 `efef1f8bec5ba5e779aadd4ee4146bae30bcaf87`（cherry-pick `fa01a0e`）
- l2 `af17e373f6501e8b3e68696d842d11fd666e9ca6`（cherry-pick `6660056`）
- l3 `1ed6a4c90e2fe24c74a1d7c262fd679fb409f783`（cherry-pick `b5c5af9`）

## 4. LOOP 停止條件與失敗保留

- 授權來源不可讀、CKRS/AES gate fail 無誠實處理、衝突無 Owner 裁決、GitHub readback 失敗、使用者取消 → 停止並保留實際狀態。
- `aes loop audit` packaged runtime 若缺 DOP/RCC/TRC/JIT/EDL/FSOC 工件即 `FAIL_CLOSED`，本 run 保留 receipt，不補造通過。
- 所有 local receipts 為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`；verifier 不是外部 R16/R18。
- JIT state 的 required nodes 全 DONE 後才可 `COMPLETE`；overall CKRS `research_status=BLOCKED` 與 claim-level `VERIFIED` 分開保留。