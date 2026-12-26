# Fresh Verifier Report：Phase 4 外部開源導入研究與裁決總表

> **Verifier lane**：`l4-verifier`（fresh read-only verifier）  
> **Worktree**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\_worktrees\wt-p4-u4`  
> **受審 Main run**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26`（唯讀）  
> **受審來源**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫`（唯讀）  
> **Verdict**：`PASS_WITH_FINDINGS`  
> **P0_COUNT=0**；`P1_COUNT=2`；`P2_COUNT=2`  
> **Claim ceiling**：本報告僅是 fresh verifier 的唯讀一致性、母數、locator 與宣稱上限審查；不是 Owner 核准、不是外部 R16／R18、不是 Host attestation，也不把研究裁決升格為已安裝、已合格、production 或 live。

## 1. 裁決摘要

本輪 fresh verifier 對 Main 的報告、裁決總表、TSV／JSON、外部證據、替代矩陣、taxonomy、三條研究 lane、世代校正與控制檔進行交叉核對。核心結論如下：

1. **母數與決策分布正確**：六個外部決策類別為 `ADOPT_THIN_ADAPTER` 12、`CONDITIONAL_PILOT` 16、`DIRECT_ADOPT_NATIVE` 14、`DO_NOT_BUILD` 5、`REFERENCE_ONLY` 12、`REUSE_EXISTING_NATIVE` 2，合計 61。`external_candidates.tsv`、master JSON、master Markdown 與 `adoption_summary.json` 一致；另有 14 domain、17 technical zone、10 blueprint、8 minimal self-build invariant，亦與 TSV／JSON／Markdown 相符。
2. **63 U1 與 61 A 的母數對帳存在且未被相加**：l1 lane report 確有 U1-01 至 U1-63 共 63 個不重複觀測列；Main 總表確有 A-01 至 A-61 共 61 個導入裁決列。`adoption_summary.json` 與 master JSON 均保留 `candidate_count_reconciliation`，明文指出兩者是不同分析單位、不可相加，也不是安裝數。
3. **13 dimensions 的 report-audit 通過**：`ckrs/report-audit.json` 的 `ok=true`、`missing_dimensions=[]`，requested 與 covered 均為 13；重算 `research-report.md` 的 SHA-256、bytes、lines、non-whitespace chars 均與 audit 完全一致。
4. **fresh web 邊界保守**：`tools/web-evidence-phase4.json` 與 `tools/external-tool-evidence-phase4.md` 僅稱本輪 5 條查詢中實際回傳 3 組（OpenSpec；DuckDB／SQLite；pytest／Hypothesis），MLflow 與 Hermes v0.23.2 明列本輪未回傳，只能沿用 Phase2／Phase3 baseline，且 baseline 明確不是 fresh。報告正文亦無把 MLflow／Hermes 寫成本輪 fresh 查核結果。
5. **未發現 installed／qualified 誇大**：所有相關文件中的 installed／qualified／已安裝／已合格字樣，均位於否定、警示、待證、不可支持或未核准語境；外部裁決一律明示只是研究候選與導入建議，不是已安裝、已 license-cleared、已 Windows probe、已 production 或已合格。母數對帳亦明示 61 列仍為 `HOLD_NOT_INSTALLED`。
6. **硬邊界與 HOLD 保留**：`src/kernel/fsdt` 唯一金融 Writer／protected core、`FIN_ORDER=DENY`、R00／R02／R09／R13／R16／R18／HG-KSEOS 不可外包均保留；SWOF／FHS 未被說成已實作；R3／R5 原文 `AES`／`CKRS`／`PA-ASES` literal 為 0；MLflow／Qlib 的 `HARD_SOURCE_FITGAP_HOLD`、Hermes `HOST_PENDING`、R4 無 SWOF／FHS／SQS-THC lineage、14 檔日期污染校正、fsdt skeleton 的 float implementation gap、CKRS 整體 `research_status=BLOCKED` 均有保留。
7. **未達 P0，但有兩項 P1 與兩項 P2**：核心母數、裁決表與 redline 沒有重大不實；然而 Main 目前缺少報告所稱已保留的多個 AES／GitHub 控制 receipts 與 delivery／readback 檔，且 `replacement/sw-of-fhs-to-aes-phase4-matrix.md` 只有 Phase 4 addendum、沒有實質逐項矩陣列；另有每列狀態欄位未機器化與 web 無原始回執的追蹤性缺口。因此裁決為 `PASS_WITH_FINDINGS`，不判定為 `FAIL`。

## 2. 方法、抽樣與證據界線

### 2.1 實作方法

本次以 Python 直接唯讀解析 Main 檔案並重算下列項目：

- 解析 `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json` 與五個 TSV，逐列比對所有欄位值，確認不是只比數量而是 JSON list 與 TSV dict list 完全相同；
- 解析 master Markdown 的各區表格與 ID，核對 D-01..D-14、Z-01..Z-17、A-01..A-61、BP-01..BP-10、M-01..M-08 的數量與連續性；
- 讀取 `adoption_summary.json`、master JSON `counts`、`candidate_count_reconciliation` 與各 TSV 的 decision 聚合，互相核對決策計數；
- 讀取三條 lane 的 `claims.json`，檢查條數、ID、kind 聚合與欄位完整性；
- 重算 `research-report.md` 的 SHA-256、bytes、行數與非空白字元數，比對 `ckrs/report-audit.json`；
- 針對 lane claims 的 R1–R5 來源 locator 做自動化解析，對應到 `source/歷史資料庫` 的五個 root，檢查檔案存在、行號界線，並以空白正規化後比對 `short_quote`；
- 另以 report §14 的來源 locator 與 lane claims 的代表條目建立 27 條人工可讀抽查表，逐條記明檔案存在、行界與短引結果；
- 直接掃描來源 `【3】升級規劃` 65 檔與 `【5】舊版封存` 82 檔的 `AES`、`CKRS`、`PA-ASES` literal；並抽核 `【4】專業技術文檔` 117 檔之 lineage 關鍵字；
- 掃描 installed／qualified／已安裝／已合格等字樣所在行，檢查是否存在肯定式誇大；
- 檢查 generation correction 的 14 檔位移與 R3／R5 分佈；
- 交叉檢視 report、master table、`tools/*`、`replacement/*`、`taxonomy/*` 與 acceptance／control 檔的引用是否存在。

### 2.2 為何這是抽樣而非全語義證明

本輪的 locator 與短引檢查只能證明：檔案存在、行號在界內、短引文字可在指定行或區間找到。它**不能**證明長篇語義一定支撐每個推論，也不能證明所有 680 檔已逐行深讀。`evidence/locator-validation.json` 自身亦明示其 49/49 僅為 membership／bounds，不是 semantic entailment；`report-audit` 的來源覆蓋也是檔名字串 heuristic，不是閱讀率證明。故此處的「通過」限於結構、文字、母數、宣稱邊界與一致性，不擴張為外部審查或 runtime 認證。

## 3. 核心檢核結果

| 檢核項目 | 觀察 | 判定 |
|---|---|---|
| 決策計數 | 12 + 16 + 14 + 5 + 12 + 2 = 61；TSV、JSON、Markdown、summary 一致 | 通過 |
| 其他表數 | domain 14、zone 17、blueprint 10、minimal 8；三個載體一致 | 通過 |
| 63 U1 vs 61 A | U1-01..U1-63 與 A-01..A-61 均存在；對帳欄存在；兩數未相加 | 通過 |
| 13 dims audit | `ok=true`、13/13、missing=[]；report SHA／bytes／lines 重算相符 | 通過 |
| Fresh web | 5 條查詢、只稱 3 組回傳；MLflow／Hermes 本輪未回傳且非 fresh | 文字邊界通過；追蹤性列 P2 |
| 外部工具狀態 | 無肯定式 installed／qualified；全體研究候選且 HOLD_NOT_INSTALLED 陳述存在 | 無誇大；逐列欄位列 P2 |
| SWOF／FHS | 明列未實作、無證、`SWOF_ABI_UNBOUND`、`HOST_PENDING`、`REPO_UNBOUND` | 通過 |
| R3／R5 literal | 對 65＋82 檔直接掃描：`AES`、`CKRS`、`PA-ASES` 均為 0 | 通過 |
| R4 lineage | 對 117 檔直接掃描：`SWOF`、`FHS`、`SQS-THC`、`GENIE`、`OpenSpec`、`AQTDT` 均為 0 | 通過 |
| Protected core | `src/kernel/fsdt`、R09／R00／R13／R16／R18、HGK、`FIN_ORDER=DENY` 均保留 | 通過 |
| MLflow／Qlib 衝突 | `HARD_SOURCE_FITGAP_HOLD` 在 report、table、tools、三條 lane 均有保留 | 通過 |
| 日期校正 | inventory raw 547／110／23 轉為 corrected 533／124／23；R3 6＋R5 8＝14 檔自 G0 移入 G1／G2 | 通過 |
| 重要 HOLD | Hermes 版本漂移／Host pending、R4 lineage、34／35、80／83、FiveClocks alias、AES loop fail-closed、fsdt gap 均保留 | 通過；部分實證列 P1 |
| AES receipt 存在性 | Main `control/receipts` 僅見 4 檔，無 `aes-loop-audit.json` 等多個被引用收據 | 不通過，列 P1 |
| replacement 檔 | 僅 20 行 addendum，無逐項替換矩陣列 | 不通過，列 P1 |
| fsdt skeleton gap | worktree `src/kernel/fsdt/__init__.py` 自標 PRE-SEEDED skeleton，且 price／quantity／contract_multiplier 使用 float | 報告已誠實保留，通過 |

### 3.1 母數對帳的實質判讀

本輪最重要的正面結果是：63 與 61 沒有被偷加，也沒有被當成安裝數。l1 的 63 列是 survey 觀測清單，包含內部 SWNDF 概念、合併或重複觀測；Main 的 61 列是 adoption decision 清單，對 AES／CKRS 拆分、對同邊界工具合併、把 SWNDF 留在 MUST_SELF_KEEP／domain 邊界，再吸收 Phase2／3 registry 的 MCP、Ruff、Superpowers／gstack／GSD、Prometheus／Grafana 等。兩者分析單位不同，因此不能直接相減後宣稱漏列，也不能相加成 124。`adoption_summary.json`、master JSON 與 master Markdown 都保留這項說明；這是本輪母數可信的主要依據。

### 3.2 宣稱上限與 installed／qualified 風險

所有 61 列的決策文字雖有 `DIRECT_ADOPT_NATIVE`、`REUSE_EXISTING_NATIVE` 等看似積極的模式名，但全文脈絡是「外部能力最大化的導入建議」，不是「已安裝」。master Markdown 開頭即明示所有方案是研究候選／導入裁決，不是已安裝、已 license-cleared、已 Windows/probe 合格、已 production/live 或 Owner 核准；每一列要求的共同前置均為 Need → FitGap → pin/version → license → Windows/probe → consumer → ProviderOFF → rollback/exit。因此未見把 `DIRECT_ADOPT_NATIVE` 偷換成 installed／qualified 的肯定句。唯一可改善處是 61 列機器可讀資料沒有逐列 `installation_status` 欄位，屬追蹤性建議而非目前誇大。

## 4. Locator 抽查表（27 條）

下表 27 條包含 report §14 的 19 條代表 locator，以及 l2／l3 lane `claims.json` 的 8 條代表 locator。查核方式為直接回到 `source/歷史資料庫` 開啟原檔：`檔案存在=是` 表示可解析且為檔案；`行界=是` 表示所有指定行均在 1..實際行數內；短引以空白正規化後比對指定行／區間，全部命中，無需更正。另本輪程式曾對三條 lane 中全部 146 條 R1–R5 來源 locator 作自動化檔案、行界與短引比對，146／146 全部通過；`evidence/locator-validation.json` 另記錄 49／49 occurrence 與 0 invalid。以下仍以 27 條明細表作為可讀抽查證據。

| # | Locator（相對 `source/歷史資料庫` 之 root 映射） | 檔案存在 | 行界 | 短引核對／更正 |
|---:|---|---|---|---|
| 1 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70` | 是 | 是 | 命中：`TW-ICT FSDT Financial Contract Kernel` |
| 2 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L75-L81` | 是 | 是 | 命中：`operating_mode: RADAR_ONLY` |
| 3 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140` | 是 | 是 | 命中：`非目標包括：建立第二個 Financial Kernel` |
| 4 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L166` | 是 | 是 | 命中：`重造資料庫、Git、CI、RAG、agent framework、paper engine 增加維護` |
| 5 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L75` | 是 | 是 | 命中：`保留必要治理，刪除治理副本` |
| 6 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L335` | 是 | 是 | 命中：`Build only the authority boundary; reuse the commodity capability.` |
| 7 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1880` | 是 | 是 | 命中：`有許多功能、基礎設施、項目，並不需要我們自己` |
| 8 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L503` | 是 | 是 | 命中：`可大幅整合導入使用` |
| 9 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1107` | 是 | 是 | 命中：`HARD_SOURCE_FITGAP_HOLD` |
| 10 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1126-L1127` | 是 | 是 | 命中：`MLflow`、`HARD_SOURCE_OBLIGATION__FITGAP_OR_OWNER_CR` |
| 11 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L383` | 是 | 是 | 命中：`R00 真人金融交易授權不可委託` |
| 12 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1252` | 是 | 是 | 命中：`SQS Financial Writer、R09 Veto、R00 Human、Broker 事件、BookOfRecord` |
| 13 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31` | 是 | 是 | 命中：`host_target: Hermes v0.23.2`、`HOST_PENDING` |
| 14 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68` | 是 | 是 | 命中：`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` |
| 15 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519` | 是 | 是 | 命中：`Hermes Agent`、`v0.23.2 TARGET` |
| 16 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L586` | 是 | 是 | 命中：`broker_live_submit`、`FIN_ORDER_DENY_ALWAYS` |
| 17 | `R4_PRO_TECH_DOC/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md:L53` | 是 | 是 | 命中：`生存優先的非對稱暴露工程` |
| 18 | `R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md:L38` | 是 | 是 | 命中：`若同一角色同時產生候選權重` |
| 19 | `R4_PRO_TECH_DOC/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md:L94` | 是 | 是 | 命中：`禁止轉換包括` |
| 20 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`（l2 U2-C01） | 是 | 是 | 命中：`非目標包括：建立第二個 Financial Kernel；把 Hermes memory 當 control truth` |
| 21 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70`（l2 U2-C02） | 是 | 是 | 命中：`TW-ICT FSDT Financial Contract Kernel` |
| 22 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L75-L81`（l2 U2-C03） | 是 | 是 | 命中：`operating_mode: RADAR_ONLY` |
| 23 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L185`（l2 U2-C04） | 是 | 是 | 命中：`FSDT 是唯一 Financial Contract Kernel` |
| 24 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1880`（l3 U3-C01） | 是 | 是 | 命中：`有許多功能、基礎設施、項目，並不需要我們自己「設計、製造、寫代碼、接線」` |
| 25 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1882`（l3 U3-C02） | 是 | 是 | 命中：`不過度治理、不過度工程化` |
| 26 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L489`（l3 U3-C03） | 是 | 是 | 命中：`不自己重複造外部現有可用輪子、整合導入近3個月討論熱度高的開源工具/方法` |
| 27 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L503`（l3 U3-C04） | 是 | 是 | 命中：`可大幅整合導入使用「HERMES / CODEX 、外部開源/插件/工具/套件、外部實際整合方案應用」的原生能力，避免自造輪子和重工?` |

另核對 report 全 680 檔附錄索引、三條 lane claims 的 187 筆欄位完整性：l1 72 筆（71 FACT、1 GAP）、l2 50 筆（38 FACT、10 GAP、2 INFERENCE）、l3 65 筆（64 FACT、1 GAP），合計 173 FACT、12 GAP、2 INFERENCE，與 report §2.2 所稱 187 claims 的 kind 聚合相符。三條 lane 的 146 條來源 archive locator 全數通過存在、界線與短引比對；其餘 41 條為 Phase2／3 baseline 或 repo locator，另作檔案級抽核亦未見失敗。

## 5. Findings

### P0（重大不實／紅線／母數錯）

`P0_COUNT=0`。未發現母數相加錯誤、61／63 混淆、把外部工具寫成已安裝／已合格、把 SWOF／FHS 寫成可用、把 R3／R5 說成有 AES／CKRS literal、把 `src/kernel/fsdt` 外包、或把研究裁決升格為 Owner／Host／R16／R18 的紅線級虛假陳述。13 dimensions 與 report hash 亦通過重算。

### P1-01：報告宣稱保留的 AES／GitHub 控制 receipts 在 Main 目前不存在

- **Locator／證據**：`MAIN:ckrs/research-report.md:L38`、`L357-L358`、`L382`；`MAIN:analysis/acceptance-cases.tsv:L12-L13`；`MAIN:control/receipts` 目錄。
- **觀察**：report 的多處文字稱 AES plan binding／activation／grant／verify、`aes-loop-audit.json`、GitHub push readback、acceptance summary、AES delivery manifest 均保留 receipt，並明列 `control/receipts/aes-loop-audit.json`、`control/receipts/github-readback.json`、`control/activation.json`、`control/acceptance-summary.json`、`AES-DELIVERY-MANIFEST.json`、`FINAL_REMOTE_READBACK_PHASE4.json` 等路徑。然而 Main `control/receipts` 實際只有 `aes-doctor.json`、`aes-version.json`、`ckrs-version.json`、`plan-import.json` 四檔；上述其他檔案與多個 plan／grant／verify 收據在 Main 子樹不存在。`analysis/acceptance-cases.tsv` 的 AC-11、AC-12 仍為 `PLANNED`。
- **影響**：無法以本輪 Main 的實際 receipt 獨立核對 `aes loop audit` 是否確由 packaged runtime 以 `FAIL_CLOSED` 狀態保留，也無法核對 GitHub readback SHA。報告文字與 lane claims 確實保留「FAIL_CLOSED、不造假補件、TEST_ENV_ONLY」的宣稱與警示，故不構成把失敗改寫成 PASS 的 P0；但目前屬證據鏈未落地／文件早於最終 receipt 的 P1 不一致。
- **修正建議**：在 finalization 前補齊並保留對應 receipts、activation、acceptance summary、delivery manifest 與 readback；若本輪尚未執行到該階段，應把 report §1／§11 的「均保留 receipt」改為「待執行／見 acceptance 狀態」，並在 `control/receipts` 缺件時保持 HOLD，不得以文字代替 receipt。

### P1-02：replacement 檔僅含 Phase 4 addendum，沒有實質逐項替代矩陣

- **Locator／證據**：`MAIN:replacement/sw-of-fhs-to-aes-phase4-matrix.md:L6-L19`（全檔共 20 行）；`MAIN:ckrs/research-report.md:L404`。
- **觀察**：report §13 將 `replacement/sw-of-fhs-to-aes-phase4-matrix.md` 描述為「SWOF/FHS 未證需求→AES 全棧／外部工具取代矩陣」，report §4.4 亦稱以該檔逐項承接。實際檔案標題為 `Phase 4 Addendum — 外部導入裁決串接`，內容只有 4 條 addendum bullets；第 8 行雖稱「本矩陣的 FHS 五 Seam、七根、SWOF 八 Ports 與 PH/WnM/B/Baseline 需求」，但檔內沒有列、欄、需求 ID、AES 取代對象、外部工具承接對象或逐項證據對照。
- **影響**：SWOF／FHS 未證與三 OFF baseline 的警示本身有保留，故不是紅線失守；但被指名的 deliverable 與 report 所稱的逐項矩陣不一致，屬可交付物完整性與導覽標題誇大的 P1。讀者若依 report §13 尋找逐項替代對照，會找不到實質矩陣。
- **修正建議**：要么補入真正的逐項矩陣（至少需求 ID／FHS 或 SWOF 來源概念／AES 全棧或外部工具承接／boundary／state／證據 locator），要么把檔名與 report 文字改標為「Phase 4 addendum」並把逐項細節链接到 master table／minimal build 的具體列與 domain rows。

### P2-01：61 列外部候選缺少逐列 `HOLD_NOT_INSTALLED`／installation status 欄位

- **Locator／證據**：`MAIN:deliverables/external_candidates.tsv` 表頭；`MAIN:deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json` 的 61 個 candidate keys；`MAIN:deliverables/adoption_summary.json` 的 `important`；`MAIN:deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md:L163`。
- **觀察**：61 列欄位有 decision、evidence_kind、protected boundary 等，但沒有 `status`、`installation_status` 或 `qualification_status`。全體 `HOLD_NOT_INSTALLED` 目前只由 summary／report／table 註腳的整體敘述承擔。所有可見 installed／qualified 均屬否定語境，未見肯定式誇大；此項是機器可讀性與防誤讀缺口。
- **建議**：在 master JSON 與 external candidate TSV 每列加入 `status: HOLD_NOT_INSTALLED` 或等價 qualified=false 欄位，並在 schema／build script 固定輸出；下游客戶端可見欄位更加清楚，不必依賴長篇前言。

### P2-02：fresh web 證據只留摘要，無原始查核回執可重放

- **Locator／證據**：`MAIN:tools/web-evidence-phase4.json`；`MAIN:tools/external-tool-evidence-phase4.md:L8-L36`；`MAIN:lanes/l1-external-adoption/lane-report.md:L48-L54`。
- **觀察**：Main 的文字與 JSON 一致地只稱 3 組回傳、MLflow／Hermes 未回傳且非 fresh；但未保存每次 `web_search` 的原始查詢回執、回應摘要、時間戳與來源對應。l1 lane report 另明記自己的平台重呼無可讀摘要，僅封存 Phase3 的 3 組結果。現有檔可支持「沒有超額宣稱」的文字審查，但無法重放平台層回傳。
- **建議**：將每次查詢的 raw receipt（查詢字串、回傳狀態、摘要或無回傳原因、執行時間、工具版本）落為附件，並在 `web-evidence-phase4.json` 逐 query 標明 `RETURNED／NOT_RETURNED／NO_READABLE_SUMMARY`。本輪此項不否定 fresh 3 組的邊界，但保留為 P2 追蹤性改善。

## 6. 限制與不升格聲明

1. 本報告僅是 fresh verifier 的 read-only 內容審查，不是外部 R16／R18、不是人類獨立審查、不是 Host attestation；本 lane 與研究 lane 同屬本次研究控制環境。
2. Locator 抽查只證檔案存在、行號界線與短引命中，不證整段語義必然支持每個研究推論；report-audit 的 680 檔覆蓋亦只是檔名字串 heuristic。
3. 本輪未安裝任何外部工具，未做 license 原文、CVE／SBOM、Windows binary、Host probe、consumer ACK、ProviderOFF 或真 broker 測試；任何 `DIRECT_ADOPT_NATIVE` 或 `REUSE_EXISTING_NATIVE` 都仍只是研究建議。
4. 本輪未把 CKRS overall `research_status=BLOCKED` 改寫為 PASS；只確認兩個 material claims 為 claim-level VERIFIED，其餘 claims 仍是文件、GAP、推論或未獨立驗證。
5. 本輪對 Main 的缺件判定以檢查時 Main 目錄為準。若後續 finalization 補齊 files／receipts，P1-01 與 P1-02 應重新驗證後再關閉；不得只以 commit message 或報告文字代替實際檔案。
6. 本輪沒有修改 Main，也沒有把建議內容回寫 Main；只在本 lane 目錄新增 `verifier-report.md` 與 `claims.json` 兩檔並單獨提交。

## 7. 最終裁決

**Verdict：`PASS_WITH_FINDINGS`。**  
**P0_COUNT=0；P1_COUNT=2；P2_COUNT=2。**

核心 adoption 決策、母數、13 維度 audit、locator 結構、fresh web 的 3 組邊界、all-HOLD_NOT_INSTALLED 的否定式陳述，以及 SWOF／FHS／FSDT／MLflow-Qlib／AES fail-closed／日期校正等 redline 與 HOLD 均未見 P0 級不實。兩項 P1（Main 缺少被宣稱保留的 AES／GitHub 收據與 delivery／readback；replacement 僅 addendum 而非實質矩陣）和一項以上列出的 P2 追蹤性缺口，應在正式交付或後續合併前修正或明確保留為未完成狀態；在那之前，本裁決為有條件通過而非無保留通過。

## 8. 逐項一致性與證據邊界補充

### 8.1 裁決表的內部一致性

本輪逐欄比較 master JSON 與五個 TSV，確認不是只有列數相同，而是每個資料列的鍵值與文字完全相同。這代表若下游工程團隊從 `EXTERNAL_ADOPTION_MASTER_TABLE.json` 讀取裁決，再從個別 TSV 讀取同一候選，不會得到互相衝突的 adoption mode、native capability、integration pattern、thin self-build 或 protected boundary。對 61 個候選而言，決策名稱、候選名稱、域對映、證據種類、整合方式與不可外包的負例都屬於同一來源；這是本輪能夠判定母數與總表沒有分裂的重要依據。

在 14 個 domain 裁決中，各 domain 可同時包含 `MUST_SELF_KEEP` 與外部 adoption mode，這種多重標籤並不是矛盾。例如 FSDT domain 一方面必須自守金融 Writer、單位、時鐘與風險語義，另一方面可以外部採用 schema validation、測試工具與資料分析工具；兩種角色分屬 authority boundary 與 commodity capability。報告與 taxonomy 均已說明一域可有多個模式子元件，因此不能把 `MUST_SELF_KEEP + ADOPT_THIN_ADAPTER` 誤讀為對外部工具讓渡金融主權。此種正交寫法與 master table 的 `native_capability_evidence_architecture`、`protected_boundary_negatives` 兩欄一致。

決策分布中最容易被誤讀的是 14 個 `DIRECT_ADOPT_NATIVE` 與 2 個 `REUSE_EXISTING_NATIVE`。前者的意思是：在通用工程能力上，若 pin、license、Windows probe、consumer ACK、ProviderOFF 與退出條件完成，可直接採用成熟外部實作，以避免重造輪子；後者則是優先沿用既有 SQS／Fabric／SBL／HGK 或原 Writer，而不是另建第二控制面。這兩個名稱都沒有聲稱現在已經安裝或已經合格；報告在前言、圖例、各 domain 註解與必須保留的硬邊界中反覆否定這種升格，故目前不構成 installed／qualified 誇大。

### 8.2 TSV／JSON 與 Markdown 導覽的一致性

Master Markdown 中各段的實體列數，與 JSON／TSV 的 14 / 17 / 61 / 10 / 8 完全相符；ID 也從 D-01..D-14、Z-01..Z-17、A-01..A-61、BP-01..BP-10、M-01..M-08 連續且不重複。Report §6 的 domain 與 zone 摘要、§7 的決策分布、§8 的八個 minimal invariant、§11 的陳述與 §13 的交付物導覽，均可回到對應表列；報告本身另附 680 檔來源索引，其來源命名與 SHA 前綴屬導覽用途，不被當作逐行語義審查證明。

母數對帳的文字在三個地方重複保留：報告 §1 第 7 點、master JSON 的 `candidate_count_reconciliation` 與 master Markdown 的前言。三處說法互相一致，皆指出 63 是 l1 的 survey 觀測列，61 是 Main 的 adoption 裁決列；AES／CKRS 拆分、同邊界合併、SWNDF 留在內部概念與 MUST_SELF_KEEP、再納入 Phase2／3 registry 的部分新增工具，都是差異來源。這種說明沒有把 63 與 61 當成同一個母數，也沒有把兩者加總，故在本輪重點檢查中屬通過。

### 8.3 外部證據與 installed 宣稱的界線

本輪搜尋所有 installed、qualified、已安裝、已合格字樣，出現在報告、master Markdown、TSV、JSON、tools、replacement、taxonomy 與 lane reports 的情況，幾乎全部屬於下列幾種：否定句、禁止升格、待證清單、工具不支持的範圍、必須先完成的前置步驟、或要求下游重新查核。沒有任何一列把外部套件寫成已完成 license 原文審查、Windows 實機 probe、consumer ACK、ProviderOFF 演練或 production 核准。

`evidence_kind` 欄位亦維持分層：fresh web 只用於公開文件或版本存在性；source_doc 是來源文件提及；phase_baseline 是前階段研究或 registry 封存；local receipts 是本機控制與結構 receipt。這三類與真實安裝、資格認證或 runtime 證據不是同一層。報告將 web hit 與文件列名明確區分於「能證明公開存在」與「不能證明 installed／合格／Host 實測」的表達，故不應解讀為工具已落地。

### 8.4 來源 locator 與肉眼可讀性

本輪抽查的 27 條 locator 分佈於 R1、R2、R3、R4、R5：R1 覆蓋產品公式、安全起點、非目標、重造第二真相與 FSDT 定義；R2 覆蓋輕治理、刪治理副本與權威邊界；R3 覆蓋用戶要求不重造輪子、Native E2E、外部能力導入與 MLflow／Qlib HARD 衝突；R4 覆蓋 Taleb 生存優先、AQT 風險分權與 TW-ICT 禁止轉換；R5 覆蓋 Hermes v0.23.2 target、HOST_PENDING、三 OFF、7 slots 與 broker_live_submit 永久 DENY。這些抽查覆蓋了報告最重要的設計意圖、邊界、衝突與 rejected equivalence。

所有抽樣 locator 均找到原檔，且指定行或行區間均在檔案行數內；以空白正規化後比對短引，27／27 命中，無任何需更正的短引。另對三條 lane 的 archive locator 做自動核對，146／146 均存在、界線正確、短引命中。這不代表全文每個論證均被逐一重讀，但至少代表本輪可讀出的關鍵引文不是空造、錯檔或越界。

## 9. 主要 HOLD／衝突逐項覆核

### 9.1 SWOF／FHS 未證與三 OFF

報告與 lane 均保留 SWOF／FHS 尚未實作、缺乏 SWOF ABI binding、FHS 五 Seam 與七根不能互相映射、Reader／Repo 未綁、Host 未驗的邊界；三 OFF baseline 被明示為設計命題，不能當成已存在可用基座。此一結論同時得到 R5 SST 原文的 `HOST_PENDING`、`REPO_UNBOUND`、`AUTHOR_DESIGN_ONLY` 等欄位支持；報告沒有把 SWOF／FHS 的假設能力偷渡成 adoption 依據。Replacement 檔雖有 P1 的實質矩陣缺漏，但其 addendum 已經保留上述否定式警示與不可外包紅線，兩者不是同一嚴重度。

### 9.2 R3／R5 literal 與 R4 lineage

本輪直接遍歷 R3 的 65 個來源檔與 R5 的 82 個來源檔，搜尋 `AES`、`CKRS`、`PA-ASES`，各字面計數均為 0；這支持報告把 AES／CKRS 說成 Phase1–4 的研究推論與本地控制面，而不是來源歷史決議。對 R4 的 117 個專業文獻檔掃描 `SWOF`、`FHS`、`SQS-THC`、`GENIE`、`OpenSpec`、`AQTDT`，皆為 0，亦支持報告不把專業文獻捏造成 SQS 系譜。這些精確字面掃描只是一種否定性證據，不能單獨證明語義關聯不存在，但足以核對報告所稱的 literal 0 與 no lineage 宣稱。

### 9.3 MLflow／Qlib requiredness 衝突

R3 技術選型藍圖中，ECP 的 TECH-14 MLflow 與 TECH-15 Qlib 被列為 HARD，而同一來源其他位置又以 RESEARCH_ONLY／EVAL_ONLY 描述；報告沒有站在任何一邊私自宣稱 OPTIONAL 或預裝，而是保留 `HARD_SOURCE_FITGAP_HOLD` 交原 ECP／Owner 流程裁決。Report、master table、tools evidence 與三條 lane 均維持同樣處理方式；本輪未見把 MLflow／Qlib 寫成可直接取代 TrialRegistry、FAR 或 validation truth，也未見把它們寫成新安裝的 service。

### 9.4 Hermes、OpenSpec、Spec Kit 與 XQ／FDA

Hermes 在來源中由 v0.22.5、v0.23.1 到 v0.23.2 的版本漂移被保留下來；最新 v0.23.2 只是設計目標與文件 pin，狀態是 `HOST_PENDING`，不是實機已安裝。OpenSpec 的 fresh web 觀測僅證明公開 release／changelog 存在，不能證明已安裝、license-cleared 或 PIPD canonical；Spec Kit 被列為條件候選；XQ／XS 與 Fabric FDA 的七個 slots 被列為需 exact build／SKU／lease 的觀察與條件介面，GUI ACK 不等於 Broker Fill，`broker_live_submit` 永久 DENY。本輪檢視均未見這些邊界被反轉。

### 9.5 14 檔世代校正與 fsdt 實作缺口

原始 inventory heuristic 將 14 個 R3／R5 檔的內文日期誤認為文件日期，校正後把 R3 6 檔與 R5 8 檔移入 G1／G2，使 corrected bucket 成為 G0 533、G1 124、G2 23，合計仍 680。報告 §2.1 與 `generation-corrections.md` 一致，並明示校正不提高任何 claim ceiling。另 worktree 的 `src/kernel/fsdt/__init__.py` 自標 PRE-SEEDED skeleton，且 price、quantity、contract_multiplier 以 Python float 表示；報告 §12 第 7 點據此保留 implementation gap，沒有把原型骨架偽裝為金融核心完成。

### 9.6 AES／CKRS 控制面與驗證狀態

報告承認 CKRS overall `research_status=BLOCKED`，只將 2 個 material claims 標為 claim-level VERIFIED，未把全部 187 claims 或整份研究宣稱為已獨立驗證。AES 的 `aes-doctor` 與版本收據存在，且 local receipts 明示 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。但如 P1-01 所述，Main 目前缺少 report 所引用的多個 Phase 4 最終控制收據與 GitHub readback，導致只能確認「報告文字保留 FAIL_CLOSED 與不造假補件」，不能以 current receipt 重新驗證 packaged runtime 的實際輸出。這個區別是本輪 verdict 維持 `PASS_WITH_FINDINGS` 而非無保留通過的核心原因。

## 10. 交付前檢核與後續建議

1. **先關閉 P1-01**：在 Main 真正完成 AES plan binding、activation、grant、verify、loop audit、acceptance summary、delivery manifest、GitHub readback 之後，保留完整 receipts；如果本輪因權限或執行階段尚未到而無法完成，應將 acceptance cases 狀態與報告 §1／§11 的完成式文字改為 `PLANNED／HOLD`，不可只留敘述。
2. **再關閉 P1-02**：補足 SWOF／FHS 需求逐項到 AES 全棧或外部工具的替代矩陣，至少含需求 ID、來源概念／Seam／Port、承接對象、保留 boundary、狀態與 locator；若不補，應移除「矩陣」稱謂或在報告 §13 明示僅為 addendum。
3. **P2-01 建議**：在 master JSON 與 `external_candidates.tsv` 每列加入明確的 `installation_status=HOLD_NOT_INSTALLED`、`qualified=false` 或 similar 欄位，並由建表腳本固定，不要在文字註腳才說明。
4. **P2-02 建議**：為 fresh web 每次查詢保存原始回執與工具回應；若平台無摘要，也應記 `NO_READABLE_SUMMARY`，避免後續審查只看到二階摘要而無法確認「3 組回傳、2 組未回傳」。
5. **交付前重跑**：修改上述任一項後，應重建 tables、重新產生 report-audit 與 locator-validation、重驗 manifest／readback 的 SHA，確認 final 檔案的 hash 無 stale。若改變任何 candidate 列數或 decision mode，必須重新檢查 63 vs 61 對帳與所有 14／17／10／8 表數，避免二次漂移。

以上建議不改變本輪核心結論：61 列決策與 13 維度報告在檔案與結構層面成立，未見 P0 重大不實或 redline 違反；但有兩項證據／交付物完整性 P1 與兩項追蹤性 P2 應保留在交付記錄與後續修正清單中。

## 11. 綜合風險判斷

本輪雖有 P1 與 P2，仍不將整體判為 FAIL，理由是這些缺口沒有改變外部裁決的核心語義：61 列仍是研究候選，沒有任何列被升格成已安裝或已合格；14 個 domain、17 個技術區、10 個藍圖與 8 個最薄自建面均能由同源 TSV／JSON 對回；protected core、SWOF／FHS 未證、R3／R5 literal 0、MLflow／Qlib HARD 衝突、Hermes Host 未驗、14 檔日期校正與 fsdt float gap 也都保有清楚警示。另一方面，也不能判為完全通過，因為報告在控制收據與 replacement 矩陣方面的完成式文字超過目前 Main 的實際檔案狀態。正確的交付方式是保留本裁決與全部 findings，要求 Main 在 finalization 時補齊證據或改為待辦文字，而不是刪除告警或把未完成項目包裝成已完成。對下游工程團隊而言，現有總表足以作研究方向與決策分類的輸入，但不足以作為安裝清單、license clearance、Host 認證、production 或 live 授權。

最後，本報告與 `claims.json` 只新增於 l4-verifier lane，未更動任何受審 Main 檔、來源檔、其他 lane 或舊有 `_work` 內容。所有 findings 均保留可重查定位與修正方向，供 Main 在後續收斂時逐項關閉；若 Main 未補件，則 P1 應持續維持開啟，不得以此 verifier 報告視為完成驗收或外部認證。

本報告之判定以本次可讀檔案與當前工作樹狀態為限；任何後續修改均應重新產生證據並重新審查，不得直接沿用本結論作為永久有效的合格證明。

審查者已保留全部已知缺口與限制，並建議以最新收據與檔案狀態重新核對後再行最終交付。
