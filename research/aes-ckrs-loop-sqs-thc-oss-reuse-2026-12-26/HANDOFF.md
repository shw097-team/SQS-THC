# HANDOFF — 新 SESSION 續作指南（Phase 4 結案移交）

> 日期：2026-12-26（Asia/Taipei）
> 先讀：`research/00_SESSION_INDEX.md` → `CLOSEOUT.md` → Phase4 `README.md` → `ckrs/research-report.md`
> 主交付 commit：`7438a3cee03a2d14c1fb484d546b5284f763e0ea`；最終 closeout commit／readback 見 `research/_session_closeout_records/phase4/FINAL_REMOTE_READBACK_PHASE4.json`。
> 所有邊界持續有效：`TEST_ENV_ONLY`、`host_authenticity_verified=false`；不代表 Owner 核准／Host 實測／runtime／production／live／R16/R18。

## 1. 新 session 第一分鐘怎麼接

1. 讀 `research/00_SESSION_INDEX.md`（四階段 run、closeout records、repo mirror 位置）。
2. 讀 `CLOSEOUT.md`（結案範圍、交付位置、hygiene 行動）。
3. 唯讀開啟 Phase4：
   - `ckrs/research-report.md`（13 dims、完整證據與限制）
   - `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md` / `.json`
   - `deliverables/external_candidates.tsv`（61 列，全部 `HOLD_NOT_INSTALLED_NEED_FITGAP`）
   - `deliverables/minimal_self_build.tsv`（8 個最薄自建 invariant）
   - `replacement/sw-of-fhs-to-aes-phase4-matrix.md`
   - `taxonomy/adoption_taxonomy.md`
   - `lanes/l4-verifier/verifier-report.md`＋`rereview.md`
4. 若要核對交付與上推：讀 `control/acceptance-summary.json`、`control/receipts/github-readback.json`、`research/_session_closeout_records/phase4/FINAL_REMOTE_READBACK_PHASE4.json`、`AES-DELIVERY-MANIFEST.json`、`ckrs/delivery-manifest.json`。

## 2. 目前 repo / 檔案狀態（接手事實）

- Repo：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\repo\SQS-THC`
- Branch：`published-20261015`
- 最後主交付 commit：`7438a3cee03a2d14c1fb484d546b5284f763e0ea`（之後 closeout commit 同分支，見最終 readback）
- Remote：`https://github.com/shw097-team/SQS-THC`（branch `published-20261015`）
- Workspace canonical：`research/aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26`
- Source（唯讀，勿改）：`source/歷史資料庫`（680 檔／381,159,982 bytes／2,476,689 lines；unique SHA 635；duplicate SHA groups 41）
- 已 prune：全部 worktrees（`research/_worktrees`、`wt`、`wt2` 已移除）；local branch refs（`phase3/*`、`phase4/*`、`lane/*`、`upgrade/*`）保留。
- 已移除：`audit-view`、`audit-view-phase2`（derived views，可由保留腳本重建）；verifier `_work` scratch。
- Root 已無 `FINAL_*`；post-push receipts 在 `research/_session_closeout_records/phase3|phase4/`。
- **注意**：各 run 內歷史 `control/lanes.json`、`act*`、ticket/grant 仍記錄當時 worktree 路徑；因 worktree 已 prune，舊路徑不再存在。這是已結案 lane 的歷史 metadata，不是遺失；新工作請從 repo 建立新 worktree。**不要直接執行舊 lane 命令或重用舊 worktree path。**

### 建立新 worktree 的建議

```powershell
$repo = "C:\Projects\Agent_Workspace\SQS-THC_Workspace\repo\SQS-THC"
git -C $repo switch published-20261015
git -C $repo pull --ff-only origin published-20261015
git -C $repo worktree add "C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\_worktrees\wt-p5-u1" -b "phase5/<lane-name>" published-20261015
```

分支 refs 保留但不代表仍活躍；不得改寫已上推歷史。

## 3. 已完成 vs 未完成（新 session 不要重做已完成研究）

### 已完成（可直接引用，重跑前先確認無新授權/新需求）

