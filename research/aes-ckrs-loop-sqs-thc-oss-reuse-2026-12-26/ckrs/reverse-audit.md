# Reverse Audit / 反證與聲稱上限（Phase 4）

## 1. Claim-ceiling 反查

| 可能被過度宣稱的主張 | 反證 | 處置 |
|---|---|---|
| 「61 個外部候選已導入／已合格」 | 本研究未安裝任何套件；R3/R5 440/513/54/378 是設計分母；web hit 只證公開資料存在 | 全部保持 `HOLD_NOT_INSTALLED/NEED_BIND`；須 Need/FitGap/pin/license/probe/consumer/ProviderOFF/rollback |
| 「440/513/54/378/972 是服務數或採購清單」 | R3 明示 440 是設計施工矩陣、不能因 513 行部署 513 套件；54 Golden 全 EXPECTED_NOT_OBSERVED；378=54×7；972=18×54 候選配對；R5 SST L453 分開計數 | 禁止相加或當安裝數；保留逐 ID 母數 |
| 「SWOF/FHS 已實作／可作基座」 | R5 L1/SST 判 `SWOF_ABI_UNBOUND`、`HOST_PENDING`、`REPO_UNBOUND`；三 OFF baseline 是設計命題 | 不當 installed/base；需求以 AES 全棧或已證外部工具承接 |
| 「R3/R5 歷史已採納 AES/CKRS」 | R3 65 檔、R5 82 檔對 AES/CKRS/PA-ASES literal=0；AES/CKRS 是 Phase1–4 推論與本地控制面 | 標研究推論，需 Owner CR 正式化 |
| 「R3 r4 或 R5 SST 已正式取代全部舊冊」 | r4/SST 自標 AUTHOR_DESIGN_ONLY、original_reader_ack NOT_OBSERVED/UNBOUND、HOST_PENDING、REPO_UNBOUND、SUPERSESSION_PENDING、Q/H open | 多世代並列，不自動採取代權 |
| 「MLflow/Qlib 可由作者降為 OPTIONAL」 | R3 技術選型 ECP_TECH43 將 MLflow TECH-14、Qlib TECH-15 列 HARD；同檔 TOOL54 又列 RESEARCH_ONLY/EVAL；L1107 明列 HARD_SOURCE_FITGAP_HOLD | 保留 HARD_SOURCE_FITGAP_HOLD；交原 Owner/FitGap |
| 「R4 專業文獻是 SQS 的正式選型或 lineage」 | R4 117 檔對 SWOF/FHS/SQS-THC/GENIE/OpenSpec/AQTDT literal 0；全屬專業方法／研究語料 | 只作 G0 method/reference；不當 requirement/admission |
| 「CI green / SBOM / 簽章 / OTel = R16/R18/Publisher」 | R5 SST L449 明示 SBOM 不能當 R18 Publisher；工具/CI/簽章只作 release scope 證據 | 不得取代 Checker/Publisher/Owner；僅作 evidence envelope |
| 「GUI ACK / Paper / Backtest / 研究 PnL = Broker Fill 或 Active 策略」 | R5 7 slots L586 `broker_live_submit` 禁建 Token/Connector、全數 DENY；R3 能力鑑定 L1252 金融/世界效果不可由 SWOF/FDA/XQ UI 替代 | 全部只作 Candidate/read-only projection；Live DENY |
| 「175+ claims 全 VERIFIED」 | CKRS 只對 2 個 material claims claim-level VERIFIED；整體 research_status=BLOCKED（coverage channels 空） | 分開呈現；其餘 185 claims 為文件/GAP/INFERENCE，不升格 |
| 「report-audit coverage 1.0 = 全 680 檔語義深讀」 | coverage 只按檔名/路徑文字出現；corpus 381MB；本次為全量 inventory/metadata + 三 lane 抽讀 | 標 heuristic；不作閱讀率或真理證明 |
| 「AES loop audit PASS / receipts 是 Host attestation」 | 本 session 重跑 packaged runtime 預期 FAIL_CLOSED（DOP/RCC/TRC/JIT/EDL/FSOC 缺件）；local receipts TEST_ENV_ONLY、host_authenticity_verified=false | 保留 FAIL_CLOSED，不造假補件；不宣 production/Host |
| 「fsdt skeleton 已是金融核心完成」 | worktree `src/kernel/fsdt/__init__.py` 自標 PRE-SEEDED skeleton，且 price/quantity/contract_multiplier 用 Python float | 保留 implementation gap；不作金融核心完成證明 |
| 「63 U1 與 61 A 可相加／是漏列」 | l1 survey 63 U1 含合併/重複觀測與內部 SWNDF 概念；Main 61 A 是導入裁決列並補入 Phase2/3 registry 候選 | 標明不同分析單位；對帳於 adoption_summary.json；不相加 |

## 2. 已跑的實證反查

- `C-P4-01` challenge query `release: GRANTED` → `RESISTED`、3 candidates、0 match；3 個不同來源檔 claim-level VERIFIED。
- `C-P4-02` challenge query `HOST_INSTALLED: YES` → `RESISTED`、3 candidates、0 match；3 個不同來源檔 claim-level VERIFIED。
- 兩者均為 local line scan，不證明全 680 檔不存在其他反例；整體 `research_status=BLOCKED`。

## 3. Open HOLD / Conflict

1. 世代正式 supersession 範圍未定：r4 11-15 / R5 L0-L2 11-17 / R5 SST 11-21；無 Owner/Reader。
2. 日期衝突：14 檔 effective_date 污染；已人工校正。
3. ICT Object 34/35；34 Upstream+1 Owner Pending。
4. 80 vs 83 B 字面；`CR-B-80-VS-83_OPEN`；B 為動態 bounded 包。
5. FHS 五 Seam vs 七根正交、無映射；兩套 SWOF 8 Port 命名。
6. FiveClocks alias：R3 r4 event_at/observed_at/available_at/known_at/decision_as_of vs FSDT DOC-06 canonical。
7. MLflow/Qlib ECP HARD vs DOC17 RESEARCH_ONLY → `HARD_SOURCE_FITGAP_HOLD`。
8. Hermes/OpenSpec/Spec Kit 版本漂移與 `HOST_PENDING/NOT_INSTALLED`。
9. R1/R2 角色 R09/R13/R16/R18 命名碰撞。
10. R4 與 SWOF/FHS/SQS-THC 無歷史連結。
11. R5 SST 自述 Q01–Q03/H01–H12/SUPERSESSION_PENDING 未關。
12. `src/kernel/fsdt` skeleton float 與 FSDT 禁未約束 float gap。

## 4. Verifier

- `lanes/l4-verifier/verifier-report.md` / `rereview.md` / `claims.json`：同模型 fresh verifier lane，非外部 R16/R18、非人類簽章、非 host attestation；findings 修補記錄見 lane 與 Main，但不構成 Owner 核准。