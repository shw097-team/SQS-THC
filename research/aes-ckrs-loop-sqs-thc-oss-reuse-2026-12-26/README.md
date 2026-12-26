# SQS-THC 外部開源／工具／整合方案最大化導入與最小自建 — Phase 4（AES 1.0.0 × CKRS 0.7.0 LOOP）

以本 session Phase 1–3 研究（意圖／原意／需求總表、全域研究鑑定、全域產品／技術／功能／能力域及外部技術整合總表與研究報告）為主角度，對
`source/歷史資料庫`【1】～【5】全部 **680 檔**（381,159,982 bytes）重新研究、交叉比對與鑑定評估，產出「可大幅導入外部成熟 OSS／插件／工具／套件／實際整合方案」的逐域裁決總表與研究報告，讓自建僅保留最小、最簡、最薄、最快的保護核心。

## 先讀這六件

1. **研究報告**：`ckrs/research-report.md`（13 requested dimensions + 680 檔附錄；中文副本 `deliverables/外部開源整合導入裁決總表_研究報告.md`）
2. **導入裁決總表**：`deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md` / `.json`（61 候選、14 domains、17 zones、10 blueprints、8 minimal invariants）
3. **外部候選逐項表**：`deliverables/external_candidates.tsv`（A-01..A-61，含 adoption_status=`HOLD_NOT_INSTALLED_NEED_FITGAP`）
4. **最小自建邊界**：`deliverables/minimal_self_build.tsv`（M-01..M-08）＋ `lanes/l2-minimal-core/lane-report.md`
5. **SWOF/FHS 取代矩陣**：`replacement/sw-of-fhs-to-aes-phase4-matrix.md`（實質逐項矩陣，含 8 SWOF ports、五 Seam、七根、17 技術區與 Phase4 對映）
6. **各 lane 證據**：`lanes/l1-external-adoption/`（72 claims）、`lanes/l2-minimal-core/`（50）、`lanes/l3-source-wheels/`（65）、`lanes/l4-verifier/`（verifier report + rereview）

## 完整交付清單

| 路徑 | 內容 |
|---|---|
| `ckrs/research-report.md` | canonical 研究報告（13 dimensions + 680 檔附錄索引） |
| `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md/.json` | 可讀＋結構化導入裁決總表 |
| `deliverables/adoption_summary.json` | 決策統計、63 U1 vs 61 A 對帳、not_claimed |
| `deliverables/domain_adoption_decisions.tsv` | 14 域裁決（含 evidence 錨點） |
| `deliverables/technical_zone_adoption.tsv` | 17 技術區塊對映 |
| `deliverables/external_candidates.tsv` | 61 列外部／既有候選（決策、native capability、整合模式、thin self-build、boundary、source_ref、status） |
| `deliverables/integration_blueprints.tsv` | 10 個實際整合藍圖 BP-01..BP-10 |
| `deliverables/minimal_self_build.tsv` | 8 個最薄自建 invariant M-01..M-08 |
| `deliverables/外部開源整合導入裁決總表_研究報告.md` / `外部開源整合導入裁決總表.md` / `.csv` | 中文檔名副本與合併 CSV |
| `replacement/sw-of-fhs-to-aes-phase4-matrix.md` | SWOF/FHS → AES 全棧／外部工具實質取代矩陣 |
| `taxonomy/adoption_taxonomy.md` | 七模式 adoption taxonomy、四層正交分類、最小化判準 |
| `tools/external-tool-evidence-phase4.md` + `web-evidence-phase4.json` | 本輪 fresh web 3 組觀測與 Phase2/3 baseline 外部工具證據 |
| `lanes/l1-external-adoption/` | 外部 adoption survey（72 claims） |
| `lanes/l2-minimal-core/` | 最小自建／protected core（50 claims） |
| `lanes/l3-source-wheels/` | R1–R5 具名輪子／440 registry／用戶原意（65 claims） |
| `lanes/l4-verifier/` | fresh verifier lane（verifier-report.md + claims.json + rereview.md） |
| `ckrs/` | brief、jit-state（O0–O8）、searches、verification、evidence-ledger、coverage-matrix、reverse-audit、intent-quotes、source-manifest、report-audit、query-summary、delivery-manifest |
| `evidence/` | corpus-inventory、corpus-map、generation-corrections、locator-validation |
| `control/` | goal-card、execplan、lanes、state.db、activation、AES/CKRS receipts、acceptance-summary |
| `analysis/` | acceptance-cases、harness-loop、cross-source-synthesis |
| `AES-DELIVERY-MANIFEST.json` | AES 相對路徑 delivery manifest |
| `scripts/` | inventory、table build、source manifest、append index、locator validate、evidence verification、acceptance、github readback |