- Phase 1–4 corpus research、意圖/原意/需求/技術/能力域與外部技術整合總表與研究報告。
- Phase4 61 候選裁決、14 domains、17 zones、10 blueprints、8 minimal invariants、63↔61 母數對帳。
- CKRS report-audit、JIT O0–O8 COMPLETE、evidence verify/challenge（2 material claims claim-level VERIFIED；整體 BLOCKED）、manifests。
- AES plan import/binding/activation/grant/verify；`aes loop audit` FAIL_CLOSED 保留；GitHub push/readback。
- 本 closeout：hygiene cleanup、receipts 歸位、CLOSEOUT/HANDOFF。

### 未完成／待 Owner 或實機（不可在未授權下自行宣稱或推進）

| 類別 | 待辦 | 為何未完成 / 必要條件 |
|---|---|---|
| 治理決策 | AES/CKRS 角色正式化；SWOF/FHS 未證需求承接；R5 SST supersession 範圍 | R3/R5 literal `AES`/`CKRS`/`PA-ASES`=0；需原 Owner/HGK CR；不得捏造已批准 |
| HOLD 衝突 | MLflow/Qlib `HARD_SOURCE_FITGAP_HOLD`；Hermes/OpenSpec/Spec Kit pin；ICT 34/35；80/83 B；FiveClocks alias；R1/R2 R09/R13/R16/R18 命名碰撞；R4 無 SWOF/FHS lineage | 來源矛盾未解，需原 Owner/FitGap/CR；不得作者私降 OPTIONAL 或自簽 |
| 實作缺口 | `src/kernel/fsdt/__init__.py` 為 PRE-SEEDED skeleton，price/quantity/contract_multiplier 用 Python float | 與 FSDT 禁未約束 float 有 gap；需獨立 implementation task 與 oracle，不可當金融核心完成 |
| 執行／runtime | 真 Windows/Hermes/Codex/XQ/FDA/Broker/Paper/Shadow/NRTV/production 測試 | 本 session 未執行；`FIN_ORDER=DENY`、`broker_live_submit` 永久 DENY；需另案授權與實機 probe |
| 外部工具導入 | 61 候選全部未安裝、未 license-cleared、未 Windows probe、未 consumer ACK、未 ProviderOFF/rollback 演練 | 必須逐項 `Need → FitGap → pin/version/SHA → license/ToS/rights → Windows/Host probe → POS/NEG fixture → consumer ACK → ProviderOFF → rollback/exit` |
| M0–M6 實施 | M0 邊界凍結 → M1 本地研究切片 → M2 TQAEP/ports → M3 真 repo E2E → M4 條件式試點 → M5 Host/XQ/Broker 唯讀 → M6 獨立 release 討論 | 全部仍為研究提案，未執行；M4/M5 需 Measured Need/Owner approval |
| AES loop audit | packaged runtime `FAIL_CLOSED`（DOP/RCC/TRC/JIT/EDL/FSOC 缺件） | 缺件保留、不造假補件；如要補齊須真原權威 receipts |
| 外部 web | fresh web 只 3 組摘要（OpenSpec、DuckDB/SQLite、pytest/Hypothesis）；MLflow/Hermes 未回傳；raw payload 不可重放；440 技術未逐項查核 | 若需正式採用，必須 fresh 官方 Repo/Release/LICENSE/probe；不可用本次摘要當 qualification |
| 資料權利 | FinMind/Shioaji/TWSE/TPEx/券商 API credentials/fee/rights/retention 未證 | 未證前僅 CONDITIONAL/唯讀候選；不接 live order |

## 4. 建議下一 session 的起點（二選一，先取得用戶指示）

1. **路線 A（預設、可自主研究）— M0/M1 最小本地切片**：以 Phase4 8 minimal invariants 與 BP-02/BP-03/BP-04 為起點，只做 schema/guard/fixture/POS-NEG oracle、SQLite FTS5＋DuckDB/Parquet as-of adapter、Pydantic/JSON Schema round-trip、pytest/Hypothesis property tests；**不安裝任何外部工具、不寫金融 Writer、不宣 qualified**。
2. **路線 B（治理優先）— 逐項向 Owner/HGK 提 CR**：先解 R3/R5 對 AES/CKRS literal 0、SWOF/FHS 未證、MLflow/Qlib HOLD、Hermes/OpenSpec pin、FiveClocks alias 與 R1/R2 角色命名；無 CR 不改研究結論。

建議新 session 開場提示（可直接複製）：
> 讀取 `C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26\HANDOFF.md`、`CLOSEOUT.md` 與 `research\00_SESSION_INDEX.md`；以 Phase4 已完成研究為 baseline，不要重做 Phase1–4。依 M0/M1 執行下一個授權範圍，保持 `src/kernel/fsdt`、R09/R00/R13/R16/R18、HG-KSEOS、`FIN_ORDER=DENY` 與 external `HOLD_NOT_INSTALLED_NEED_FITGAP`；若需決策先停 HOLD 問 Owner。

## 5. 接手檢查（建議新 session 先跑）

```powershell
$run = "C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26"
$repo = "C:\Projects\Agent_Workspace\SQS-THC_Workspace\repo\SQS-THC"
git -C $repo status --short
git -C $repo worktree list
python -B "C:\Users\user\.codex\plugins\cache\aes-fullstack-v100\ckrs\0.7.0\scripts\ckrs.py" report-audit --report "$run\ckrs\research-report.md" --brief-file "$run\ckrs\brief.json" --source-root "C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫" --strict-coverage --out "$run\ckrs\report-audit.recheck.json"
# 除非要更新 audit，否則 recheck 檔請清掉，不要把 recheck 留在 repo manifest 目錄
```

- Manifest 驗證 shas 以最終 readback/control receipts 為準；不要直接修改 `control/state.db` 或舊 receipts。
- 新產物請放新 run `research/<new-run-id>/` 並走相同 Goal/Plan/CKRS/AES 流程；不要污染已封存 Phase4 run。

## 6. 關鍵檔案地圖

| 用途 | 路徑 |
|---|---|
| Session index | `research/00_SESSION_INDEX.md` |
| Phase4 入口 | `research/aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26/README.md` |
| 研究報告 | `.../ckrs/research-report.md`、`.../deliverables/外部開源整合導入裁決總表_研究報告.md` |
| 總表 / 候選 / 最小自建 | `.../deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md`、`external_candidates.tsv`、`minimal_self_build.tsv` |
| SWOF/FHS 矩陣 | `.../replacement/sw-of-fhs-to-aes-phase4-matrix.md` |
| 稅則 | `.../taxonomy/adoption_taxonomy.md` |
| Verifier | `.../lanes/l4-verifier/verifier-report.md`、`rereview.md`、`claims.json` |
| CKRS | `.../ckrs/`（brief、jit-state、verification、evidence-ledger、report-audit、source-manifest、delivery-manifest） |
| AES | `.../control/`（goal-card、execplan、lanes、state.db、activation、receipts、acceptance-summary）、`.../AES-DELIVERY-MANIFEST.json` |
| Closeout records | `research/_session_closeout_records/phase3|phase4/` |
| 歷史 Phase1/2 records | `research/_session_phase1_2_records/` |
| Repo mirror | `repo/SQS-THC/research/aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26/` |

## 7. 不可違反的紅線（新 session 必讀）

- `SWOF`/`FHS` 尚未實作、無證可行；不得當可用基座；R3/R5 原文無 AES/CKRS literal，取代是研究推論需 Owner CR。
- `src/kernel/fsdt` 唯一金融 Writer；R02/R09/R00/R13/R16/R18、HG-KSEOS、`FIN_ORDER=DENY`、PIT/Rights/ClosedBar、BoR/UNKNOWN reconcile、claim ceiling、三 OFF baseline 不可外包／刪除。
- 所有外部方案均 `HOLD_NOT_INSTALLED_NEED_FITGAP`；未經 Need/FitGap/pin/license/Windows probe/consumer/ProviderOFF/rollback 不得稱 installed/qualified。
- 任何作者設計、local receipt、hash、CI green、web hit、manifest、report-audit coverage 不得升格為 Owner 核准／Host attestation／runtime／production／live／R16/R18。
- AES/CKRS local receipts 均 `TEST_ENV_ONLY`、`host_authenticity_verified=false`；`aes loop audit FAIL_CLOSED` 不得造假補 TRC/EDL/FSOC。
- 憑證只可自 `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt` 於記憶體／env 讀取，不得寫入任何 artifact／log／git／回覆；push 需另授權路徑。