## 不可妥協的邊界

- **SWOF／FHS 是尚未實作、無證可行的基座／技術**；R3/R5 原文 `AES`／`CKRS`／`PA-ASES` literal=0；AES 全棧／外部工具取代是研究推論，需 Owner CR。
- **金融與治理主權不可外包**：`src/kernel/fsdt` 唯一金融 Writer、R02/R09/R00/R13/R16/R18、HG-KSEOS、`FIN_ORDER=DENY`、BoR/UNKNOWN reconcile、PIT/Rights/ClosedBar。
- **61 個外部候選全部是研究裁決，不是已安裝／已 license-clear／已 Windows probe／已合格**；每列 `adoption_status=HOLD_NOT_INSTALLED_NEED_FITGAP`。MLflow/Qlib 維持 `HARD_SOURCE_FITGAP_HOLD`（ECP HARD vs DOC17 RESEARCH_ONLY）。
- **AES/CKRS local receipts 全部 `TEST_ENV_ONLY`、`host_authenticity_verified=false`**；packaged `aes loop audit` 預期 `FAIL_CLOSED`，不造假補 TRC/EDL/FSOC。
- **Fresh web 覆蓋不對稱**：本輪記錄 3 組（OpenSpec、DuckDB/SQLite、pytest/Hypothesis；Hypothesis latest 6.179.2/quickstart 6.179.0）；MLflow/Hermes 未回傳，只沿用 Phase2/3 baseline；440 技術未逐項 web 查核；raw web replay 不可用已列 limitation。
- **Implementation gap**：worktree `src/kernel/fsdt/__init__.py` 是 PRE-SEEDED skeleton 且價格／數量用 Python float，不能當金融核心完成證明。
- **Verifier 是 same-model 內部 lane**，不是外部 R16/R18、不是人審或 Host attestation；CKRS 整體 `research_status=BLOCKED`，僅 2 material claims claim-level `VERIFIED`。

## 驗證與重跑（摘要）

```powershell
$run = "C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26"
python -B "$run\scripts\build_phase4_tables.py"
python -B "$run\scripts\make_deliverable_copies.py"
python -B "$run\scripts\append_source_index.py"
python -B "$run\scripts\run_evidence_verification.py"
python -B "$run\scripts\build_source_manifest.py"
python -B "$run\scripts\validate_locators.py" ...  # 見 analysis/harness-loop.md
```

CKRS report-audit / jit-advance / ledger-summary / manifest-build / manifest-verify 與 AES plan import-native、host-probe、bind-ckrs-v050、orchestrate activate/next/grant/verify-grant、loop audit、manifest-build/verify-manifest 的 receipts 位於 `ckrs/` 與 `control/receipts/`；最終 GitHub readback 見 `control/receipts/github-readback.json` 與 session closeout records `research/_session_closeout_records/phase4/FINAL_REMOTE_READBACK_PHASE4.json`。

所有產物在 workspace `research/` 為 canonical；repo `research/aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26/` 為 push 鏡像。
## 結案與移交

- `CLOSEOUT.md`：Phase 4 結案狀態、交付放置稽核與最終驗證。
- `HANDOFF.md`：新 session 接手、未完成事項、紅線與起點。
- `ENGINEERING_HYGIENE.md`：workspace 生命週期清理與 mirror/worktree/derived-view 紀錄。
