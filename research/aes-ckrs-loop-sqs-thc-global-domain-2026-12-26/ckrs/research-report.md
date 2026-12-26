# SQS-THC 全域產品、技術、功能、能力域及外部技術整合_研究報告

> **研究日期**：2026-12-26（Asia/Taipei）
> **任務**：`SQS-THC-AES-GLOBALDOMAIN-20261226`
> **主角度**：本 session Phase 1／Phase 2 的 SQS-THC AES/CKRS 研究結果
> **主 corpus**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫`【1】～【5】全 680 檔
> **控制棧**：AES `1.0.0`（AMBP `2026.12.23-r14`）＋CKRS `0.7.0`（live binding `VERIFIED_READBACK`）
> **Claim ceiling**：`SOURCE_BASED_DESIGN_ANALYSIS_ONLY_AND_LOCAL_STRUCTURAL_RECEIPTS`；
> 所有來源均為作者端設計／研究文件；AES/CKRS local receipts 為 `TEST_ENV_ONLY`、
> `host_authenticity_verified=false`。**不是** Owner 核准、Host 已實測、runtime、R16/R18、
> production、live trading 或券商寫入。
> **核心前提**：`SWOF`、`FHS` 為尚未實作、無證可行的基座／技術；其需求以 AES 全棧／全內鏈
> 或已查核外部工具取代。R3/R5 對 `AES`、`CKRS`、`PA-ASES` 的字面命中皆 **0**，取代映射是
> Phase 2/3 研究推論，不是來源歷史決議。

---

## 1. 執行摘要

1. **本次 corpus 為 680 檔／381,159,982 bytes／2,476,689 lines／24,174,972 CJK chars；**
   unique SHA-256 635、重複 SHA 群 41。以 frontmatter／封面日期人工校正後，三世代為
   **G0 最初原始 533 檔**（R4 117＋R1 102＋R2 314）、**G1 中期升級 124 檔**
   （R3 55＋R5 69）、**G2 目前最新 23 檔**（R3 10＋R5 13）。R3/R5 沒有第一手 G0 設計正文；
   inventory 自動日期有 14 檔被內文引用日污染，已保留修正記錄
   （`evidence/generation-corrections.md`；`lanes/l3-upgrade-evolution/lane-report.md` §2）。

2. **產品核心永遠是 SQS-THC 單一金融產品，不是 AI 作業系統或自動交易機。**
   原始產品公式把 `SQS Conformance Envelope + FSDT Kernel + RBWI + Spartoi AgentOS +
   Hermes Manager + Codex bounded Worker + AQT + XQ/XS read-watch + Talebian guards`
   分列；首發為 `RADAR_ONLY`、broker write 關閉、外部動作關閉、HITL 強制、live BLOCKED
   （`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70,L75-L81`）。

3. **不可取代的結構是五 Kernel、五語義窄腰、四 Truth/Evidence Plane 與 R00–R19 分權。**
   `fsdt`、`temporal`、`knowledge`、`harness`、`capability` 是邏輯責任而非五個微服務；
   `Intent`、`Method/Analysis`、`Risk/NoTrade`、`External Execution Facts`、`Evidence/Reconciliation`
   是五組契約責任，與五 Kernel 不是 1:1 映射；Maker≠Checker≠Veto≠Approver≠Publisher，
   `NoTrade` 是合法成功（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L436-L442`；
   `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126`）。

4. **G0→G1→G2 的主演進是「從文件原則到可追蹤契約」，不是「由設計升格為已實作」。**
   G0：R4 專業技術文獻（Taleb、AQT v3.0、TW-ICT／ICT&SMC／台股當沖／市場資訊、XQ/XS）＋
   R1/R2 原工程/設計意圖/SSOT/RBWI/legacy；G1：SWOF-F／7K 199／AQT-Taleb donor／
   MS-CEP 42／PIPD-LS 30 DOC 71 檔；G2：4stage、能力鑑定、技術選型 440/513/54/378、
   PLP r4／方案、R5 L0/L1/L2（11-17）、R5 SST_PLP r2（11-21，Hermes v0.23.2）。

5. **目前最新（日期）文件是 R5 `SST_PLP` 11-21 r2，不是 R3 r4。**
   R5 SST 11-21 把 Hermes 目標推到 **v0.23.2**，保留 92 DOC/81 H1/24 Wave、Q01–Q03 pending、
   H01–H12 hold、`SUPERSESSION_PENDING`、`FIN_ORDER=DENY`，並把「FHS 七根退出、
   `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」寫成設計命題；全部仍 `AUTHOR_DESIGN_ONLY`、
   `HOST_PENDING`、`REPO_UNBOUND`。它未取得跨 corpus 正式取代權，R3 r4（11-15/v0.23.1）
   與 R5 L0/L1/L2（11-17/v0.23.1）並列保留，不以任一方覆寫另一方
   （`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31,L68`）。

6. **全域域的正規化結果：14 個 core domain（D-01..D-14）＋8 個產品域（P-01..P-08）＋**
   **17 技術域（T-01..T-17）＋22 外部整合類（X-01..X-22）＋12 世代軸（E-01..E-12）＋**
   **17 組正交分母（N-01..N-17）。** 完整內容見 `deliverables/GLOBAL_MASTER_TABLE.md`
   與同源 TSV/JSON；本報告 §6–§9 導讀。

7. **199 / 231 / 101 / 42 / 440 / 513 / 54 / 378 / 18 / 34 / 20 / 21 / 12 / 24 全部是**
   **不同 namespace 的登錄分母，禁止相加、禁止當安裝數。**
   例：440＝ECP43+NOBJ24+DCCF62+GLOBAL257+TOOL54；513＝440+73 SWOF routes；
   378＝54×7 Tools×Kinds；54 Golden 全部 `EXPECTED_NOT_OBSERVED`；24 WnM＋可變 B 不是
   金融週期 W0–W8/D0–D8。

8. **440 具名技術已由 R3 技術選型藍圖逐列抽出**（`deliverables/external_technology_registry_440.tsv`）：
   Requiredness 含 18 HARD、OPTIONAL 209、CONDITIONAL 109、其他 EVAL/SOFT/REFERENCE 等；
   DOC17 初選為 REUSE_SELECTED 209、DEFER_WITH_TRIGGER 126、RESEARCH_ONLY 62、
   ADAPT_WHEEL 43；action 為 NO_INSTALL_UNTIL_NAMED_NEED 237、EVAL_ONLY 142、
   REUSE_EXISTING_FIRST__PROBE 40、HARD_SOURCE_OBLIGATION 18、BASE_REQUIRED 3。
   這些是來源登錄與作者初選，**不是**今日安裝/qualified 狀態。

9. **最新外部技術觀測與限制**：R5 SST 11-21 列 OpenSpec v2.1.1、Spec Kit v1.4.3、
   Superpowers v7.0.2、gstack v1.102.1.0、GSD v1.22.0（全為 `AUTHOR_CANDIDATE`，
   NOT_INSTALLED/UNVERIFIED）；Phase 3 fresh web search 只看見 OpenSpec **v2.4.2
   （2026-12-21）** 公開 release、DuckDB Parquet／SQLite WAL/FTS5／pytest／Hypothesis
   官方文件存在（`tools/external-tool-evidence-phase3.md`）。Temporal/Restate/Kafka/Redis/
   K8s/Neo4j/CrewAI/LangGraph/AutoGen 等不預設；MLflow/Qlib 的 ECP HARD 與 DOC17
   RESEARCH_ONLY 衝突保留 `HARD_SOURCE_FITGAP_HOLD`。

10. **AES 1.0.0／CKRS 0.7.0 的角色是研究與工程控制/證據平面，不是金融真相或治理權威。**
    AES GoalCard／PlanRevision／LaneMatrix／HostReceipt／ExecutionGrant／LaneLease／
    EffectAttempt／TRC／acceptance；CKRS brief／O0–O8 JIT／exact-lexical search／
    evidence-verify/challenge／report-audit／delivery manifest；本地 receipts 全為
    `TEST_ENV_ONLY`、`host_authenticity_verified=false`，`aes loop audit` packaged runtime
    仍 `FAIL_CLOSED`，保留不造假。AES 不取代 `src/kernel/fsdt`、R09/R00/R13/R16/R18、HGK
    或 SBL/PIPD Writer。

11. **SWOF/FHS 是全套 corpus 的未證基座，不是已實作前置。**
    R3/R5 保留其設計義務與負例，但 R5 L1 §11.1/SST §07 判 `SWOF_ABI_UNBOUND`，
    FHS 五 Seam 與七根正交，`SWOF_OFF/GENIE_OFF/FHS_GENERAL_OFF` 必須使 SQS 合法研究與
    Replay 仍可用；R3/R5 literal `AES/CKRS/PA-ASES=0`，Phase 2/3 以 AES 全棧/全內鏈
    或已查核外部工具取代其需求（`replacement/sw-of-fhs-to-aes-phase3-matrix.md`）。

12. **反證與 HOLD 仍多**：34/35 ICT Object、80/83 B、五 Seam vs 七根、兩套 SWOF Port
    命名、FiveClocks alias、MLflow/Qlib Requiredness、R3 r4 vs R5 L0/L1/L2 vs SST 11-21
    世代、R5 SST 自身 Q/H/SUPERSESSION PENDING、R4 與 SWOF/FHS 無歷史連結、日期污染、
    重複 SHA 群等，均保留於 §10 與 `lanes/*/claims.json`。

---

## 2. 研究範圍、方法與證據等級

### 2.1 實際 corpus 規模與世代校正

| Root ID | 檔案數 | Bytes | Lines | CJK chars | 角色 |
|---|---:|---:|---:|---:|---|
| `R4_PRO_TECH_DOC` | 117 | 100,406,615 | 570,959 | 8,806,132 | 2026-07 專業技術文獻：Taleb 13、AQT v3.0 22、TW-ICT 68、XQ&XS 14 |
| `R1_SQS_THC` | 102 | 127,592,641 | 845,324 | 8,161,442 | SQS 工程 DOC-00..12、TW-ICT FSDT、ECP、TW-ICT 專業技術包 |
| `R2_DESIGN_INTENT` | 314 | 55,830,316 | 445,018 | 2,253,114 | 意圖討論、SSOT/實作前、RBWI、Legacy Spartoi/TISAQ/SEM8 |
| `R3_UPGRADE_PLAN` | 65 | 23,260,953 | 212,468 | 1,514,240 | SWOF 升級整合、Taleb/AQT/MS-CEP、4stage、PLP 微重構 r4/方案 |
| `R5_LEGACY_ARCHIVE` | 82 | 74,069,457 | 402,920 | 3,440,044 | SWOF PIPD-LS 71 檔（10/15–10/21）＋SWOF_PLP 11 檔（11/13–11/21） |
| **合計** | **680** | **381,159,982** | **2,476,689** | **24,174,972** | unique SHA 635；duplicate SHA groups 41 |

（逐檔 lines/CJK 詳 `evidence/corpus-inventory.json`。**世代校正**：`effective_date` 是 heuristic；
14 檔 R3/R5 因內文引用日被誤列 G0；lane l3 依 frontmatter／封面／訊息時間校正為
G0=533（R4+R1+R2）、G1=124、G2=23，詳 `evidence/generation-corrections.md`、`U3-C40`。）

### 2.2 方法

1. **AES 1.0.0 + CKRS 0.7.0 live mount**：version／doctor 回 `VERIFIED_READBACK`；
   CKRS tree pin `25df2984125a6f44b1acd0c569fd29b9d84ce276bb901ff2dc119f47c79e8a7a`。
2. **Goal/Plan/TASKS + LaneMatrix**：Mission `SQS-THC-AES-GLOBALDOMAIN-20261226`；
   13 tasks T01–T13；4 read-only lanes（3 source lane + 1 verifier）；4 個真實 worktree
   位於 `research/_worktrees/wt-u1..u4`，base commit `82d610f`；`aes lanes validate --ckrs-full`
   回 `ok=true`，worktree_isolation_basis 為 `DECLARED_PLANNED_PATHS_ONLY_NOT_FILESYSTEM_ATTESTED`。
3. **三路並行深度閱讀**：
   - `l1-professional-domain`：開啟 R4 117/117、73 claims／17,701 CJK；
   - `l2-original-design`：R1 20＋R2 41＝61 檔直接實質閱讀、416 檔 metadata／heading 導覽、55 claims／14,424 CJK；
   - `l3-upgrade-evolution`：R3 65＋R5 82＝147 檔全量 metadata、42 檔原文抽讀、78 claims／15,482 CJK。
4. **CKRS scoped retrieval**：16 個 exact-lexical ledgers（`Taleb`、`AQT`、`ICT&SMC`、`XQ&XS`、
   `能力域`、`總表`、`原始意圖`、`痛點`、`微重構`、`PLP`、`外部輪子`、`OpenSpec`、`AES`、
   `SWOF`、`FHS`、`Hermes`），在 `ckrs/searches/`；命中數為字面檢索，不是語義判決。
5. **Main 合成**：14 core domains、產品域、技術域、外部整合、世代演進與分母表；
   `scripts/build_master_table.py` 產生 `deliverables/GLOBAL_MASTER_TABLE.*`；
   `scripts/extract_external_registry.py` 抽出 440 技術列；`scripts/extract_core_registers.py`
   抽出 39 Capability、16 Feature、20 Roles、18 BASE；`scripts/validate_locators.py` 驗 locator。
6. **Fresh web 查核（補充）**：2026-12-26 平台 `web_search` 5 個查詢主題，平台只回傳
   OpenSpec、DuckDB/SQLite、pytest/Hypothesis 3 組摘要；MLflow/Temporal 未回傳（沿用
   Phase 2 baseline），詳 `tools/external-tool-evidence-phase3.md`、`tools/web-evidence-phase3.json`。
7. **Fresh verifier**：`l4-verifier` 補審 master table／報告／locators／claim ceiling／母數／
   取代矩陣；其 findings 由 Main 處理後再重審（收於 `lanes/l4-verifier/`）。

> **機器可驗 explicit locator 示例（相對於 `source/歷史資料庫` source root）**：
> `file:【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md:53`；
> 本報告正文主要以 `R#_ROOT/<rel>:Lx-Ly` 表示；此例供 CKRS report-audit 的 explicit
> file-locator 軸實際回讀，不代表該行支持全部引用。

### 2.3 證據等級（本報告專用）

| 等級 | 定義 | 本輪例 |
|---|---|---|
| L0 | 檔案存在/SHA/lines/date/heading/metadata | 680 檔 inventory；635 unique SHA |
| L1 | 原文精確 locator＋短引，只代表文件主張 | R1–R5 原文引用（`locator-validation.json`） |
| L2 | 多文件相互支持／衝突／世代比較 | 五 Kernel/五窄腰、17 區/440、三代 crosswalk、衝突表 |
| L3 | 本次實際操作之 local structural receipts | CKRS brief/JIT/search/verify/challenge/audit/manifest；AES doctor/plan/lanes/activation/grant；GitHub readback |
| L4 | 真 runtime／真 host／獨立 checker | **未達**：`HOST_PENDING`、`NOT_PROBED`、`INDEPENDENT_CHECKER NOT_RUN` |
| L5 | production／外部簽章／release | **不宣稱**：`FIN_ORDER=DENY`、`release NOT_GRANTED` |

---

## 3. 用戶原始意圖（original_intent）

### 3.1 原始產品意圖與產品公式

原始 R1/R2 的產品不是單一策略、單一代理或自動交易；其正式公式把 **SQS conformance、
FSDT kernel、RBWI、Spartoi AgentOS、Hermes、Codex、AQT、XQ/XS 與 Talebian guards**
列為分層責任，首發安全起點是 `RADAR_ONLY`、broker write false、外部動作 false、
HITL 強制、live BLOCKED
（`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70,L75-L81`）。

### 3.2 P0-CIP 最高主軸與原始 Owner 金句

P0-CIP 最高產品主軸為 `SQS-THC-first / SQS-constrained` 下的 **權威守恆、typed
contract、受限智能體、獨立驗證、survival veto、執行對帳**；使用者明確確認
`Spartoi Quant Agent Engineering Stack (SQS)` 與首發 `TW-ICT-FSDT、Hermes-Centered、
Codex-Executed`
（`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md:L38-L46`；
`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L5-L8`）。

### 3.3 Persona / JTBD（三方 lane 交叉）

- **唯一主要 Persona**：Windows 單機單人 Human Owner；同一人可提出研究或工程任務，
  但不因此取得原系統全部技術 Principal 權力。`JTBD-F` 是合法資料／PIT／市場規則／
  ICT-SMC／Scenario／R09／NoTrade／Paper/Replay／可重開報告；`JTBD-E` 是真 Repo
  bounded patch/test/readback/undo；`JTBD-UX` 是 ColdStart→結果/錯誤→Stop/Resume
  （`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L141-L145`；
  `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L50-L65`）。
- **原始痛點 D-P01–D-P05**：多源時鐘破碎、ICT/SMC 變體主觀化、XQ/FDA GUI 與 world fill
  混同、研究缺硬風控、工作流/工具重工；對應可觀測改善與必拒反例
  （`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L71-L81`）。
- **原始非目標**：AI 自動實盤；不以 LLM/多數票取代 R09/R16/R18；不以 hash/CI/文件
  PASS 當 production；不重建第二金融 Kernel/Queue/AgentOS/package manager。

### 3.4 原始 Legacy 演進（G0 內部世代）

R2 保留的 legacy 不是同一版本：`HC-Spartoi AgentOS`（Hermes-Centered、permanent
alias HG-Spartoi）、`Spartoi-AgentOS`（SEM8-governed）、`TISAQ` 早期討論（XQ/Shioaji
候選、真單禁止）、`SEM8/SEM³`（audit shell/source fidelity，不作 alpha generator）、
`TW-ICT v3.0`、RBWI v3→ECP。l2 亦確認 `Single Financial Writer`／`PIPD` 在 R1/R2 無 literal，
`SBL` 在 R1 多數為台灣融資融券／借券語義，不可當工程基座名；R1 08-04 與 ECP 08-26
兩套 R09/R13/R16/R18 命名不可混讀（`lanes/l2-original-design/lane-report.md` §4.2,§5.2）。

---

## 4. 設計／升級原意（design_intent）

1. **FSDT-first 的 Brownfield 微重構**：R1/R2 原意不是新建平台，而是把既有 SQS 工程
   與 TW-ICT FSDT Stack 的五 Kernel／金融真相作核心，以 thin control plane 與
   typed adapters 重構 legacy。五 Base（HC-Spartoi、Spartoi-AgentOS、SDLC_PRW_P0-CIP、
   HG-KSEOS、SDLC_PRW_HLPE）以 read/translate/retain/cutover 處理，不得雙寫或第二
   control plane（`lanes/l2-original-design/lane-report.md` §5.2,§5.4）。
2. **由 FSDT-first 到 SWOF-F/GENIE/FHS 的階段性共享，再轉為退出**：
   G1（9–10月）把 SWOF-F、FAR/SWNDF、GENIE、Shared Fabric 視為共享能力抽取；
   G2（11月）改以 `PH00 Foundation Consumer` 與 `SWOF_OFF` 保留 SQS 核心；
   R5 SST 11-21 再把 FHS 通用工程硬依賴列為退出圖（`GENIE_OFF+FHS_GENERAL_OFF+SWOF_OFF`）
   （`lanes/l3-upgrade-evolution/lane-report.md` §2.2–2.4；`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`）。
3. **最小充分控制與 WnM/B**：G2 r4/方案將「整 W 太大、Token 膨脹、過度治理」轉為
   唯一 Wave Master（WnM）＋bounded B 批次；R5 L1/L2 以 24 Canonical WaveID、可變 B、
   Hard/Soft/Conditional DAG、Stop/Resume、Integration Oracle 承接；R5 保留 92 DOC/81 H1
   與原 30 DOC/19 ECP 鏈，但仍是作者端 PLP（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L1848-L1937`）。
4. **五 Kernel／五窄腰／五 Seam／七根的區分**：五 Kernel 是邏輯責任；五窄腰是語義契約；
   FHS 五 Typed Seam 是跨域介面流程；七根是影響域；同一 `S1`/`S2` 也不等於本地 `S1`/`S2`
   （`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L243-L253`；
   `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L334-L367`）。
5. **Owner/Reader/Claim ceiling 是設計的一部分**：R3/R5 自標 `AUTHOR_DESIGN_ONLY`，
   `original_reader_ack NOT_OBSERVED`、`native_host NOT_PROBED`、`independent_checker NOT_RUN`、
   `release NOT_GRANTED`、`FIN_ORDER=DENY`；R5 SST 另有 `Q01-Q03 PENDING`、`H01-H12`、
   `SUPERSESSION_PENDING`（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L11-L18`；
   `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31`）。

---

## 5. 需求、痛點、定位與目標（requirements / pain_points / positioning / goals）

### 5.1 需求族與需求原子

- **R5 L1 REQ-01..REQ-18**：需求原義、PIT/FiveClocks、R09 風控、工程真效果、Native
  Host、重用不建第二 Writer、FDA 七槽、SWOF Shared、101/42、交付 WnM/B、獨立性、
  按 Effect 裁剪、Legacy、版本 Parent+Delta、工具 Requiredness、來源變更、跨產品
  Seam、單人主體分權（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L206-L231`）。
- **R5 設計升級原意 I/P/G/F/A/Q**：I01–I08 原意、P01–P12 痛點、G01–G12 目標、
  F01–F16 功能、A01.. 架構、Q01.. 品質/要求（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L130-L177`）。
- **G0 原始要求**：HITL finite token、Owner Truth Matrix、四 Truth/Evidence Plane、
  不可外包的 FSDT/Risk/Survival/Validator/BoR/Release、AI-to-AI machine-native first；
  詳 `lanes/l2-original-design/lane-report.md` §4。
- **Phase 2 升級需求 REQ-U01..25**：作為 Phase 1→Phase 2 的補丁基線，包含 PH00、WnM/B、
  FHS 五 Seam 正交、AES 控制、TRC/FAIL_CLOSED 保留、不冒充 runtime（`R0_PHASE2_BASELINE/ckrs/research-report.md`）。

### 5.2 痛點全景

| 類別 | 代表痛點 | 根因 | 必要改善／負例 |
|---|---|---|---|
| 金融產品 D-P01..05 | 多源時鐘破碎、ICT/SMC 變體、GUI/Fill 混同、缺硬風控、重工 | 無統一 PIT/Rights/Owner/Evidence | 同 as-of 重播；無效/未閉棒→ABSTAIN；GUI/Paper 非 BrokerFill；AI 不得覆寫 veto |
| 文書/整合 P05..12 | 需求遺失壓平、過度自製、跨域斷口、過度驗收、UNKNOWN、命名碰撞、共享 Port 奪權、舊證據冒最新 | 多冊/多世代/同名 namespace | OriginalID/Child/NEG 保留；Need/Existing/NoFit；Host pending；`FIN_ORDER=DENY` |
| Phase2 升級 P2-01..10 | 巨型 W/Token 膨脹、W/PH/Stage 名稱碰撞、過度治理、工具清單膨脹、假 Native、FHS/SWOF 未做卻當基座、PIPD 競爭、34–35 缺口、證據偷升格、外部 Host 耦合 | W 級供給過大、缺少分型與 evidence ceiling | WnM/B 彈性；五 Seam 七根正交；440 不是 513 安裝；Host probe 六分；34+1 保留；AES/FitGap/TRC |

### 5.3 定位與目標

- **定位**：`SQS-THC` 是金融產品／領域棧與 TW-ICT FSDT-Stack 的單一產品主根；不是 AI
  OS、不是交易黑箱、不是第二 HGK/PIPD/Hermes/FDA 控制平面
  （`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L143-L145,L172-L174`）。
- **原始目標樹**：M0 單人可理解入口；O1 金融有效性（FUO-F）；O2 工程有效性（FUO-E）；
  O3 SWOF_OFF 下 Standalone 核心；O4 同樣本 ON/OFF 量測增益；O5 完整版受原
  R16/R18/Publisher；O6 文件/工程可持續性；五個獨立成功門
  `G-FIN-LEGAL`、`G-FIN-RISK`、`G-ENG-NATIVE`、`G-SHARED-PORT`、`G-ORIGINAL-CUTOVER`
  （`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L98-L123`）。
- **可量測綱**：NoTradeCompliance、PITLeakageCount、RightsViolationCount、
  SourceTraceCompleteness、FinancialReplayDeterminism、NativePatchReadback、
  SharedIncrementalValue、OverengineeringIndex、RecoveryCorrectness、UXFirstFUO；
  均為設計目標，**不是本輪實測 0/100%**
  （`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L382-L397`）。

---

## 6. 功能與能力域（functions / capability domains）

### 6.1 14 個 Core Domain 與母數對照

| Master 域 | 原名稱（R1/R2 12 域） | 核心功能／能力 | 主要來源數量／ID |
|---|---|---|---|
| D-01 Product/Identity/Authority/Control Plane | 域1 | 單一產品、OwnerMap、Gate、route-back、claim ceiling、NonGoal、active pointer | P-01..P-08；CAPA-001/002 |
| D-02 FSDT Financial Contract Kernel | 域2 | FinancialSpec/terms/units/clock/error/handoff；唯一金融 Writer | 五 Kernel；CAPA-003 |
| D-03 Time/PIT/FiveClocks/Market/Rights | 域3 | FiveClocks、RuleSnapshot/Calendar/RightsEpoch/Retention/Revision；look-ahead fail closed | F02–F04；CAPA-004/005 |
| D-04 Context/Evidence/Universe/Candidate/ICT-SMC/Scenario | 域4 | Context、EvidenceStack、Candidate/NoCandidate、ICT/SMC Structure/Setup/Scenario/Invalidation | F05–F07；CAPA-006..012；ICT 101；MS-CEP 42 |
| D-05 RBWI/Finance Workflow/HITL/PhaseGraph | 域5 | 6 WF/18 phases、T0/T1、JobCards、HITL、Stop/Recovery；RBWI→ECP | F08/F14；CAPA-014/019 |
| D-06 Independent Validation/Portfolio Risk/Survival | 域6 | 獨立驗證、R09 veto、survival/ruin hard gates、RiskBudget、Kill/Degrade | F08；CAPA-013；R09/R16；Taleb Hard Gates |
| D-07 Decision/Execution/BoR/Reconcile | 域7 | DecisionArtifact→Approval→OrderIntent→Attempt→BrokerACK/Fill→BoR→Reconcile | F09/F11/F15；CAPA-015..018/032/033 |
| D-08 Research/Backtest/Experiment/Validation/Paper-Shadow | 域8 | ResearchQuestion→frozen dataset→OOS/walk-forward→validation→Paper/Shadow→promotion/rollback | F13；CAPA-025/026/034..036；AQT |
| D-09 Knowledge/RAG/Memory/Replay/AIKD/NRTV | 域9 | SourceCapsule/approved prose/index/memory/Replay/AIKD/NRTV；RAG derived | F10；CAPA-023/024/030 |
| D-10 AgentOS/Harness/Roles/Skills/Prompts | 域10 | Hermes/Host/Profiles/Skills/RoleBinding、bounded workers、WorkOrder/EventJournal | CAPA-020；20 Roles/21 Skills |
| D-11 CFSES/Tools/Providers/Repo Delivery/Supply | 域11 | tool admission、RepoContext、spec view、CI/SBOM、supply chain、exit | CAPA-021/022；17區；440/513/54/378 |
| D-12 Reporting/Operator Surface/UI | 域12 | 12 WorkSurface/UX V01–V12、report/watch/cockpit projection、XQ read-only | F01/F10/F15；UX 12 |
| D-13 Governance/Evidence/Claim Ceiling/Owner Checker | 跨域 | Owner/Reader/Maker/Checker/Publisher/Veto 分權；claim ceiling；TT/CR/H/Q | 20 Roles；Evidence planes |
| D-14 External Integration/Method Ecosystem/AES-CKRS | 跨域 | SWOF/FHS/GENIE、FDA/XQ 7 slots、外部工具、AES/CKRS 研究/工程控制映射 | X-01..X-22；AES/CKRS receipts |

### 6.2 七類 PrimaryKinds 199、39 Capability、16 Feature

- **199 = 1 PRODUCT + 39 CAPABILITY + 94 ARTIFACT + 16 COMPOSITION + 18 LIFECYCLE +
  12 PLATFORM + 19 RUNTIME_UNIT**；是實體分類不是 199 服務
  （`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L74-L86`）。
- **39 Canonical Capability**：由 Authority & Claim Routing 到 Local Backtest Daily OHLCV；
  完整列於 `deliverables/capability_registry_39.tsv`；不是 39 新服務。
- **F01–F16**：完整列於 `deliverables/product_feature_registry_16.tsv`；每項有 POS/NEG、
  Reader、PH、name（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L51-L70`）。
- **18 Brownfield BASE、20 Roles R00–R19、21 Skills、12 WorkSurface** 分表於
  `deliverables/base_asset_registry_18.tsv`、`role_registry_20.tsv`；
  `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L381-L432,L444-L466`。

### 6.3 R4 專業方法／領域（G0 原始專業語料）

R4 117 檔形成專業方法層：**Taleb**（生存優先非對稱暴露、六 Hard Gates、UNKNOWN、Via
Negativa/可選擇性/可逆實驗）；**AQT v3.0**（22 Kernel Objects、EvidenceEnvelope、PIT、
factor/strategy factory、統計反證、獨立驗證/Veto/Order separation）；**TW-ICT／ICT&SMC
／ICT v6／台股當沖 v3／市場資訊 v2**（ICT canonical/SMC auxiliary、35/28/19/19、台灣
制度/資料/Regime/Evidence/Scenario、22 具名策略 case-derived）；**XQ&XS**（XScript/
OutputContract/平台限制/7 效果概念的早期平台語義）
（`lanes/l1-professional-domain/lane-report.md` §3–4；`lanes/l1-professional-domain/claims.json` U1-C01..C73）。
**重要**：R4 全文 `SWOF/FHS/SQS-THC/GENIE/OpenSpec/AQTDT` = 0，無 SWOF/FHS 歷史連結；
所有 R4 僅為 G0 專業方法／參考，不是 SQS 產品規格、runtime 或直接被採納。

---

## 7. 技術選型與外部技術整合（comparison）

### 7.1 17 技術區塊（最新作者設計）

R5 L1 §12／SST 11-21 §06 的 17 區：`Agent Native`、`Coding`、`Spec/PIPD`、`Test/Skills`、
`Schema/Deps`、`Local State`、`PIT Analytics`、`Numeric/ETL`、`Quant/Experiment`、
`Knowledge/RAG`、`UX/Chart`、`Repo/CI`、`Agentic CI`、`XQ/XS Desktop`、`Finance/Risk`、
`SRE/Telemetry`、`Supply/Scale`。每區先 `Reuse-first → 原 Owner/ BASE → Native → Qualified OSS →
thin adapter → New package only on Need/FitGap`，NoFit 留 HOLD
（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L368-L402`；
`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451`）。

### 7.2 440 技術身份、513 Admission、54 Golden、378 Tool×Kind

440 個具名技術身份完整列於 `deliverables/external_technology_registry_440.tsv`；
五 namespace：`ECP_TECH43`（43）＋`NOBJ24`（24）＋`DCCF62`（62）＋`GLOBAL_TECH257`（257）＋
`TOOL_R2_TECH54`（54）。Requiredness 異質：18 HARD（Python/Pydantic/JSON Schema/pytest/
Hypothesis/Parquet/DuckDB/MLflow/Qlib/OTel/GitHub Actions/CODEOWNERS/SBOM/Attestation/
SLSA/Sigstore/OpenSSF/XQ-XS）、OPTIONAL 209、CONDITIONAL 109 等；action：NO_INSTALL 237、
EVAL_ONLY 142、REUSE_EXISTING_FIRST 40、HARD_SOURCE_OBLIGATION 18、BASE_REQUIRED 3
（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119,L1512-L1515`）。
（摘要短名對應完整 enum：NO_INSTALL_UNTIL_NAMED_NEED、EVAL_ONLY_PENDING_ECP_NEED、
`REUSE_EXISTING_FIRST__PROBE`、`HARD_SOURCE_OBLIGATION__FITGAP_OR_OWNER_CR`、
BASE_REQUIRED__PROBE；完整欄位與逐列值見 registry TSV。）
513 = 440 + 73 SWOF workflow routes；54 Golden 全部 `EXPECTED_NOT_OBSERVED`（50
DESIGN_ONLY/NOT_QUALIFIED + 4 FINANCIAL_EFFECT_DENY/NO_TRADE）；378 = 54×7 Tool×Kind。
這些全部是來源登錄與設計決定，**不是安裝清單或 pass**。

### 7.3 AES 1.0.0 + CKRS 0.7.0（Phase 2/3 研究控制面）

- AES 提供 GoalCard/PlanRevision/LaneMatrix/HostReceipt/ExecutionGrant/LaneLease/
  EffectAttempt/TRC/acceptance；CKRS 提供 brief/O0–O8/搜尋/evidence-verify/challenge/
  report-audit/manifest。兩者是本研究/工程控制與證據平面，不取代金融 Writer、R09/R16/
  R18、HGK/原 Pipd；所有 local receipts `TEST_ENV_ONLY`、`host_authenticity_verified=false`。
- `aes loop audit` packaged runtime 在本 session 重跑仍 `FAIL_CLOSED`（DOP/RCC/TRC/JIT/
  EDL/FSOC 缺件）；如實保存於 `control/receipts/aes-loop-audit.json`，不補造。
- AES/CKRS 不在 R3/R5 原文（literal 0）；取代 SWOF/FHS 為 Phase 2/3 研究推論，需 Owner/HGK
  正式決策後才可成組織控制面。

### 7.4 Fresh web 查核

2026-12-26 平台 `web_search` 5 查詢只回傳 3 組摘要：OpenSpec v2.4.2（2026-12-21 public
release；OpenSpec repo；較 R5 作者候選 v2.1.1 更新）、DuckDB 官方 Parquet docs/
SQLite WAL/FTS5 docs、pytest/Hypothesis 官方 docs；MLflow/Temporal 本輪未回傳，沿用
Phase 2 baseline。所有結果只為 `TECH_SUPPORT`，不證明已安裝/license/Windows/runtime
qualified（`tools/external-tool-evidence-phase3.md`；`tools/web-evidence-phase3.json`）。

---

## 8. 三代演化（最初原始→中期升級→目前最新）（comparison）

### 8.1 巨觀時間線

| 世代 | 日期範圍 | 主要文件／版本 | 核心變化 |
|---|---|---|---|
| **G0 最初原始** | 2026-07-24～08-27 | R4（Taleb/AQT v3/TW-ICT/ICT&SMC/XQ&XS）；R1 SQS 13 DOC/FSDT/ECP；R2 意圖/SSOT/實作前/RBWI/legacy | 專業方法與金融原意：FSDT-first、FiveClocks/Rights、R09/R00/R13/R16/R18、Paper/Replay、AI-to-AI、HITL、Brownfield；尚無 199/231/440/AES 等升級分母 |
| **G1 中期升級** | 2026-09-17～10-21 | R3 SWOF-F/7K Projection/4stage前身/Taleb-AQT 抽取/MS-CEP/AQT×SWOF×SQS；R5 PIPD-LS-PKG 30 DOC/71 檔 | 抽取 SWOF-F/AQT/Taleb/外部輪子；199 PrimaryKinds、231 Crosswalk、101/42、43/24/62/257/73、30 DOC 高保留正文；但多為作者設計與 static audit |
| **G2 目前最新** | 2026-11-04～11-21 | R3 11-05 4stage/能力鑑定、11-06 技術選型、11-15 r4/方案；R5 11-16～17 四軸/需求/基座/L0-L2、11-21 SST_PLP r2 | PH00、PH01-04、BL-01S Proposed、五 Kernel/五窄腰、五 FHS Seam、17區、440/513/54/378、R5 SST Hermes v0.23.2、FHS 退出圖、92 DOC/81 H1/24 W、Q/H pending；全部仍 author design |
| **Phase1–3 研究** | 2026-12-25～26 | Phase1、Phase2、Phase3 本報告 | AES 1.0.0/CKRS 0.7.0 控制/證據平面；SWOF/FHS→AES；680 檔全域總表；local receipts TEST_ENV_ONLY；loop audit FAIL_CLOSED |

### 8.2 12 條跨世代軸（詳 `deliverables/generation_evolution.tsv`）

1. **產品身份/交付**：G0 單一 SQS-THC 金融產品 → G1 三條正式候選 BL + 30 DOC → G2 PH00+PH01–04、Parent+Delta、BL-01S-PROPOSED。
2. **功能/需求**：G0 JTBD/痛點/I-P-G-F 抽象 → G1 3/4 stage 候選 → G2 F01–F16、REQ-01–18、18 CAP、24 WnM、可變 B。
3. **能力/母數**：G0 五 Kernel/FSDT/時間/方法 → G1 199/231/101/42、43/24/62/257/73 → G2 440/513/54/378、34+1、18 BASE/34 Legacy、20 Roles/21 Skills/12 WS。
4. **方法**：G0 R4 專業文獻（Taleb/AQT/TW-ICT/ICT&SMC/XQ）＋TW-ICT v3.0 → G1 AQT/Taleb/MS-CEP donor → G2 17 區/440 與 42 Fitness；R4 無 SWOF/FHS 連結。
5. **時間/資料/知識**：G0 SQLite/FTS5/DuckDB/Parquet + PIT/Rights → G1 SWNDF/DCCF/3 Memory/4 Storage → G2 R5 L1/L2 保留原四 Storage/三 Memory，Graph/Vector 非預設。
6. **風控/驗證**：G0 R09/Taleb/R16 分權 → G1 Taleb Six Hard Gates/AQT 獨立驗證加入 → G2 R09/R16/R18 不變；MLflow/Qlib HARD 衝突未解。
7. **執行/世界事實**：G0 Broker BoR/XQ read-only/Paper → G1 SWOF ports/FDA 7 slots/R13/R16/R18 → G2 7 slots/8 read ports/R5 SST broker_live_submit 永 DENY/UNKNOWN reconcile。
8. **外部工具/版本**：G0 local-first 基底 → G1 Hermes v0.22.5/AQT/Taleb/OpenSpec v2.0 → G2 R5 L1 v0.23.1→SST 11-21 v0.23.2/OpenSpec v2.1.1，fresh web 見 v2.4.2；全部 NOT_INSTALLED。
9. **SWOF/FHS**：G0 無正式 SWOF/FHS → G1 SWOF-F/GENIE/FHS Shared 前提 → G2 三 OFF 仍核心＋FHS 七根退出圖；Phase2 AES 取代（推論）。
10. **治理/證據**：G0 Owner Truth Matrix/SSOT/P0-CIP → G1 PLP/candidate CR/TT → G2 Q01–Q03/H01–H12/24 W/92 DOC/81 H1；全部 author design。
11. **UI/報告**：G0 AI-to-AI machine-native first/report on-demand → G1 12 WorkSurface/RAG/knowledge → G2 UX V01–V12/12 WorkSurface；Phase3 以研究報告+TSV/JSON 作 on-demand 交付。
12. **AES/CKRS**：G0/G1/G2 原文無 AES/CKRS/PA-ASES → Phase1–3 研究映射（local receipts TEST_ENV_ONLY）；非歷史決議。

---

## 9. 全域總表檔案導覽（deliverable map）

| 檔案 | 內容 | 列數 |
|---|---|---:|
| `deliverables/GLOBAL_MASTER_TABLE.md` | 可讀全域總表：產品8、能力域14、技術17、外部22、世代12、分母17 | — |
| `deliverables/GLOBAL_MASTER_TABLE.json` | 同源結構化總表 | — |
| `deliverables/product_domains.tsv` | P-01..P-08 | 8 |
| `deliverables/capability_domains_14.tsv` | D-01..D-14 | 14 |
| `deliverables/technical_domains.tsv` | T-01..T-17 | 17 |
| `deliverables/external_technology_integration.tsv` | X-01..X-22 | 22 |
| `deliverables/generation_evolution.tsv` | E-01..E-12 | 12 |
| `deliverables/denominator_registry.tsv` | N-01..N-17 | 17 |
| `deliverables/external_technology_registry_440.tsv` | 440 具名技術逐列（namespace/id/name/Requiredness/action/初選/來源行） | 440 |
| `deliverables/capability_registry_39.tsv` | 39 Canonical Capability | 39 |
| `deliverables/product_feature_registry_16.tsv` | F01–F16 | 16 |
| `deliverables/role_registry_20.tsv` | R00–R19 | 20 |
| `deliverables/base_asset_registry_18.tsv` | 18 Brownfield BASE | 18 |
| `deliverables/external_technology_registry_summary.json` | 440 統計與警告 | — |
| `replacement/sw-of-fhs-to-aes-phase3-matrix.md` | SWOF/FHS→AES/外部取代矩陣 | — |
| `taxonomy/domain_taxonomy.md` | 域分類正規化與命名空間防衝突 | — |

> 機器可讀表由 `scripts/build_master_table.py`、`scripts/extract_external_registry.py`、
> `scripts/extract_core_registers.py` 生成；來源列號均在 `source_locator` 欄。

---

## 10. 反證、衝突與 HOLD（counterevidence）

1. **R3/R5 無 G0 第一手文件；日期污染 14 檔（CR-U3-01/02）**：inventory `effective_date`
   把內文引用日當檔日，R3 6+R5 8 誤列 G0；另有提問/回答日期 11-13/16 vs 封面 11-17 差。
   修正與雙日期保留於 `evidence/generation-corrections.md`、`lanes/l3-upgrade-evolution/lane-report.md` §2。
2. **世代正式層級未定（CR-U3-03/04）**：r4 11-15/v0.23.1 → R5 L0/L1/L2 11-17/v0.23.1
   → R5 SST 11-21/v0.23.2；無跨 corpus 原 Reader 核准；不以 r4 覆寫較晚 R5，也不以
   R5 自動 supersede r4；Hermes 版本漂移 0.22.5→0.23.1→0.23.2 全部未實機。
3. **ICT 34/35（CR-U3-07）**：G1 曾稱 35/35，能力鑑定 G-02 指 R4 主表僅列 001–034；
   R5 L1/SST 保留 34 Upstream＋1 Owner Pending；不得虛構第 35 Object。
4. **80 vs 83 B（CR-U3-08）**：R5 L2 自記 24 W 表內 83 B 種子 vs 先前 80 B 字面，
   `CR-B-80-VS-83_OPEN`；B 是動態 bounded 包，不可硬鎖數。
5. **SWOF 八 Port 兩套命名（CR-U3-05）**：4stage/SST 的官方候選名與 R5 技術基座
   L198-L211 候選語義不一致；原 ABI 未得，只可 `SWOF_OFF`。
6. **FHS 五 Seam vs 七根（CR-U3-06）**：不同抽象（介面流程 vs 影響域），無同 Scope 映射；
   不得以一方證明另一方；R5 L1/SST 仍區分。
7. **FiveClocks 欄位 alias（CR-U3-10）**：R3 r4 L5739 用 `event_at/observed_at/available_at/
   known_at/decision_as_of`，canonical FSDT DOC-06 另套欄位；AES adapter 需顯式 mapping，
   不得猜或默認。
8. **MLflow/Qlib Requiredness 衝突（CR-U3-09）**：ECP TECH14/15 HARD vs DOC17
   RESEARCH_ONLY；作者不得私降 OPTIONAL，也不得未經 FitGap 安裝，`HARD_SOURCE_FITGAP_HOLD`。
9. **R5 SST 11-21 自相限制（CR-U3-12）**：`AUTHOR_DESIGN_ONLY`、`original_reader UNBOUND`、
   `host_state HOST_PENDING`、`repo_binding REPO_UNBOUND`、Q01–Q03 PENDING、H01–H12 hold、
   `SUPERSESSION_PENDING`、`FIN_ORDER=DENY`；author activation 只作用於自身作者正文。
10. **R4 與 SWOF/FHS 無歷史連結**：R4 全文 SWOF/FHS/SQS-THC/GENIE/OpenSpec = 0；
    R4 只能作專業方法／參考，不得宣既有 lineage/相容性或被 SWOF 採用。
11. **重複檔與母數斷面（CR-U3-11/13）**：R3 12 完全同 SHA 群（26 路徑/14 冗餘）、R5
    無同 SHA 但同作者系譜；跨 corpus 41 duplicate SHA groups；多個快照 267/274/284/306/310/92
    不可相減推缺件或相加為服務。
12. **AES/CKRS 缺席（CR-U3-14）**：R3/R5 literal 0；Phase2/3 的 AES-first 是推論，需
    Owner/HGK；AES local receipts `TEST_ENV_ONLY`、loop audit `FAIL_CLOSED`。
13. **SWOF/FHS 未實作（CR-U3-15）**：4stage `effect_permission=NONE`/`PROPOSED_NOT_OWNER_RATIFIED`；
    R5 SST `HOST_PENDING/REPO_UNBOUND`；所有 Port/Seam 只是作者候選。
14. **R1/R2 內角色命名碰撞**：08-04 SQS DOC-08 的 R09/R13/R16/R18 vs 08-26 ECP DOC-00 的
    R09 Independent Risk/R13 Reconciliation/R16 Validator/R18 Publisher 不同；不可混讀。
15. **R1/R2 術語缺口**：`Single Financial Writer`/`Financial Writer`/`PIPD` literal 0；
    R1 `SBL` 多為證券借貸，不是工程基座；`FSDT-first` 是設計原意，不能說已採納 AES。
16. **R4 方法與版本缺口**：AQT/TW-ICT/XQ&XS/Taleb 各冊自標 S4/S5/STATIC，未 runtime /
    NRTV / replacement；TW-ICT v3.0 等不同分母 1358/1895/1329/1653；台股當沖 DOC-13
    no blueprint (P0 authorized extension)，待 ADR ratify；XQ SDT GAP。
17. **R3/R5 方案 CR 未關**：SST-CR-01..18、Q01–Q10、H01–H12 等全 OPEN；本報告
    不替 Owner 關閉。
18. **Web 查核不對稱**：fresh 只 3 組；MLflow/Temporal 未回本輪；440 技術未逐項 web
    核查；任何搜尋命中不等於安裝、license、CVE/SBOM 或 runtime qualification。

---

## 11. 取捨（tradeoffs）

1. **完整性 vs 可操作性**：保留 199/440/513/54/378 全分母與逐 ID，換來高度可追溯但登錄/
   閱讀負擔大；解法是 14 域總表+分層總表，不刪分母。
2. **原生 Hermes/Host 體驗 vs Host 未證**：R5 SST 目標 Hermes v0.23.2 尚未 probe；
   Phase 2/3 採 AES/Native-Codex 控制+optional Hermes UI，以降低單機宿主硬依賴，
   代價是 AES local receipts 僅 TEST_ENV_ONLY、仍需真 Host late bind。
3. **外部輪子最大化重用 vs 第二 SSOT/Queue**：重用 SQLite/DuckDB/pytest/OpenSpec/MLflow 等
   可降低自造，但所有工具都須 FitGap/TRC/ProviderOFF；Temporal/Restate/K8s/Redis 等
   不因熱門度升為預設。
4. **雙 FUO（金融研究/工程變更） vs 單一成功指標**：保留兩條獨立成功門與各自 POS/NEG，
   避免工程綠燈冒充金融研究有效；代價是 MVP 需要兩套 evidence。
5. **WnM/B 分批 vs 過度治理**：WnM 保完整覆蓋、B 降 Token/作用半徑；若 B 使整合成本
   上升或出現空 B，則回退 1B/縮 W；不可增第二 scheduler/compiler。
6. **方法語料豐富（Taleb/AQT/TW-ICT/ICT&SMC） vs 方法不被實證**：引用這些方法可提高
   風險與研究治理，但它們各是作者文獻、無 SQS linkage；只能作 reference/CR 候選，
   不能當採納/收益證明。
7. **最新版本追逐 vs 可控 pin**：SST 11-21 的 v0.23.2/OpenSpec v2.1.1 vs fresh web
   OpenSpec v2.4.2，若追最新會持續 drift；保留版本 pin、到期再評估，不自動跟 main。
8. **來源文件的完整保存 vs 結論精簡**：保留 92 DOC/81 H1/24 W 等追蹤分母與衝突，使
   報告較長；但避免舊版 summary 壓平 OriginalID/child/NEG 造成誤判。

---

## 12. 建議（recommendation）

### 12.1 總體建議

**採納主案**：以 **SQS-THC 單一金融產品＋14 域責任圖（D-01..D-14）＋G0/G1/G2 三代 lineage**
作為後續規劃的共同語言；以 **R5 L1/L2（11-17）+ SST 11-21（11-21）作目前最新作者設計對照**，
但不以任一方正式取代原 30 DOC/13 SQS/30 FSDT/19 ECP；以 **AES 1.0.0 全棧/全內鏈 +
CKRS 0.7.0** 作為研究/工程控制與證據平面（需 Owner CR 才正式化）；以 **17 區/440 逐項
TRC FitGap** 管理外部工具；以 **SWOF/FHS=未證基座、三 OFF baseline** 將其從關鍵路徑移除。

### 12.2 不採納方案

- 不採納「A. 以 FHS/SWOF 作為工程必需基座」：無實作、無 ABI、無 Host/Repo evidence。
- 不採納「B. 以 R5 SST 11-21 或 R3 r4 單方取代全部舊冊」：無 Owner/Reader 核准，且有
  Q/H/CR/世代衝突。
- 不採納「C. 把 199/440/513 全部安裝或拆成服務」：母數與服務無關；會直接放大自造。
- 不採納「D. 以 AES/CKRS 取代 FSDT/HGK/R16/R18/Publisher」：AES 僅研究/工程控制。
- 不採納「E. 讓 Hermes/LLM/研究工具/外部平台輸出直通交易」：違反 R09/R00/R13/R16/R18。
- 不採納「F. 把 R4 AQT/TW-ICT/XQ 方法語料當 SQS 正式規格」：無 SQS/SWOF/FHS 歷史關聯。

### 12.3 後續工作波次（提案，未執行）

| 波次 | 工作 | 出口 Gate／產物 | 禁止 |
|---|---|---|---|
| U0 | Owner/Reader 邊界凍結：單一產品主根、五 Kernel、R09/R00/R13/R16/R18、AES/CKRS 角色 | Owner CR＋HGK 正式 scoped WorkOrder；Q/H 列表 | 不得以文件自簽 Owner/Release |
| U1 | 世代/文件衝突收斂：r4 11-15 vs R5 L1/L2 11-17 vs SST 11-21、日期 14 檔、CR 編號 | 公認 generation ledger 與 OriginalID crosswalk；Q01–Q10/H01–H12 逐件裁定 | 不以最新檔名覆寫原 Writer |
| U2 | 域與能力基線：14 域、199/231/101/42/18 BASE/34 Legacy、39 CAPA/16 F | 逐域 POS/NEG/Owner/Consumer、缺證 HOLD | 不新增第八 PrimaryKind、不把 199 當服務 |
| U3 | 外部技術 TRC：17 區/440 逐列 Need→FitGap→pin/license/Windows/probe/ProviderOFF/rollback | 每項工具 TRC receipt；HARD/EVAL 衝突原 Owner 裁決 | 不把搜尋命中/星數當 admission |
| U4 | WnM/B/PH 施工控制：PH00–04、24 WnM、可變 B、24/80–83 CR | WnM/B control card、Integration Oracle、Stop/Resume | 不建第二 scheduler/queue/PIPD compiler |
| U5 | AES/CKRS 正式化：Blueprint Compiler/FDE/CKRS view/evidence；責權對應金融/工程效果 | AES/CKRS local receipts + 真 repo/Host/Reader late bind | 不把 AES 當 FSDT/HGK/R16/R18 |
| U6 | 方法/資料採納：R4 Taleb/AQT/ICT&SMC/XQ 只作 reference；資料 rights/license；FHS/SWOF 全退關鍵路徑 | 每方法/資料來源 FitGap、Owner ACK、三 OFF 可運作 | 不自造第二金融/方法/資料 truth |
| U7 | 獨立驗證與發行：原 R16/R18/Checker/Publisher、真 Host、真 Broker、真前後讀回 | 外部獨立 receipts/Release Owner | 本研究與 AES local receipt 永不冒充 |

### 12.4 待 Owner 決策清單（優先）

1. R3/R5 方案 CR（SST-CR-01..18）與 Q01–Q10/H01–H12 中，哪些可縮小到 MVP？
2. Hermes 目標版本要 pin 在 v0.23.1 或 v0.23.2？本機 Windows Host 六狀態實測由誰執行？
3. ICT Object 35（34+1 Owner Pending）如何裁決？80 vs 83 B 字面如何處理？
4. FiveClocks canonical 欄位/alias 與 SWOF 8 Port 官方名字由哪個原 Reader 裁定？
5. MLflow/Qlib 等 ECP HARD 與 DOC17 EVAL 衝突如何裁決（FitGap or Owner CR）？
6. AES/CKRS 是否正式成為研究/工程控制面（HGK change policy / scoped WorkOrder）？
7. SWOF/FHS 是否正式從所有 critical path 退出，僅保留 read-only port/Seam 候選與三 OFF baseline？
8. R5 SST 11-21 與 R5 L1/L2 11-17 的跨 corpus 正式 supersession 範圍與原 Reader 接收程序。

---

## 13. 限制（limitations）

1. **來源 corpus 全為作者端設計／研究文件**：R1–R5 無 Owner/Reader 正式核定；許多自標
   `NOT_RUN`/`NOT_PROBED`/`NOT_VERIFIED`/`HOLD`；本報告未升格。
2. **未達 L4/L5**：無真 Windows/Hermes/Codex runtime、無真 repo write、無真 XQ/FDA/
   Broker/BoR、無獨立 checker/Publisher 簽章、無 production/live trading。
3. **閱讀覆蓋限制**：l2 直接讀 61 檔（R1/R2 416 檔全 metadata/heading 導覽）；l1 全開
   117 檔但大型 audit/重複案例僅抽讀；l3 42 檔原文抽讀、147 檔 metadata；不是 680 檔逐行
   語義簽核。CKRS report-audit coverage 為檔名/路徑 heuristic，不是語義完整率。
4. **方法語料非實務驗證**：Taleb/AQT/TW-ICT/ICT&SMC/XQ&XS 是專業文獻/作者設計，
   有不同版本/分母、S4/S5 自限、無 SQS/SWOF/FHS 歷史連結；不構成收益、法遵、交易有效
   或 production 保證。
5. **外部 web 覆蓋不完整**：fresh 只 3 組（OpenSpec/DuckDB+SQLite/pytest+Hypothesis）；
   MLflow/Temporal 未回傳；440 技術未逐項 web 查核；URL/版本/費率可能 drift；所有結果
   只作支援。
6. **AES/CKRS 限制**：local receipts 全 `TEST_ENV_ONLY`、`host_authenticity_verified=false`；
   `aes loop audit` packaged 仍 `FAIL_CLOSED`（DOP/RCC/TRC/JIT/EDL/FSOC 缺件），
   不補造；CKRS 整體 research_status 若為 BLOCKED（coverage channels 空）與 claim-level
   VERIFIED 分開，不能說全語料已驗證。
7. **日期/世代限制**：inventory 自動日期污染已校正 14 檔，但仍有提問/回答日期兩說
   （11-13/16 vs 11-17）；某些文件 fast/slow 日期不同，保留 conflict 不硬定一。
8. **未動其他 repo/平台**：SBL/HGK/Hermes/FHS/SWOF/Fabric/AQT/XQ 真 repo、帳戶、權利、
   Live 皆未接觸；本報告不宣任何安裝、認證、授權或部署。
9. **本報告非 Owner 核准、非 release**：任何後續施工、採納、採購、變更需原 Owner/Reader/
   Issuer/Checker/Publisher 與 HGK scoped WorkOrder；本報告不得作 waiver。

---

## 14. 證據與 Claim Ledger（evidence）

1. **全量 inventory**：`evidence/corpus-inventory.json`（680 檔、SHA、bytes、lines、CJK、
   dates、generation、keywords、duplicates）；`evidence/corpus-map.md`；generation 修正
   `evidence/generation-corrections.md`。
2. **三 lane 報告與 claims**：
   - `lanes/l1-professional-domain/lane-report.md`（17,701 CJK）／`claims.json` 73 筆
     （69 FACT、3 GAP、1 INFERENCE）；覆蓋 R4 117 檔、62 個來源檔 locators；
   - `lanes/l2-original-design/lane-report.md`（14,424 CJK）／`claims.json` 55 筆
     （48 FACT、7 GAP）；直接深讀 61 檔、416 全 metadata、94 個 unique locator；
   - `lanes/l3-upgrade-evolution/lane-report.md`（15,482 CJK）／`claims.json` 78 筆
     （68 FACT、9 GAP、1 INFERENCE）；R3 65+R5 82 全掃描、42 檔抽讀、78 條證據表；
   - 合計 **206 筆 claims**（FACT 185＋GAP 19＋INFERENCE 2），跨 >100 個來源檔。
3. **Locator validation**：`evidence/locator-validation.json`（R1–R5 portable locator
   語法/存在/行號界線檢查；零 invalid；只證位置 membership，非語義 entailment）。
4. **CKRS receipts（local structural）**：
   - `ckrs/brief.json`（13 requested dimensions）、`ckrs/jit-state.json`（O0–O8 COMPLETE）、
     `ckrs/searches/` 16 query ledgers；
   - `ckrs/verification/`：2/2 material claims claim-level `VERIFIED`、3/3 valid sources、
     3 independent files、quote-bound、challenge `RESISTED`（C-P3-01 author-design-only；
     C-P3-02 Hermes version drift）；整體 `research_status=BLOCKED`（coverage channels 空，
     與 claim-level VERIFIED 分開）；result SHA-256 見 `ckrs/verification/verification-summary.json`；
   - `ckrs/report-audit.json`：strict coverage on source root；
   - `ckrs/query-summary.json`、`ckrs/delivery-manifest.json`、`ckrs/source-manifest.json`；
     `ckrs/evidence-ledger.md`、`ckrs/coverage-matrix.csv`、`ckrs/reverse-audit.md`、`ckrs/intent-quotes.md`。
5. **AES receipts（local structural）**：`control/receipts/`：aes-version、aes-doctor
   （VERIFIED_READBACK）、plan-import、lanes validate、host-probe、ckrs-v050-binding、
   activation、dispatch-ticket、execution-grant、grant-verify、aes-loop-audit（FAIL_CLOSED）、
   AES root manifest verify；`control/state.db`；`control/acceptance-summary.json`。
6. **Web/Tool evidence**：`tools/external-tool-evidence-phase3.md`、
   `tools/web-evidence-phase3.json`；baseline R0
   `research/aes-ckrs-loop-sqs-thc-upgrade-2026-12-25/tools/external-tool-evidence.md`。
7. **Claim ceiling**：所有 R1–R5 原始 "FACT" 只為 file-level document fact；所有
   "INFERENCE" 為 Phase3 綜合；所有 "GAP" 是未取得原 Owner/Repo/Host/runtime evidence；
   不得把本 ledger 的任何 certificate 升為 production/live/R16/R18。

---

## 15. 附錄：來源全量索引（680 檔）

> 以下由 `evidence/corpus-inventory.json` 自動產生，列 R1–R5 全部 680 檔；
> 檔名/行數/SHA 存在只證已納入 inventory，不證逐行語義已讀。
<!-- ALL_680_SOURCE_INDEX -->

| Root | Relative path | Lines | Bytes | Generation | Effective date | SHA-256 prefix |
|---|---|---:|---:|---|---|---|
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md` | 3844 | 235308 | G0_INITIAL_ORIGIN | 2026-08-04 | `db2d911f1cad03a4` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md` | 2128 | 175256 | G0_INITIAL_ORIGIN | 2026-08-04 | `cd29f9afe23ff045` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-02_2026-08-04_r2.md` | 5540 | 522926 | G0_INITIAL_ORIGIN | 2026-08-04 | `2df0c1af385a048a` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md` | 8097 | 385383 | G0_INITIAL_ORIGIN | 2026-08-04 | `244853748769d3c9` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md` | 3705 | 320628 | G0_INITIAL_ORIGIN | 2026-08-04 | `a4f736f084118f36` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md` | 6862 | 2390346 | G0_INITIAL_ORIGIN | 2026-08-04 | `3834a10efbe26def` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-06_2026-08-04_r2.md` | 4189 | 257663 | G0_INITIAL_ORIGIN | 2026-08-04 | `d18930b18aecabb2` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-07_2026-08-04_r2.md` | 6648 | 410261 | G0_INITIAL_ORIGIN | 2026-08-04 | `a01f83c4cbbce1dd` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md` | 8121 | 548799 | G0_INITIAL_ORIGIN | 2026-08-04 | `5200271c7af1c9fe` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md` | 23577 | 724552 | G0_INITIAL_ORIGIN | 2026-08-04 | `09494ac68030174b` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md` | 4811 | 440166 | G0_INITIAL_ORIGIN | 2026-08-04 | `4d9eba36c4ef90e6` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-11_2026-08-04_r2.md` | 16959 | 814522 | G0_INITIAL_ORIGIN | 2026-08-04 | `cdeb06eefc2dacac` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md` | 11462 | 484541 | G0_INITIAL_ORIGIN | 2026-08-04 | `628042692d83a2b7` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-00_2026-07-31_r2.md` | 6716 | 373457 | G0_INITIAL_ORIGIN | 2026-07-31 | `04e0e3071127ef0b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md` | 10314 | 1110401 | G0_INITIAL_ORIGIN | 2026-07-31 | `410dab9ad0c18720` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-02_2026-07-31_r3.md` | 6527 | 417544 | G0_INITIAL_ORIGIN | 2026-07-31 | `0ccaad683490348d` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-03_2026-07-31_r2.md` | 13665 | 935926 | G0_INITIAL_ORIGIN | 2026-07-31 | `fa7cb4385785df19` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-04_2026-07-31_r3.md` | 6661 | 505175 | G0_INITIAL_ORIGIN | 2026-07-31 | `9cb79be47f648bca` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-05_2026-07-31_r2.md` | 4312 | 1147080 | G0_INITIAL_ORIGIN | 2026-07-31 | `ae68fa557dd5591f` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md` | 4172 | 340131 | G0_INITIAL_ORIGIN | 2026-07-31 | `3cd6e70cef7047d8` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-07_2026-07-31_r2.md` | 8465 | 641558 | G0_INITIAL_ORIGIN | 2026-07-31 | `b36f9d2615d30e0b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-08_2026-07-31_r2.md` | 4427 | 273034 | G0_INITIAL_ORIGIN | 2026-07-31 | `daa1dfaa0f356592` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-09_2026-07-31_r2.md` | 8460 | 965499 | G0_INITIAL_ORIGIN | 2026-07-31 | `f4c7340f8eaf812d` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-10_2026-07-31_r2.md` | 5216 | 426071 | G0_INITIAL_ORIGIN | 2026-07-31 | `bcee23ab941d74a7` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-11_2026-07-31_r2.md` | 11463 | 376936 | G0_INITIAL_ORIGIN | 2026-07-31 | `2172b47fbde22310` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-12_2026-07-31_r3.md` | 13169 | 1319393 | G0_INITIAL_ORIGIN | 2026-07-31 | `e763ca0a79271fca` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-13_2026-07-31_r3.md` | 4494 | 387581 | G0_INITIAL_ORIGIN | 2026-07-31 | `b2b7dd12fc18d5f8` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-14_2026-07-31_r3.md` | 9318 | 683315 | G0_INITIAL_ORIGIN | 2026-07-31 | `09b7fcd6c03ad32f` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-15_2026-07-31_r2.md` | 3764 | 244196 | G0_INITIAL_ORIGIN | 2026-07-31 | `adb18bfc49d6e57b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-16_2026-07-31_r2.md` | 3271 | 202100 | G0_INITIAL_ORIGIN | 2026-07-31 | `2f6876f3fc506863` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-17_2026-07-31_r2.md` | 5057 | 865622 | G0_INITIAL_ORIGIN | 2026-07-31 | `a484543434bea321` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-18_2026-07-31_r2.md` | 12797 | 581060 | G0_INITIAL_ORIGIN | 2026-07-31 | `d502d0fa3e626c12` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-19_2026-07-31_r2.md` | 8902 | 718037 | G0_INITIAL_ORIGIN | 2026-07-31 | `2ceb70d7cc15f1d1` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-20_2026-07-31_r2.md` | 18060 | 1333275 | G0_INITIAL_ORIGIN | 2026-07-31 | `7d96f4862353bb37` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-21_2026-07-31_r2.md` | 10130 | 1314674 | G0_INITIAL_ORIGIN | 2026-07-31 | `b5108601cc830776` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-22_2026-07-31_r2.md` | 10327 | 705715 | G0_INITIAL_ORIGIN | 2026-07-31 | `fab83ab0bff3b464` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-23_2026-07-31_r2.md` | 6172 | 471228 | G0_INITIAL_ORIGIN | 2026-07-31 | `0cb380c69987acfc` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-24_2026-07-31_r2.md` | 9425 | 611323 | G0_INITIAL_ORIGIN | 2026-07-31 | `3ded710847a00220` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-25_2026-07-31_r2.md` | 11928 | 1151452 | G0_INITIAL_ORIGIN | 2026-07-31 | `366a9d57c36cb3cd` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-26_2026-07-31_r2.md` | 7971 | 840878 | G0_INITIAL_ORIGIN | 2026-07-31 | `3a98629b3f5984c0` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-27_2026-07-31_r2.md` | 17587 | 1073437 | G0_INITIAL_ORIGIN | 2026-07-31 | `6d95955e1100ab84` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-28_2026-07-31_r2.md` | 4360 | 259043 | G0_INITIAL_ORIGIN | 2026-07-31 | `1f8737ef5ad1a75e` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-29_2026-07-31_r2.md` | 14813 | 1346543 | G0_INITIAL_ORIGIN | 2026-07-31 | `5ce3b383308b718e` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md` | 3790 | 621943 | G0_INITIAL_ORIGIN | 2026-08-26 | `1eed6ad19df66715` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md` | 2196 | 273752 | G0_INITIAL_ORIGIN | 2026-08-27 | `90f18b632e66e9a5` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-02_2026-08-27_r2.md` | 8816 | 2035324 | G0_INITIAL_ORIGIN | 2026-08-27 | `950f0dea28a2fc00` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md` | 2551 | 223534 | G0_INITIAL_ORIGIN | 2026-08-27 | `151a4baa17c84bde` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-04_2026-08-27_r2.md` | 2582 | 362130 | G0_INITIAL_ORIGIN | 2026-08-27 | `4fcfe69eccb803df` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-05_2026-08-27_r1.md` | 3536 | 290068 | G0_INITIAL_ORIGIN | 2026-08-27 | `4cfbf9ca5e783963` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-06_2026-08-27_r2.md` | 2667 | 256001 | G0_INITIAL_ORIGIN | 2026-08-27 | `ef845f7da28c5e30` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md` | 12991 | 2121631 | G0_INITIAL_ORIGIN | 2026-08-27 | `c16a5d678397eaa3` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-08_2026-08-27_r2.md` | 2110 | 161019 | G0_INITIAL_ORIGIN | 2026-08-27 | `9ac4eed2dedb8364` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md` | 18277 | 14297132 | G0_INITIAL_ORIGIN | 2026-08-27 | `fcf87f8840689bb0` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-10_2026-08-27_r2.md` | 4036 | 818878 | G0_INITIAL_ORIGIN | 2026-08-27 | `288a54eb7064abfd` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-11_2026-08-27_r2.md` | 6927 | 1653448 | G0_INITIAL_ORIGIN | 2026-08-27 | `77eed7e3227f0908` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-12_2026-08-27_r2.md` | 8449 | 1157659 | G0_INITIAL_ORIGIN | 2026-08-27 | `a100b0dff6b172d1` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-13_2026-08-27_r2.md` | 7908 | 873477 | G0_INITIAL_ORIGIN | 2026-08-27 | `4237a5d9c82533f7` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-14_2026-08-27_r2.md` | 2458 | 318666 | G0_INITIAL_ORIGIN | 2026-08-27 | `006b697ae60c456f` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-15_2026-08-27_r2.md` | 2245 | 241339 | G0_INITIAL_ORIGIN | 2026-08-27 | `1db94a94b7453d52` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-16_2026-08-27_r2.md` | 3056 | 229258 | G0_INITIAL_ORIGIN | 2026-08-27 | `fbc6d5f9505b6395` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-17_2026-08-27_r2.md` | 4734 | 3259704 | G0_INITIAL_ORIGIN | 2026-08-27 | `6cbaa826a2eb87f6` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-18_2026-08-27_r2.md` | 1643 | 303147 | G0_INITIAL_ORIGIN | 2026-08-27 | `8de395e9682253df` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-01.md` | 10833 | 1608622 | G0_INITIAL_ORIGIN | 2026-07-29 | `e426733818ee9fed` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-02.md` | 25392 | 1548737 | G0_INITIAL_ORIGIN | 2026-07-29 | `f552bc31de6ff5f0` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-03.md` | 17604 | 1632903 | G0_INITIAL_ORIGIN | 2026-07-29 | `54d0a6c6a51cf700` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-04.md` | 12523 | 1238628 | G0_INITIAL_ORIGIN | 2026-07-26 | `8643a3bcfcf7077b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-05.md` | 8097 | 2358473 | G0_INITIAL_ORIGIN | 2026-07-26 | `ac01eee18d1aedd7` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-06.md` | 18750 | 2453666 | G0_INITIAL_ORIGIN | 2026-07-26 | `50240bbbd644ee3f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-07.md` | 9288 | 2252028 | G0_INITIAL_ORIGIN | 2026-07-26 | `018caac4d8771fea` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-08.md` | 8129 | 1596818 | G0_INITIAL_ORIGIN | 2026-07-26 | `ccfd646354beac2c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-09.md` | 8575 | 1744419 | G0_INITIAL_ORIGIN | 2026-07-26 | `a89dd1de8c2469fb` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-10.md` | 7640 | 1485521 | G0_INITIAL_ORIGIN | 2026-07-26 | `836088d27bc5e5f1` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-11.md` | 8318 | 2993440 | G0_INITIAL_ORIGIN | 2026-07-27 | `3dbf55f634213c89` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-12.md` | 6414 | 1008006 | G0_INITIAL_ORIGIN | 2026-07-25 | `597c26f3943c0a5f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-13.md` | 6842 | 1517860 | G0_INITIAL_ORIGIN | 2026-07-25 | `bdbb56b8ac62bb58` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-14.md` | 6819 | 1001585 | G0_INITIAL_ORIGIN | 2026-07-25 | `b7410c19b7748ddd` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-15.md` | 7288 | 1601695 | G0_INITIAL_ORIGIN | 2026-07-25 | `7c69cfcf94de13ac` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-16.md` | 8563 | 1672195 | G0_INITIAL_ORIGIN | 2026-07-25 | `c1fc00918ceaaf93` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-17.md` | 12583 | 1986020 | G0_INITIAL_ORIGIN | 2026-07-25 | `fe1eb6c65134b70d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-18.md` | 3804 | 2237807 | G0_INITIAL_ORIGIN | 2026-07-25 | `fb162bca9d42e347` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-19.md` | 10482 | 2094817 | G0_INITIAL_ORIGIN | 2026-07-25 | `bc70602a52e482fa` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-20.md` | 9449 | 1719079 | G0_INITIAL_ORIGIN | 2026-07-27 | `9ca8a633dc85d803` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-21.md` | 8888 | 2495182 | G0_INITIAL_ORIGIN | 2026-07-27 | `da5470e6b2bf0d8e` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-22.md` | 7235 | 1824079 | G0_INITIAL_ORIGIN | 2026-07-27 | `00e1a2ef2b72042d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-23.md` | 9028 | 1541617 | G0_INITIAL_ORIGIN | 2026-07-27 | `d2b650e789d13e6c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-24.md` | 13380 | 1150514 | G0_INITIAL_ORIGIN | 2026-07-27 | `f36aa02b4844383c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-25.md` | 5340 | 1974103 | G0_INITIAL_ORIGIN | 2026-07-27 | `ea6abd0a12bbb6ad` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-26.md` | 7985 | 1827160 | G0_INITIAL_ORIGIN | 2026-07-27 | `3955892a430e2a09` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-27.md` | 30827 | 2643563 | G0_INITIAL_ORIGIN | 2026-07-27 | `a5239bc362ea6c3d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-28.md` | 7038 | 1692352 | G0_INITIAL_ORIGIN | 2026-07-25 | `dd9dd3e5dbff83c7` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-29.md` | 5485 | 2045901 | G0_INITIAL_ORIGIN | 2026-07-25 | `a365882dabcf087c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-30.md` | 6055 | 1404090 | G0_INITIAL_ORIGIN | 2026-07-25 | `ec76614acc3846d8` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-31.md` | 9917 | 1242597 | G0_INITIAL_ORIGIN | 2026-07-25 | `7f19ee004dab6544` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-32.md` | 4990 | 1385010 | G0_INITIAL_ORIGIN | 2026-07-25 | `a3de1f6ea5815efd` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-33.md` | 4616 | 1524629 | G0_INITIAL_ORIGIN | 2026-07-25 | `d30aee2deafa848b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-34.md` | 18323 | 2014589 | G0_INITIAL_ORIGIN | 2026-07-25 | `0b2db43359f56d9b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-35.md` | 5042 | 1256311 | G0_INITIAL_ORIGIN | 2026-07-25 | `6500853e1273c15a` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-36.md` | 4554 | 1669976 | G0_INITIAL_ORIGIN | 2026-07-25 | `ca696bba0b3e91a8` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-37.md` | 7328 | 959431 | G0_INITIAL_ORIGIN | 2026-07-25 | `30f669626a902f8f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-38.md` | 4703 | 1520273 | G0_INITIAL_ORIGIN | 2026-07-25 | `9d1379139d8725de` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-39.md` | 5390 | 1571716 | G0_INITIAL_ORIGIN | 2026-07-25 | `3c57167813aee005` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-40.md` | 2949 | 1267084 | G0_INITIAL_ORIGIN | 2026-07-25 | `943b7ca9a7a4ad40` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md` | 1838 | 143767 | G0_INITIAL_ORIGIN | 2026-08-01 | `52ca153d113673a2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md` | 679 | 23642 | G0_INITIAL_ORIGIN | 2026-06-07 | `076fcbf4e856f798` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md` | 717 | 21502 | G0_INITIAL_ORIGIN | 2026-07-01 | `629c2e6c8e7102ef` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md` | 539 | 12878 | G0_INITIAL_ORIGIN | 2026-08-01 | `c223934bd0023094` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-4_Spartoi 產品架構與命名重新鑑定報告.md` | 696 | 20177 | G0_INITIAL_ORIGIN | 2026-07-15 | `1439c6073dce4c61` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md` | 237 | 5717 | G0_INITIAL_ORIGIN | 2026-08-01 | `03b6a8977cdbd232` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/AI_AGENT_SPEC_HG-KSEOS_SDLC_PRW_HLPE_to_SQS-THC_整合收斂方案_2026-08-02_r2.md` | 3356 | 202796 | G0_INITIAL_ORIGIN | 2026-08-02 | `a5c345a500bf9e17` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/AI_AGENT_SPEC → SQS-THC Agent Engineering Stack 快速落地方案.md` | 653 | 22853 | G0_INITIAL_ORIGIN | 2026-08-01 | `39b96807f15b2cfa` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/HG-KSEOS／SDLC_PRW_HLPE → SQS-THC 導入工程鑑定.md` | 684 | 22988 | G0_INITIAL_ORIGIN | 2026-08-01 | `e07ba215ac506f76` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/SQS-THC Agent Engineering 三方案整合收斂鑑定.md` | 609 | 25745 | G0_INITIAL_ORIGIN | 2026-07-15 | `d76fb8c73476b721` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AQT_v3.0_XQXS_Taleb_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 1747 | 140844 | G0_INITIAL_ORIGIN | 2026-08-02 | `fded431a7fc8602d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes_AGENT_SPEC_HG-KSEOS_SDLC_PRW_HLPE_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 2287 | 219021 | G0_INITIAL_ORIGIN | 2026-08-02 | `17ad0c6ec9fcf1e0` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/SQS-THC_x_Hermes_x_Spartoi_v2_x_SP-TS_整合收斂方案_2026-08-02_r2.md` | 4752 | 242515 | G0_INITIAL_ORIGIN | 2026-08-02 | `bd8a844e6d9a28f2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/Hermes Agent OS → SQS-THC 分析、抽取與整合實作方案.md` | 727 | 32278 | G0_INITIAL_ORIGIN | 2026-08-01 | `29cf8d32ed2cef91` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/SP-TS-00～SP-TS-10 → SQS-THC 導入鑑定與實作方案.md` | 818 | 25746 | G0_INITIAL_ORIGIN | 2026-07-15 | `a72b6ef63ec1e363` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/SQS-THC 三方案整合收斂與 Hermes 優先策略鑑定報告.md` | 755 | 27441 | G0_INITIAL_ORIGIN | 2026-07-15 | `b96405c7c5c60b77` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/Spartoi v2.0 → SQS-THC 分析、抽取與整合實作方案.md` | 1064 | 36690 | G0_INITIAL_ORIGIN | 2026-08-01 | `020eae83404ac3d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md` | 2836 | 190332 | G0_INITIAL_ORIGIN | 2026-08-02 | `81188c292959d8c4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Spartoi_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 3116 | 434501 | G0_INITIAL_ORIGIN | 2026-08-02 | `9826d36308c9e6a9` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/SQS-THC_XQXS_AQT_Taleb_整合收斂方案_2026-08-02_r2.md` | 1686 | 94166 | G0_INITIAL_ORIGIN | 2026-08-02 | `ed25c04fe3d5572a` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × AQT v3.0 功能抽取與開發整合方案.md` | 31 | 2460 | G0_INITIAL_ORIGIN | 2026-08-01 | `f051b15424a93300` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × XQ／XS × AQT 收斂工程鑑定.md` | 610 | 20846 | G0_INITIAL_ORIGIN | 2026-07-15 | `f5c96c6f9f497dad` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × XQ／XS 整合施工方案.md` | 533 | 22657 | G0_INITIAL_ORIGIN | 2026-08-01 | `458f482893bb3bd4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × 塔勒布思想二次整合方案.md` | 601 | 20429 | G0_INITIAL_ORIGIN | 2026-08-01 | `94def01cf029e5bd` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md` | 591 | 25615 | G0_INITIAL_ORIGIN | 2026-08-02 | `b9157d1cafa393d1` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md` | 548 | 20810 | G0_INITIAL_ORIGIN | 2026-08-02 | `cb123dfadb4edf6d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md` | 775 | 27373 | G0_INITIAL_ORIGIN | 2026-07-15 | `36deb3702a937860` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/HC-Spartoi-AgentOS_藍圖_r2.md` | 2459 | 131922 | G0_INITIAL_ORIGIN | 2026-07-30 | `5d3570798f736b9b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-1_《TW-ICT_FSDT-Stack vs Spartoi》金融工程架構交叉鑑定報告.md` | 1023 | 29290 | G0_INITIAL_ORIGIN | 2026-07-29 | `bdbf5185a907e329` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-2_《TW-ICT_FSDT-Stack 優先、Spartoi 後置整合》最佳開發順序鑑定報告.md` | 825 | 22294 | G0_INITIAL_ORIGIN | 2026-07-30 | `a90a460aa89872e8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-3_《HG-Spartoi AgentOS》架構與工具鏈工程鑑定報告.md` | 914 | 29279 | G0_INITIAL_ORIGIN | 2026-07-15 | `260e7a8aaf8b8c96` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-4_修正後的 HG-Spartoi 定義.md` | 280 | 7696 | G0_INITIAL_ORIGIN | 2026-07-30 | `d1ffbc21b443df22` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-5_《HG-Spartoi 是否等同金融工程版 Cursor》工程鑑定報告.md` | 864 | 22803 | G0_INITIAL_ORIGIN | 2026-07-01 | `43b40f97bcfab8dd` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-6_《Hermes Desktop＋Codex Worker＋XQ／XS 金融終端》工程鑑定報告.md` | 793 | 21209 | G0_INITIAL_ORIGIN | 2026-07-01 | `587136a2b494480d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md` | 2136 | 70590 | G0_INITIAL_ORIGIN | 2026-06-07 | `bf289c4c1897b86c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-11_AgentOS 架構基底.md` | 257 | 13017 | G0_INITIAL_ORIGIN | 2026-06-04 | `eb0527df9473e01f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-1_連動XQ全球贏家.md` | 518 | 24197 | G0_INITIAL_ORIGIN | 2026-06-02 | `baafeb0bef7ad051` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-2_AgentOS Kernel Lite.md` | 474 | 19215 | G0_INITIAL_ORIGIN | 2026-06-03 | `e120fcccbf2a6b50` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-3_現成 runtime.md` | 493 | 22271 | G0_INITIAL_ORIGIN | 2026-06-03 | `b4e7ba7a4b59b440` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-4_導入外部熱門且新的 AI 量化交易工具  agentic quant runtimes.md` | 511 | 24731 | G0_INITIAL_ORIGIN | 2026-06-03 | `6704d879599fb868` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-5_外部工具策略.md` | 409 | 19025 | G0_INITIAL_ORIGIN | 2026-06-04 | `75913108ba03b29c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-6_External Quant Data  Factor  Database Tool Tier.md` | 438 | 20306 | G0_INITIAL_ORIGIN | 2026-06-04 | `4d362c6633cdc021` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-7_台股當沖 AI 量化工具.md` | 429 | 16919 | G0_INITIAL_ORIGIN | 2026-06-04 | `eb51dc9db696ec07` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-8_TW Day-Trading ICT Cold-Start Kernel.md` | 482 | 14798 | G0_INITIAL_ORIGIN | 2026-06-04 | `51af9cf7d6e349b2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-9_Spartoi TW Day-Trading AgentOS Kernel.md` | 466 | 15595 | G0_INITIAL_ORIGIN | 2026-06-04 | `f939cfaebc388ac3` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS_升級討論-10_外部 AI Quant OS.md` | 290 | 14011 | G0_INITIAL_ORIGIN | 2026-06-04 | `8d9fcf1aef29cbe7` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | 60029 | G0_INITIAL_ORIGIN | 2026-03-17 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/Spartoi_SEM8_vNext_重構升級藍圖_r2.md` | 1146 | 59386 | G0_INITIAL_ORIGIN | 2026-06-02 | `b43231c48764d33f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-1.md` | 330 | 31496 | G0_INITIAL_ORIGIN | 2026-06-02 | `38c2062e5a4a8154` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md` | 516 | 32707 | G0_INITIAL_ORIGIN | 2026-06-02 | `c45aba8d878be41f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-3.md` | 377 | 28989 | G0_INITIAL_ORIGIN | 2026-06-02 | `93179146a753678c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-4.md` | 334 | 23136 | G0_INITIAL_ORIGIN | 2026-06-02 | `42414f0693c2879d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-5.md` | 392 | 26660 | G0_INITIAL_ORIGIN | 2026-06-02 | `8cb267f56b5b44e4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-6.md` | 317 | 22902 | G0_INITIAL_ORIGIN | 2026-06-02 | `faaba3563d0c26db` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-7.md` | 359 | 29660 | G0_INITIAL_ORIGIN | 2026-06-02 | `d3770d0cb607e5ac` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級&7-child-PRW_總藍圖.md` | 2121 | 115421 | G0_INITIAL_ORIGIN | 2026-06-20 | `a1664f15544708ef` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-00.md` | 1759 | 218591 | G0_INITIAL_ORIGIN | 2026-06-20 | `cf7c393ea9fb739d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-01.md` | 3087 | 436046 | G0_INITIAL_ORIGIN | 2026-06-20 | `f9c1620afea5dcb8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-02.md` | 1483 | 174393 | G0_INITIAL_ORIGIN | 2026-06-20 | `ff15257269c9fffa` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-03.md` | 1462 | 148587 | G0_INITIAL_ORIGIN | 2026-06-20 | `3b93e448a2a6f62c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-04.md` | 1421 | 390240 | G0_INITIAL_ORIGIN | 2026-06-20 | `fd9d9874abbd637b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-05.md` | 1470 | 196924 | G0_INITIAL_ORIGIN | 2026-06-20 | `b095b64b49b82176` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-06.md` | 1223 | 227516 | G0_INITIAL_ORIGIN | 2026-06-20 | `84d44b7ac2e9cbd2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-07.md` | 1202 | 160369 | G0_INITIAL_ORIGIN | 2026-06-20 | `87592cae2e78909b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-08.md` | 1427 | 312616 | G0_INITIAL_ORIGIN | 2026-06-21 | `48683ba8332d9e2f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-09.md` | 1248 | 95785 | G0_INITIAL_ORIGIN | 2026-06-20 | `47c532dca4186233` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-10.md` | 1205 | 381741 | G0_INITIAL_ORIGIN | 2026-06-20 | `0ad7ea12816abbb5` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_External_Agent_AgentOS_Agentic_Software_Adapter_Catalog.md` | 594 | 45014 | G0_INITIAL_ORIGIN | 2026-06-20 | `493df794e0adc94f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_SRU_OROCHI_7ChildPRW_補強方案.md` | 2007 | 63273 | G0_INITIAL_ORIGIN | 2026-06-20 | `3b4c3c5e2d4e2a9d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-1.md` | 355 | 24109 | G0_INITIAL_ORIGIN | 2026-06-20 | `28ebdecf4ddd5083` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-2.md` | 425 | 18456 | G0_INITIAL_ORIGIN | 2026-06-20 | `d5435b656e1114e5` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-3.md` | 248 | 16070 | G0_INITIAL_ORIGIN | 2026-06-20 | `cf60dbacb9e777b0` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-4.md` | 320 | 18124 | G0_INITIAL_ORIGIN | 2026-06-20 | `2ce7d3c37da3c829` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/AUDIT_SQS-THC_P0-CIP-PACK_草案_v2026.08.06-draft-r1_實質草案級骨架全量審查報告_v2026.08.06-r1.md` | 588 | 61821 | G0_INITIAL_ORIGIN | 2026-08-06 | `60d9ef463d55ebba` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/AUDIT_TW-ICT_FSDT-Stack_P0-CIP-PACK_草案_v2026.08.06-draft-r1_實質草案級骨架全量審查報告_v2026.08.06-r1.md` | 860 | 45111 | G0_INITIAL_ORIGIN | 2026-08-06 | `906fe84b1fd16b08` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` | 15779 | 1417610 | G0_INITIAL_ORIGIN | 2026-08-06 | `0d7c38267632a23f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.06-r1.md` | 1205 | 111811 | G0_INITIAL_ORIGIN | 2026-08-06 | `48c46611a55f6715` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_全冊藍圖_v2026.08.06-r2.md` | 5650 | 783613 | G0_INITIAL_ORIGIN | 2026-08-06 | `3fe44302c317c872` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_專家角色職位與專精領域總表_v2026.08.06-r1.md` | 904 | 126014 | G0_INITIAL_ORIGIN | 2026-08-06 | `04a730b0aeb0961c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md` | 813 | 82287 | G0_INITIAL_ORIGIN | 2026-08-06 | `578464c5cee62354` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_指定整合_當基座_導入_壓製_使用的內外部工具_開源項目_方法論_工作流_架構_PROMPT_SKILLS_角色設計_v2026.08.06-r1.md` | 1186 | 162621 | G0_INITIAL_ORIGIN | 2026-08-06 | `ed4427921f36ca7d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_v2026.08.06-r1.md` | 1426 | 202131 | G0_INITIAL_ORIGIN | 2026-08-06 | `db524f8166e6a1bf` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md` | 2117 | 313032 | G0_INITIAL_ORIGIN | 2026-08-06 | `e8798008e5d12968` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md` | 842 | 73331 | G0_INITIAL_ORIGIN | 2026-08-06 | `84b8b7446a25c249` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_v2026.08.06-r1.md` | 905 | 85324 | G0_INITIAL_ORIGIN | 2026-08-06 | `a7a38badaeed8c77` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md` | 7975 | 1498614 | G0_INITIAL_ORIGIN | 2026-08-06 | `8a90e9299e34b1e7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_草案_v2026.08.06-draft-r2.md` | 14139 | 1134030 | G0_INITIAL_ORIGIN | 2026-08-06 | `b7d1211f9020d3c9` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.06-r1.md` | 1014 | 77990 | G0_INITIAL_ORIGIN | 2026-08-06 | `e3fa06871dcff698` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_全冊藍圖_v2026.08.06-r2.md` | 11344 | 1299355 | G0_INITIAL_ORIGIN | 2026-08-06 | `a0c261ebec82479b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_專家角色職位與專精領域總表_v2026.08.06-r1.md` | 690 | 83609 | G0_INITIAL_ORIGIN | 2026-08-06 | `0a965122bf0ba477` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md` | 724 | 86288 | G0_INITIAL_ORIGIN | 2026-08-06 | `7997366df6d8bdf2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_指定整合_基座_導入_壓製_工具開源方法工作流架構PromptSkills角色設計_v2026.08.06-r1.md` | 630 | 90504 | G0_INITIAL_ORIGIN | 2026-08-06 | `85f0bdba421536b9` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_v2026.08.06-r1.md` | 1768 | 150337 | G0_INITIAL_ORIGIN | 2026-08-06 | `07d8207d0aa187dc` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md` | 2450 | 248789 | G0_INITIAL_ORIGIN | 2026-08-06 | `f35064e90c818060` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md` | 775 | 50876 | G0_INITIAL_ORIGIN | 2026-08-06 | `b90c173d5a0a6cb6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_v2026.08.06-r1.md` | 1763 | 116685 | G0_INITIAL_ORIGIN | 2026-08-06 | `5a9d8d92ffb2bf31` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md` | 8653 | 1035818 | G0_INITIAL_ORIGIN | 2026-08-06 | `dc95237e57a4b2c3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_草案_v2026.08.06-draft-r2.md` | 17377 | 1529669 | G0_INITIAL_ORIGIN | 2026-08-06 | `1dc31f1417661ab2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` | 15779 | 1417610 | G0_INITIAL_ORIGIN | 2026-08-06 | `0d7c38267632a23f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/TW-ICT_FSDT-Stack_P0-CIP-PACK_v2026.08.06-rFINAL-r2.md` | 12987 | 1115929 | G0_INITIAL_ORIGIN | 2026-08-06 | `cd1b90d70fc2a161` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/SQS-THC_藍圖_2026-08-01_r2.md` | 1838 | 143767 | G0_INITIAL_ORIGIN | 2026-08-01 | `52ca153d113673a2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md` | 3768 | 181368 | G0_INITIAL_ORIGIN | 2026-07-29 | `8f42c2a37919a110` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | 1137135 | G0_INITIAL_ORIGIN | 2026-07-30 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_草案_v2026.08.09-draft-r1_實質草案級骨架全量審查報告_2026-08-09_r1.md` | 969 | 74445 | G0_INITIAL_ORIGIN | 2026-08-09 | `d604af8d336e8ce4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_全冊藍圖_2026-08-09_r2.md` | 13583 | 3963795 | G0_INITIAL_ORIGIN | 2026-08-09 | `cac03502a57678e4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md` | 1154 | 71473 | G0_INITIAL_ORIGIN | 2026-08-09 | `ef719b20756ac6bb` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_專家角色職位與專精領域總表_2026-08-09_r2.md` | 532 | 93000 | G0_INITIAL_ORIGIN | 2026-08-09 | `4fafe16dfdc5a906` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_必須實作驗收交付總規格_2026-08-09_r2.md` | 1421 | 305186 | G0_INITIAL_ORIGIN | 2026-08-09 | `9a43790eb5138fa2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_目標功能_SPEC_開源工具SKILLS安裝測試_驗收檢測交付_2026-08-09_r3.md` | 1930 | 347028 | G0_INITIAL_ORIGIN | 2026-08-09 | `d16b5f32a1715c69` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_總藍圖_2026-08-09_r2.md` | 13501 | 3595937 | G0_INITIAL_ORIGIN | 2026-08-09 | `487a183c653f467e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_草案_v2026.08.09-draft-r2.md` | 14642 | 4622434 | G0_INITIAL_ORIGIN | 2026-08-09 | `9346bd015713304c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/AUTHORITY_LEDGER.md` | 23 | 2185 | G0_INITIAL_ORIGIN | 2026-08-09 | `7fac390ea61e1201` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/DOC_GROUP_MAP.md` | 11 | 1178 | G0_INITIAL_ORIGIN | 2026-08-08 | `c6ba1a0f8bc1f1a7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/MASTER_INDEX.md` | 57 | 4094 | G0_INITIAL_ORIGIN | 2026-08-08 | `1380b19fd01db0ca` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/README.md` | 57 | 3998 | G0_INITIAL_ORIGIN | 2026-08-09 | `a2411110ad4b39ae` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/REQUIREMENT_TRACE_MATRIX.md` | 79 | 19052 | G0_INITIAL_ORIGIN | 2026-08-08 | `a6e803433281ff9c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/SOURCE_MANIFEST.md` | 255 | 22421 | G0_INITIAL_ORIGIN | 2026-08-04 | `fc3e87a1b24364a4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/agents/AGENTS_ARCHITECTURE.md` | 33 | 2148 | G0_INITIAL_ORIGIN | 2026-08-08 | `8e2a4c0c890890bd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/ANTI_HOMOGENIZATION_REPORT.md` | 48 | 1910 | G0_INITIAL_ORIGIN | 2026-08-08 | `64eb123f0b8ca309` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/AUDIT_REAUDIT_REPORT.md` | 52 | 2894 | G0_INITIAL_ORIGIN | 2026-08-09 | `dbec1f61283f6843` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/EVIDENCE_READBACK.md` | 47 | 1821 | G0_INITIAL_ORIGIN | 2026-08-08 | `e053c411967e400e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/PATCH_R2_REACCEPTANCE_REPORT.md` | 52 | 2894 | G0_INITIAL_ORIGIN | 2026-08-09 | `dbec1f61283f6843` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/R2_VALIDATION.json` | 64 | 1379 | G0_INITIAL_ORIGIN | 2026-08-09 | `439b8fde800a3c3e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/SOURCE_LOCATOR_VALIDATION.md` | 158 | 4210 | G0_INITIAL_ORIGIN | 2026-08-08 | `9be3d368bff9a375` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/TT_CR_RISK_REGISTER.md` | 19 | 2559 | G0_INITIAL_ORIGIN | 2026-08-08 | `5cccf66e1f7f7239` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/cases/WALKING_SKELETON.md` | 20 | 2328 | G0_INITIAL_ORIGIN | 2026-08-08 | `d56fb08f7433a92a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/cases/WORKED_CASES.md` | 955 | 420745 | G0_INITIAL_ORIGIN | 2026-08-08 | `1fcfd04f6eb6cb60` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/CROSS_REFERENCE_INDEX.md` | 8 | 530 | G0_INITIAL_ORIGIN | 2026-08-08 | `7e34586b70253c29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_CHECKSUMS.sha256` | 0 | 718 | G0_INITIAL_ORIGIN | 2026-08-08 | `8fb3f7938b95b0cc` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_MANIFEST.md` | 7 | 431 | G0_INITIAL_ORIGIN | 2026-08-08 | `b872eda219df41fd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_README.md` | 7 | 245 | G0_INITIAL_ORIGIN | 2026-08-08 | `8fd829e691c6cf3c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01_Authority_Product_Financial_Core.md` | 1224 | 323307 | G0_INITIAL_ORIGIN | 2026-08-09 | `a4dfee34bdae2c53` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/CROSS_REFERENCE_INDEX.md` | 8 | 533 | G0_INITIAL_ORIGIN | 2026-08-08 | `ee66209055621594` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_CHECKSUMS.sha256` | 0 | 933 | G0_INITIAL_ORIGIN | 2026-08-08 | `9af27006be8e1b81` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_MANIFEST.md` | 9 | 630 | G0_INITIAL_ORIGIN | 2026-08-08 | `1e6ea8cc8b4c384d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_README.md` | 7 | 245 | G0_INITIAL_ORIGIN | 2026-08-08 | `41be123efbc0994c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02_Taiwan_Data_Research_ICT_Risk.md` | 1871 | 472916 | G0_INITIAL_ORIGIN | 2026-08-09 | `db948e7c69f10bb7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/CROSS_REFERENCE_INDEX.md` | 8 | 528 | G0_INITIAL_ORIGIN | 2026-08-08 | `7bc0959cd2e5dede` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_CHECKSUMS.sha256` | 0 | 704 | G0_INITIAL_ORIGIN | 2026-08-08 | `441b43f266aa4808` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_MANIFEST.md` | 7 | 409 | G0_INITIAL_ORIGIN | 2026-08-08 | `6c870de76badca30` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_README.md` | 7 | 239 | G0_INITIAL_ORIGIN | 2026-08-08 | `b58f339ad60761aa` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03_RBWI_Execution_Agent_Harness.md` | 1252 | 336699 | G0_INITIAL_ORIGIN | 2026-08-09 | `7b9efaf9207cbfcd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/CROSS_REFERENCE_INDEX.md` | 8 | 525 | G0_INITIAL_ORIGIN | 2026-08-08 | `9408e92e344468a0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_CHECKSUMS.sha256` | 0 | 584 | G0_INITIAL_ORIGIN | 2026-08-08 | `192267f1f0452b98` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_MANIFEST.md` | 6 | 294 | G0_INITIAL_ORIGIN | 2026-08-08 | `1273b1c925861a01` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_README.md` | 7 | 235 | G0_INITIAL_ORIGIN | 2026-08-08 | `df6786de362f3574` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04_Quant_Validation_Model_Risk.md` | 440 | 88455 | G0_INITIAL_ORIGIN | 2026-08-09 | `1d9d256451e64f34` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/CROSS_REFERENCE_INDEX.md` | 8 | 526 | G0_INITIAL_ORIGIN | 2026-08-08 | `7adfe5fe4ab11d91` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_CHECKSUMS.sha256` | 0 | 581 | G0_INITIAL_ORIGIN | 2026-08-08 | `73867c32c6556ee6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_MANIFEST.md` | 6 | 292 | G0_INITIAL_ORIGIN | 2026-08-08 | `8c3b1193967a0ef7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_README.md` | 7 | 237 | G0_INITIAL_ORIGIN | 2026-08-08 | `1e1abb8af4948db0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05_Assurance_Knowledge_Recovery.md` | 435 | 85029 | G0_INITIAL_ORIGIN | 2026-08-09 | `a1e01f19ccb6de9a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/CROSS_REFERENCE_INDEX.md` | 8 | 523 | G0_INITIAL_ORIGIN | 2026-08-08 | `5171b5f9e4421512` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_CHECKSUMS.sha256` | 0 | 589 | G0_INITIAL_ORIGIN | 2026-08-08 | `497a097609053d29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_MANIFEST.md` | 6 | 297 | G0_INITIAL_ORIGIN | 2026-08-08 | `ccca29caebc4dea2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_README.md` | 7 | 231 | G0_INITIAL_ORIGIN | 2026-08-08 | `fa888413a92c70a0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06_Learning_Evidence_Release.md` | 464 | 105014 | G0_INITIAL_ORIGIN | 2026-08-09 | `46172deee832b42a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/CROSS_REFERENCE_INDEX.md` | 8 | 525 | G0_INITIAL_ORIGIN | 2026-08-08 | `889ee567f92e6db5` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_CHECKSUMS.sha256` | 0 | 479 | G0_INITIAL_ORIGIN | 2026-08-08 | `0b04e97aca252d24` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_MANIFEST.md` | 5 | 196 | G0_INITIAL_ORIGIN | 2026-08-08 | `2be88131501cb073` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_README.md` | 7 | 233 | G0_INITIAL_ORIGIN | 2026-08-08 | `81502d7bc2d9835d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07_Tool_Provider_PRW_Windows.md` | 402 | 103866 | G0_INITIAL_ORIGIN | 2026-08-09 | `111a5a03ea9dc89f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-00_PRODUCT_CONSTITUTION.md` | 440 | 116189 | G0_INITIAL_ORIGIN | 2026-08-09 | `b35ad18968099f3b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-01_INTENT_REQUIREMENT_FINANCIAL_CHANGE.md` | 209 | 46937 | G0_INITIAL_ORIGIN | 2026-08-09 | `fbe83a57e06af164` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-02_TW_RULES_RIGHTS_SECURITY.md` | 323 | 81337 | G0_INITIAL_ORIGIN | 2026-08-09 | `c59614e7921eb325` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-03_FINANCIAL_KERNEL_TYPED_INTERFACES.md` | 546 | 159276 | G0_INITIAL_ORIGIN | 2026-08-09 | `bb2dfc71ab89182a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-04_PIT_FIVE_CLOCKS_DATA.md` | 432 | 115116 | G0_INITIAL_ORIGIN | 2026-08-09 | `401a7f21e518b063` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-05_RESEARCH_REGIME_UNIVERSE_SCENARIO.md` | 546 | 147968 | G0_INITIAL_ORIGIN | 2026-08-09 | `d8699914a67b3eba` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-06_ICT_SMC_SETUP_DECISION_COMPILER.md` | 323 | 82935 | G0_INITIAL_ORIGIN | 2026-08-09 | `73e6e1fd77d2fcec` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-07_RISK_AUTH_SURVIVAL_TCA.md` | 204 | 44270 | G0_INITIAL_ORIGIN | 2026-08-09 | `ca1eef93d1d158c3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-08_RBWI_FAST_LOOP_HUMAN_GATE.md` | 207 | 43078 | G0_INITIAL_ORIGIN | 2026-08-09 | `7e9c53bb986f7cda` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-09_XQ_OMS_EMS_RECONCILIATION.md` | 437 | 124511 | G0_INITIAL_ORIGIN | 2026-08-09 | `6f571157516dec14` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-10_AGENTOS_HERMES_CODEX_HARNESS.md` | 578 | 168236 | G0_INITIAL_ORIGIN | 2026-08-09 | `91bde276b9e495b1` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-11_QUANT_RESEARCH_ML.md` | 209 | 43810 | G0_INITIAL_ORIGIN | 2026-08-09 | `99135739a48cad67` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-12_BACKTEST_VALIDATION_MODEL_RISK.md` | 209 | 43996 | G0_INITIAL_ORIGIN | 2026-08-09 | `25bdad0b7d090dc8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-13_SRE_INCIDENT_RECOVERY.md` | 204 | 43122 | G0_INITIAL_ORIGIN | 2026-08-09 | `c863340ddbee0650` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-14_RAG_SOURCECAPSULE_AIKD.md` | 209 | 41269 | G0_INITIAL_ORIGIN | 2026-08-09 | `7087f556810f5711` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-15_LEARNING_PROMOTION_ROLLBACK.md` | 204 | 45763 | G0_INITIAL_ORIGIN | 2026-08-09 | `3589c5195b429922` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-16_EVIDENCE_NRTV_RELEASE_CLAIM.md` | 237 | 58582 | G0_INITIAL_ORIGIN | 2026-08-09 | `13ead39b23005a4a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-17_TOOL_PROVIDER_CFSES_PRW_DELIVERY.md` | 387 | 103390 | G0_INITIAL_ORIGIN | 2026-08-09 | `67129fb3c15a18ff` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md` | 70 | 6482 | G0_INITIAL_ORIGIN | 2026-08-08 | `a1d50589ba15a169` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HITL_ACTION_TIER_MATRIX.md` | 33 | 3522 | G0_INITIAL_ORIGIN | 2026-08-09 | `c1cf3b04c8e40a29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/CURRENT_VERSION_DRIFT_REGISTER.md` | 43 | 6627 | G0_INITIAL_ORIGIN | 2026-03-04 | `f55f6847c5548e99` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/INSTALLATION_MATRIX.md` | 159 | 9806 | G0_INITIAL_ORIGIN | 2026-08-08 | `6dc98882b74abe84` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/WINDOWS_EXECUTABLE_RECIPES.md` | 1 | 6893 | G0_INITIAL_ORIGIN | 2026-08-08 | `ef2d33279eb2ac42` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/provenance/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_FINAL_PACK_DOC00-DOC17_實質完整定案版正文全量審查報告_2026-08-09_r1.md` | 730 | 45423 | G0_INITIAL_ORIGIN | 2026-08-09 | `5dba3fa61f33ed79` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/rbwi/RBWI_PHASES_WAVES.md` | 51 | 8421 | G0_INITIAL_ORIGIN | 2026-08-08 | `db4b0e2a83c9ad95` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ACCEPTANCE_CARDS.md` | 48 | 11262 | G0_INITIAL_ORIGIN | 2026-08-08 | `36fb8459cf701226` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ARCH_WF_PS_REGISTRY.md` | 850 | 60448 | G0_INITIAL_ORIGIN | 2026-08-08 | `04598aa98b5ba29a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/BROWNFIELD_MIGRATION_LEDGER.md` | 17 | 3490 | G0_INITIAL_ORIGIN | 2026-08-08 | `8be95939753802d6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/CONTROL_ARTIFACT_REGISTRY.md` | 266 | 21302 | G0_INITIAL_ORIGIN | 2026-08-08 | `3cd79f34c966a1b1` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/CONTROL_REGISTRY_INDEX.md` | 19 | 3853 | G0_INITIAL_ORIGIN | 2026-08-08 | `6e600ac0bf2308d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/DELIVERABLE_LEDGER.md` | 274 | 24528 | G0_INITIAL_ORIGIN | 2026-08-08 | `41ac4bb9767a9389` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/FINANCIALIZED_CARRIER_MATRIX.md` | 25 | 4966 | G0_INITIAL_ORIGIN | 2026-08-08 | `73d04007377e95d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/LEDGER_REGISTRY.md` | 402 | 47511 | G0_INITIAL_ORIGIN | 2026-08-08 | `fc55c3ca561fecb7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/NAMED_DONOR_PROJECTION.md` | 18 | 1268 | G0_INITIAL_ORIGIN | 2026-08-08 | `fcf1272830c5dce4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ROLE_REGISTRY.md` | 216 | 112748 | G0_INITIAL_ORIGIN | 2026-08-08 | `126aa7112f535b2e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/SKILL_REGISTRY.md` | 278 | 21168 | G0_INITIAL_ORIGIN | 2026-08-08 | `cee8ca3ec7842a9a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/SPEC_REGISTRY.md` | 442 | 54475 | G0_INITIAL_ORIGIN | 2026-08-08 | `0f9a48e16c16a1d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TEST_REGISTRY.md` | 252 | 25283 | G0_INITIAL_ORIGIN | 2026-08-08 | `5dc69b39fe1ab59d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TOOL_REGISTRY.md` | 546 | 212028 | G0_INITIAL_ORIGIN | 2026-07-28 | `b852246fe2bf7f1d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TW_V3_REGISTRY.md` | 381 | 428717 | G0_INITIAL_ORIGIN | 2026-08-08 | `beb0f08d5dcfba83` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/WP_REGISTRY.md` | 630 | 64713 | G0_INITIAL_ORIGIN | 2026-08-08 | `074ddcd51c8793ce` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/XQ_DENOMINATOR_REGISTER.md` | 3417 | 1676809 | G0_INITIAL_ORIGIN | 2026-08-08 | `4d1bdb5505610929` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/CHECKSUMS.sha256` | 0 | 9918 | G0_INITIAL_ORIGIN | 2026-08-08 | `88e0a251a543024e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/PACKAGE_MANIFEST.json` | 594 | 19762 | G0_INITIAL_ORIGIN | 2026-08-09 | `7f83c947d3b3fe7b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/PACKAGE_READBACK.md` | 16 | 1388 | G0_INITIAL_ORIGIN | 2026-08-09 | `49ffc39d3407f9f2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/RELEASE_MANIFEST.md` | 24 | 1685 | G0_INITIAL_ORIGIN | 2026-08-09 | `e64abe0340a36937` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_草案_v2026.08.08-r1_實質草案級骨架全量審查報告_2026-08-09_r1.md` | 599 | 37420 | G0_INITIAL_ORIGIN | 2026-08-08 | `34ea67f1a710c271` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_不可降級不可壓平成小節或附錄的一級章節_r2_2026-08-08.md` | 2807 | 227915 | G0_INITIAL_ORIGIN | 2026-08-08 | `ca379dc86f219487` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_主體主軸核心角度_r2_2026-08-08.md` | 1924 | 85179 | G0_INITIAL_ORIGIN | 2026-08-08 | `5069a36a8f7c4b4e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_全冊藍圖_v2026.08.08-r2.md` | 4564 | 1012298 | G0_INITIAL_ORIGIN | 2026-08-08 | `18c5bdea50334c40` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_專家角色職位與專精領域總表_2026-08-08.md` | 605 | 98756 | G0_INITIAL_ORIGIN | 2026-08-08 | `3c6be28c85d20f5b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md` | 1752 | 124203 | G0_INITIAL_ORIGIN | 2026-08-08 | `d718b4fd7bcfbb05` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_指定整合當基座導入壓製使用的內外部工具開源項目方法論工作流架構PROMPT_SKILLS角色設計_r2_2026-08-08.md` | 1580 | 146686 | G0_INITIAL_ORIGIN | 2026-08-08 | `0230eaac37ca99f3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_整合校正10問_2026-08-08.md` | 1066 | 88513 | G0_INITIAL_ORIGIN | 2026-08-08 | `6fce887517eafe84` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_整合校正10問_回答_2026-08-08.md` | 1445 | 115554 | G0_INITIAL_ORIGIN | 2026-08-08 | `664af06ced15b2a3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2_2026-08-08.md` | 1809 | 136910 | G0_INITIAL_ORIGIN | 2026-08-08 | `b7382622f67cbb75` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_總藍圖_v2026.08.08-r2.md` | 4986 | 544086 | G0_INITIAL_ORIGIN | 2026-08-08 | `9d5d11f6b2f000c0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_草案_v2026.08.09-r2.md` | 8785 | 1257094 | G0_INITIAL_ORIGIN | 2026-08-09 | `734c4d429007cc5e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/TW-ICT FSDT Stack：OpenSpec／GStack／Matt Pocock Skills「Coding SPEC → Financial SPEC」承接完整性鑑定報告.md` | 1239 | 33495 | G0_INITIAL_ORIGIN | 2026-07-29 | `cdd76bdea42c5b32` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md` | 5030 | 1126406 | G0_INITIAL_ORIGIN | 2026-08-09 | `322161904817f21e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G02_工程契約工具技術供體與施工登錄.md` | 7060 | 2231142 | G0_INITIAL_ORIGIN | 2026-08-09 | `67acf69a05830b00` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G03_追溯驗收移交與Readback.md` | 374 | 112525 | G0_INITIAL_ORIGIN | 2026-08-09 | `3f1d00cf5f150728` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.08-r1.md` | 1745 | 117786 | G0_INITIAL_ORIGIN | 2026-08-08 | `6e57a07a25fde4e6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_主體_主軸_核心_角度_v2026.08.07-r1.md` | 1281 | 46931 | G0_INITIAL_ORIGIN | 2026-08-07 | `cafa063eee4b08a8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_專家角色職位與專精領域總表_v2026.08.07-r1.md` | 1012 | 157620 | G0_INITIAL_ORIGIN | 2026-08-07 | `b3430cd5967f1670` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.07-r1.md` | 1214 | 102863 | G0_INITIAL_ORIGIN | 2026-08-07 | `4c9e93891026a71c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_指定整合_當基座_導入_壓製_使用的內外部工具_開源項目_方法論_工作流_架構_PROMPT_SKILLS_角色設計_v2026.08.07-r1.md` | 1029 | 102030 | G0_INITIAL_ORIGIN | 2026-08-07 | `c4fdb6a8c70f0976` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_DELIVER_v2026.08.07-r1.md` | 890 | 102218 | G0_INITIAL_ORIGIN | 2026-08-07 | `46591b26fbbe63db` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/HG-KSEOS_實作前開發文檔包_v2026.08.06-r2.md` | 10395 | 2311551 | G0_INITIAL_ORIGIN | 2026-08-06 | `7e287444c9911297` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/Spartoi_總系統級_SP-TS - 捷徑.lnk` | 0 | 2216 | G0_INITIAL_ORIGIN | 2026-08-07 | `9f136c8832438942` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/XQ／XS_專業技術文檔 - 捷徑.lnk` | 0 | 1498 | G0_INITIAL_ORIGIN | 2026-08-07 | `64f18372a518f34a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/TW-ICT_FSDT-Stack實作前開發文檔 - 捷徑.lnk` | 0 | 1298 | G0_INITIAL_ORIGIN | 2026-08-08 | `17d2b9cbc3407362` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_專家角色職位與專精領域總表_2026-08-09_r2.md` | 532 | 93000 | G0_INITIAL_ORIGIN | 2026-08-09 | `4fafe16dfdc5a906` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-1_ICT & SMC 台股當沖 Agent System.md` | 1939 | 42942 | G0_INITIAL_ORIGIN | 2026-08-24 | `ed64044861cccc35` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-2_Authority、RBWI Replacement 與 OpenSpec／Spec Kit／gstack／Superpowers／mattpocock-skills.md` | 1410 | 31055 | G0_INITIAL_ORIGIN | 2026-07-30 | `d4b552052087cca5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-3_TW-ICT v3.0 上位知識架構、RBWI r2 Legacy 覆蓋度與外部新技術生命週期鑑定報告.md` | 1204 | 25826 | G0_INITIAL_ORIGIN | 2026-08-24 | `05820c6b1ec9810f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md` | 555 | 10032 | G0_INITIAL_ORIGIN | 2026-08-24 | `05c779f594c03a88` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md` | 1619 | 34340 | G0_INITIAL_ORIGIN | 2026-08-10 | `f32f46d746454664` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_五套 Fullbook 融合為 ICT-First 台股當沖執行體系暨 TW-ICT RBWI vNext 重構鑑定報告.md` | 2100 | 39628 | G0_INITIAL_ORIGIN | 2026-08-24 | `83b7d4a255554732` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md` | 1259 | 24604 | G0_INITIAL_ORIGIN | 2026-08-24 | `426052081640e032` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md` | 3768 | 181368 | G0_INITIAL_ORIGIN | 2026-07-29 | `8f42c2a37919a110` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | 1137135 | G0_INITIAL_ORIGIN | 2026-07-30 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-1_TW-ICT Financial-Spec-Driven Trading Stack 整合鑑定與落地方案.md` | 603 | 23125 | G0_INITIAL_ORIGIN | 2026-07-15 | `800622b2aed75fce` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-2_新增 P0 架構規則.md` | 463 | 12960 | G0_INITIAL_ORIGIN | 2026-07-29 | `2ec97a2b32281fd6` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-3_《TW-ICT Financial-Spec-Driven Trading Stack》全量整合鑑定報告.md` | 726 | 23835 | G0_INITIAL_ORIGIN | 2026-07-29 | `c143393d4bf8ff23` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-4_《Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0》對齊 TW-ICT v3.0 全量鑑定與升級報告.md` | 1042 | 31907 | G0_INITIAL_ORIGIN | 2026-07-15 | `7107c75c59f39832` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-5_《TW-ICT Financial-Spec-Driven Trading Stack》產品級定位、同級性與架構規模鑑定報告.md` | 861 | 24463 | G0_INITIAL_ORIGIN | 2026-07-15 | `b2e86d56cb8bea65` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-6_《TW-ICT Financial-Spec-Driven Trading Stack》工具級工程現實、核心載體與底層整合鑑定報告.md` | 974 | 28339 | G0_INITIAL_ORIGIN | 2026-07-29 | `10ecaeb9cdaa54e3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-7_薄契約主幹＋功能原子化模組＋現成工具 Adapter.md` | 401 | 12985 | G0_INITIAL_ORIGIN | 2026-07-29 | `52b5b8cefa0bca14` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-8_《TW-ICT Financial-Spec-Driven Trading Stack》導入塔勒布思想與 AQT v3.0 的時機、深度及邊界鑑定報告.md` | 676 | 20171 | G0_INITIAL_ORIGIN | 2026-07-15 | `659b32f648243aa3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/Spartoi_Financial-Spec-Driven_Trading_Stack_藍圖_r2.md` | 2681 | 189097 | G0_INITIAL_ORIGIN | 2026-07-29 | `2b926b1ca92b5c75` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-10_Spartoi 最佳金融工程方案重構與 2026 量化工具選型報告.md` | 1125 | 26607 | G0_INITIAL_ORIGIN | 2026-07-15 | `2318a47a841bc95d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-11_Spartoi Trading SPEC Stack 回補與金融工程整合修正版.md` | 878 | 24548 | G0_INITIAL_ORIGIN | 2026-07-15 | `68299bdc2d22795f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-1_「Spartoi SPEC STACK」主線.md` | 743 | 24489 | G0_INITIAL_ORIGIN | 2026-07-01 | `7036f3030eab908a` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-2_Spartoi AQT Quant Assurance Pack.md` | 504 | 14109 | G0_INITIAL_ORIGIN | 2026-07-29 | `12dafa2841544a42` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-3_Spartoi STACK 前置整合必要性與最佳開發路徑評估報告.md` | 880 | 24771 | G0_INITIAL_ORIGIN | 2026-07-01 | `ee1ebeddede6f1ef` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-4_Spartoi 多層內外架構整合鑑定與修正版總體設計.md` | 932 | 28952 | G0_INITIAL_ORIGIN | 2026-07-01 | `7ee4421e4224bdf4` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-5_Spartoi-MARCA 與 Spartoi-AgentOS／7-child-PRW 架構重疊、衝突及互補性鑑定報告.md` | 938 | 23679 | G0_INITIAL_ORIGIN | 2026-06-07 | `16ed2bc979899b35` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-6_OpenSpec／GStack、Harness Engineering 與「每日微型交易軟體」模型再鑑定.md` | 1021 | 26969 | G0_INITIAL_ORIGIN | 2026-07-15 | `db39fe54f45d635b` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-7_OpenSpec／GStack 與 Qlib／RD-Agent 路徑再評估暨 Spartoi 最佳金融工程方案.md` | 925 | 22056 | G0_INITIAL_ORIGIN | 2026-07-15 | `b614b6d90ce61e0d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-8_Spartoi STACK 命名、OpenSpec／GStack 交易化移植與產業採用分析報告.md` | 878 | 24530 | G0_INITIAL_ORIGIN | 2026-07-15 | `20bdf442494bd712` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-9_Spartoi 每日 RUNBOOK／WI 與 Playbook 定位修正報告.md` | 867 | 18792 | G0_INITIAL_ORIGIN | 2026-07-01 | `b1da2fdf1c2eaeb9` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | 60029 | G0_INITIAL_ORIGIN | 2026-03-17 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/SEM8／SEM³ 對 TW-ICT FSDT Stack r2／RBWI v3 r2 的再鑑定報告.md` | 750 | 19693 | G0_INITIAL_ORIGIN | 2026-07-29 | `5f71fc13107647f5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/ΣHybrid — SEM³ Gate & Fidelity Upgrade Blueprint · v1.0.0.txt` | 516 | 25139 | G0_INITIAL_ORIGIN | 2025-10-31 | `695bc3ef687bd429` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/CA-CORPUS_MC4 r4 _ WP r4_SEM8修補_重構升級藍圖筆記-5.md` | 315 | 14815 | G0_INITIAL_ORIGIN | 2026-03-21 | `8bf6363a7edbf5b2` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/DOC-0001_SEM8-ICT-TW_升級patch規格藍圖_v2026.03.18-r2.md` | 695 | 45732 | G0_INITIAL_ORIGIN | 2026-03-18 | `7b0b068d2a62229d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖.md` | 783 | 41578 | G0_INITIAL_ORIGIN | 2026-03-16 | `5f91e518eb535cb5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.1.0-r2.md` | 719 | 40720 | G0_INITIAL_ORIGIN | 2026-03-16 | `61dfccd21be36852` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.2.0-r1.md` | 847 | 58381 | G0_INITIAL_ORIGIN | 2026-03-17 | `2b3adfe3ec2d2290` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8_藍圖.md` | 822 | 38434 | G0_INITIAL_ORIGIN | 2026-03-16 | `22cf529bb1dcee1d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM³/TriRAG_SEG 升級藍圖_v1.1.1.txt` | 385 | 18251 | G0_INITIAL_ORIGIN | 2025-10-31 | `457d2b2d3efd9d52` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM³/TriRAG_語意還原度（Semantic Faithfulness）升級方案.txt` | 352 | 20654 | G0_INITIAL_ORIGIN | 2025-10-31 | `0304a49593e0b6c1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md` | 263 | 14079 | G0_INITIAL_ORIGIN | 2026-03-16 | `a8500d954ef8edfd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-2.md` | 134 | 12638 | G0_INITIAL_ORIGIN | 2026-03-16 | `dbf78a6906e2530f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-3.md` | 309 | 17564 | G0_INITIAL_ORIGIN | 2026-03-16 | `3f09fdf504b887e5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-4.md` | 240 | 12939 | G0_INITIAL_ORIGIN | 2026-03-16 | `88fc307f6c04bc03` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-5.md` | 200 | 15405 | G0_INITIAL_ORIGIN | 2026-03-16 | `8221a5d6e8232731` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-6.md` | 221 | 11896 | G0_INITIAL_ORIGIN | 2018-06-14 | `ed8ad064bf57ac0e` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-7.md` | 192 | 13709 | G0_INITIAL_ORIGIN | 2026-03-16 | `097cfbaf09849b25` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-8.md` | 151 | 18024 | G0_INITIAL_ORIGIN | 2026-03-16 | `37e7a2561b4caa4c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-9.md` | 227 | 13571 | G0_INITIAL_ORIGIN | 2026-03-16 | `a3cbb49be8788cdd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | 60029 | G0_INITIAL_ORIGIN | 2026-03-17 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8／SEM³ 對 TW-ICT FSDT Stack r2／RBWI v3 r2 的再鑑定報告.md` | 750 | 19693 | G0_INITIAL_ORIGIN | 2026-07-29 | `5f71fc13107647f5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/ΣHybrid — SEM³ Gate & Fidelity Upgrade Blueprint · v1.0.0.txt` | 516 | 25139 | G0_INITIAL_ORIGIN | 2025-10-31 | `695bc3ef687bd429` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/CA-CORPUS_MC4 r4 _ WP r4_SEM8修補_重構升級藍圖筆記-5.md` | 315 | 14815 | G0_INITIAL_ORIGIN | 2026-03-21 | `8bf6363a7edbf5b2` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/DOC-0001_SEM8-ICT-TW_升級patch規格藍圖_v2026.03.18-r2.md` | 695 | 45732 | G0_INITIAL_ORIGIN | 2026-03-18 | `7b0b068d2a62229d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖.md` | 783 | 41578 | G0_INITIAL_ORIGIN | 2026-03-16 | `5f91e518eb535cb5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.1.0-r2.md` | 719 | 40720 | G0_INITIAL_ORIGIN | 2026-03-16 | `61dfccd21be36852` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.2.0-r1.md` | 847 | 58381 | G0_INITIAL_ORIGIN | 2026-03-17 | `2b3adfe3ec2d2290` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8_藍圖.md` | 822 | 38434 | G0_INITIAL_ORIGIN | 2026-03-16 | `22cf529bb1dcee1d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM³/TriRAG_SEG 升級藍圖_v1.1.1.txt` | 385 | 18251 | G0_INITIAL_ORIGIN | 2025-10-31 | `457d2b2d3efd9d52` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM³/TriRAG_語意還原度（Semantic Faithfulness）升級方案.txt` | 352 | 20654 | G0_INITIAL_ORIGIN | 2025-10-31 | `0304a49593e0b6c1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md` | 263 | 14079 | G0_INITIAL_ORIGIN | 2026-03-16 | `a8500d954ef8edfd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-2.md` | 134 | 12638 | G0_INITIAL_ORIGIN | 2026-03-16 | `dbf78a6906e2530f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-3.md` | 309 | 17564 | G0_INITIAL_ORIGIN | 2026-03-16 | `3f09fdf504b887e5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-4.md` | 240 | 12939 | G0_INITIAL_ORIGIN | 2026-03-16 | `88fc307f6c04bc03` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-5.md` | 200 | 15405 | G0_INITIAL_ORIGIN | 2026-03-16 | `8221a5d6e8232731` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-6.md` | 221 | 11896 | G0_INITIAL_ORIGIN | 2018-06-14 | `ed8ad064bf57ac0e` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-7.md` | 192 | 13709 | G0_INITIAL_ORIGIN | 2026-03-16 | `097cfbaf09849b25` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-8.md` | 151 | 18024 | G0_INITIAL_ORIGIN | 2026-03-16 | `37e7a2561b4caa4c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-9.md` | 227 | 13571 | G0_INITIAL_ORIGIN | 2026-03-16 | `a3cbb49be8788cdd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md` | 2136 | 70590 | G0_INITIAL_ORIGIN | 2026-06-07 | `bf289c4c1897b86c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi_總系統級&7-child-PRW_總藍圖.md` | 2121 | 115421 | G0_INITIAL_ORIGIN | 2026-06-20 | `a1664f15544708ef` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/ICT台股當沖流程_0執行手冊_v1.7.0+.md` | 588 | 53597 | G0_INITIAL_ORIGIN | 2025-10-22 | `d0685fb8dec5e4e1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/ICT股票分析總表_v1.2.1.md` | 406 | 24254 | G0_INITIAL_ORIGIN | 2025-10-16 | `6f7885357ded07d8` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/Spartoi｜P1_台股當沖隔日沖流程_執行手冊_v2.1.0.md` | 2495 | 97907 | G0_INITIAL_ORIGIN | 2025-12-28 | `81bf79e7069337c3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/Spartoi｜台股當沖隔日沖_RUNBOOK&WI_v2.0.0.md` | 4436 | 140070 | G0_INITIAL_ORIGIN | 2026-01-12 | `c97a73686df8f10c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | 1137135 | G0_INITIAL_ORIGIN | 2026-07-30 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/TW-ICT_RUNBOOK&WI_v3.0.0_重構升級藍圖_r2.md` | 3109 | 183714 | G0_INITIAL_ORIGIN | 2026-07-30 | `7409282b595ddc47` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/討論&原意/《Spartoi RUNBOOK／WI v2.0.0》週日工作流、劇本、股池與偏見對齊 TW-ICT v3.0 第二次深度鑑定報告.md` | 1179 | 31263 | G0_INITIAL_ORIGIN | 2026-07-15 | `b7ce5f1f02f94259` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/討論&原意/《Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0》對齊 TW-ICT v3.0 全量鑑定與升級報告.md` | 1042 | 31907 | G0_INITIAL_ORIGIN | 2026-07-15 | `7107c75c59f39832` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` | 3339 | 173323 | G1_MID_UPGRADE | 2026-10-07 | `9c10d92ff94c6f11` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/Taleb&外部整合_總討論.md` | 3574 | 112451 | G1_MID_UPGRADE | 2026-09-18 | `0f334bd1546ac58c` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖.md` | 2427 | 191937 | G1_MID_UPGRADE | 2026-10-07 | `e32a4dff4cc65b2d` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/MS-CEP_藍圖.md` | 1629 | 192125 | G1_MID_UPGRADE | 2026-10-10 | `2826897405546aad` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-SCOPED ENGINEERING CONVERGENCE_藍圖.md` | 1979 | 234719 | G1_MID_UPGRADE | 2026-09-18 | `38c08e4268b815bd` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` | 1726 | 676814 | G1_MID_UPGRADE | 2026-10-05 | `1feea7cbe689ffa0` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-TW-GOTD_藍圖.md` | 3142 | 833591 | G1_MID_UPGRADE | 2026-10-11 | `a2c17ee7034d7ee1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWN-AQTDT × MS-CEP × SWOF_藍圖.md` | 10209 | 1359985 | G1_MID_UPGRADE | 2026-10-10 | `8b0a42a08e6cf7e1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWN-AQTDT_藍圖.md` | 2253 | 369258 | G1_MID_UPGRADE | 2026-10-08 | `0015c72839002115` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF-F_SQS-THC_升級藍圖.md` | 2589 | 217079 | G1_MID_UPGRADE | 2026-09-18 | `b5087abaa1b986fc` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS-THC_Graduated_Autonomy_MARCA_Three-Lane_Composition_藍圖.md` | 1849 | 183427 | G1_MID_UPGRADE | 2026-10-10 | `8077e72e229a80a7` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS-THC_升級整合工程藍圖.md` | 9701 | 1504290 | G0_INITIAL_ORIGIN | 2026-08-07 | `aab3802d3efd478e` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS_FDA_XQXS_外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 1420 | 129620 | G1_MID_UPGRADE | 2026-10-07 | `238fb8ce9bf18331` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` | 3339 | 173323 | G1_MID_UPGRADE | 2026-10-07 | `9c10d92ff94c6f11` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md` | 9701 | 1504290 | G0_INITIAL_ORIGIN | 2026-08-07 | `aab3802d3efd478e` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md` | 1741 | 117849 | G1_MID_UPGRADE | 2026-09-18 | `e8b1bcf5f6544f91` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SWOF_SQS-THC_跨藍圖整合工程方案.md` | 1112 | 111568 | G1_MID_UPGRADE | 2026-10-13 | `c61130f19f18cd2c` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP/MS-CEP_總討論.md` | 5892 | 325426 | G1_MID_UPGRADE | 2026-09-18 | `c5418975f7fe65bb` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP/MS-CEP_藍圖.md` | 1629 | 192125 | G1_MID_UPGRADE | 2026-10-10 | `2826897405546aad` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP_藍圖.md` | 1629 | 192125 | G1_MID_UPGRADE | 2026-10-10 | `2826897405546aad` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP × SWOF_藍圖_2026-10-10_r2_FULL_REPAIR_FAIL-CLOSED.md` | 10209 | 1359985 | G1_MID_UPGRADE | 2026-10-10 | `8b0a42a08e6cf7e1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP_升級總討論.md` | 2763 | 165306 | G1_MID_UPGRADE | 2026-10-10 | `0e2e3100556aa6b7` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_總討論-1.md` | 6842 | 420443 | G1_MID_UPGRADE | 2026-09-18 | `bd9d569af107c5a3` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_總討論-2.md` | 1672 | 91058 | G1_MID_UPGRADE | 2026-10-09 | `8459b16a47241e46` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_藍圖.md` | 2253 | 369258 | G1_MID_UPGRADE | 2026-10-08 | `0015c72839002115` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT_藍圖.md` | 2253 | 369258 | G1_MID_UPGRADE | 2026-10-08 | `0015c72839002115` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【3】SQS-TW-GOTD/SQS-TW-GOTD_總討論.md` | 3058 | 186404 | G1_MID_UPGRADE | 2026-10-10 | `e7bd60d8ce400e47` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【3】SQS-TW-GOTD/SQS-TW-GOTD_藍圖.md` | 3142 | 833591 | G1_MID_UPGRADE | 2026-10-11 | `a2c17ee7034d7ee1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition/SWOF_SQS-THC_Graduated_Autonomy_MARCA_Three-Lane_Composition_藍圖.md` | 1849 | 183427 | G1_MID_UPGRADE | 2026-10-10 | `8077e72e229a80a7` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition/Three-Lane Composition_總討論.md` | 2051 | 121295 | G1_MID_UPGRADE | 2026-10-10 | `240b9f11a7f3fb7b` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE/SQS-SCOPED ENGINEERING CONVERGENCE_總討論.md` | 1997 | 125289 | G1_MID_UPGRADE | 2026-10-10 | `fb2e196e2716b3d9` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE/SQS-SCOPED ENGINEERING CONVERGENCE_藍圖.md` | 1979 | 234719 | G1_MID_UPGRADE | 2026-09-18 | `38c08e4268b815bd` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級總討論.md` | 26541 | 651257 | G0_INITIAL_ORIGIN | 2026-08-07 | `80b07ef2b5381282` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md` | 2589 | 217079 | G1_MID_UPGRADE | 2026-09-18 | `b5087abaa1b986fc` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-10_SQS × SWNDF AI量化 Data Brain／Knowledge／Memory Fabric.md` | 2235 | 51075 | G0_INITIAL_ORIGIN | 2026-08-01 | `17b6b4546f04efc2` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-11_SWNDF 作為 AI Trading Agent Federated State Fabric.md` | 2092 | 46364 | G0_INITIAL_ORIGIN | 2026-08-01 | `ca2a57fe7d9d3f83` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-12_ECP 驅動的 NEED、Capability 與 Provider 必要性.md` | 1684 | 34185 | G1_MID_UPGRADE | 2026-09-18 | `0eff790ee950bbb2` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-13_SQS-THC ECP W0–W8 × SWOF-F  SWOF GENIE 深度整合與受控演化規劃.md` | 1882 | 40842 | G1_MID_UPGRADE | 2026-09-18 | `24c536daf185ea72` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-14_SQS-THC ECP TradingDay D0–D8 × SWOF-F  SWOF GENIE 深度整合、閉環與 Controlled RSI 工程規劃.md` | 2150 | 47697 | G1_MID_UPGRADE | 2026-09-18 | `c4dd9a907915b193` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-15_SQS-THC ECP DOC-00～DOC-18 × SWOF-F  SWOF GENIE 全域深度整合與閉環演化工程規劃.md` | 2770 | 54431 | G1_MID_UPGRADE | 2026-09-18 | `da950ef535ccafcd` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-1_SQS-THC × SWOF-F 深度整合與 FAR 應用.md` | 768 | 29956 | G1_MID_UPGRADE | 2026-09-17 | `5c6bedbcf6eebddf` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-2_SQS-THC ECP 偏見、劇本、MTF、回測、績效與 Controlled RSI.md` | 2002 | 50053 | G1_MID_UPGRADE | 2026-09-18 | `3c8615be370f920a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-3_SQS-THC Trading Intelligence Domain OS 升級後實質能力、用戶體感與工程表現.md` | 953 | 27768 | G1_MID_UPGRADE | 2026-09-17 | `3c5265c146c810ff` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-4_SQS-THC Trading Intelligence Domain OS × SWOF-F 七大基礎能力深度整合補充.md` | 1647 | 38530 | G1_MID_UPGRADE | 2026-09-17 | `196f4707e9154a4b` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-5_SQS 專屬 UI  GENIE Manager SQS WorkSurface.md` | 1896 | 43573 | G0_INITIAL_ORIGIN | 2026-08-01 | `6befdbd5e1390361` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-6_SWOF-F  SWOF GENIE 內部基礎設施、Profile、OS、Stack、Factory、Domain 全量總表.md` | 1632 | 55676 | G1_MID_UPGRADE | 2026-09-06 | `8c1554fd460bc91a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-7_SQS-THC TW-ICT_FSDT-Stack 台股當沖 ECP 每週→每日完整工作流程與 SWOF 整合.md` | 1495 | 50606 | G1_MID_UPGRADE | 2026-09-18 | `e2711523c3622a66` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-8_SQS-THC ECP Schema、SPEC 編譯棧與週／日 ICT 交易方法重新鑑定.md` | 1703 | 43838 | G1_MID_UPGRADE | 2026-09-18 | `beb818fd737b5db2` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-9_SQS 跨市場分析、Five-Book 知識整合、Method Registry 與 TQAEP.md` | 2124 | 51463 | G1_MID_UPGRADE | 2026-09-18 | `ca4d5e1bbccfc676` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_7_Primary_Kinds_總討論.md` | 1768 | 60332 | G1_MID_UPGRADE | 2026-09-18 | `1e71f0f4bafbf28a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` | 1726 | 676814 | G1_MID_UPGRADE | 2026-10-05 | `1feea7cbe689ffa0` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【8】XQXS &外部整合/SWOF_SQS_FDA_XQXS_外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 1420 | 129620 | G1_MID_UPGRADE | 2026-10-07 | `238fb8ce9bf18331` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【8】XQXS &外部整合/XQXS&外部整合_總討論.md` | 3646 | 106941 | G1_MID_UPGRADE | 2026-09-18 | `0a9f988cd9dd6d02` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT&外部整合_總討論.md` | 2497 | 93280 | G1_MID_UPGRADE | 2026-09-18 | `2c9a767f12e2f96c` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 2427 | 191937 | G1_MID_UPGRADE | 2026-10-07 | `e32a4dff4cc65b2d` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md` | 2128 | 905355 | G2_CURRENT_LATEST | 2026-11-05 | `632ff4ec2cf6395b` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md` | 2356 | 635158 | G2_CURRENT_LATEST | 2026-11-05 | `f264565f04460079` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md` | 6858 | 2625280 | G2_CURRENT_LATEST | 2026-11-15 | `d4f6fadf075e0cb5` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` | 3086 | 1833637 | G2_CURRENT_LATEST | 2026-11-05 | `a084eb9e658f08e9` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md` | 1108 | 103060 | G2_CURRENT_LATEST | 2026-11-15 | `82507f096e1bed53` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md` | 1342 | 166704 | G2_CURRENT_LATEST | 2026-11-05 | `4f1c3c10b9a70f1f` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md` | 5558 | 367546 | G2_CURRENT_LATEST | 2026-11-05 | `ceaca79c6070b0c9` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md` | 2679 | 185562 | G2_CURRENT_LATEST | 2026-11-05 | `66e6d30228c0765a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md` | 3466 | 202891 | G2_CURRENT_LATEST | 2026-11-04 | `c492599c288b30e1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md` | 3292 | 187085 | G2_CURRENT_LATEST | 2026-11-15 | `36e478a61bd84f61` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-00_2026-07-24_r1.md` | 3905 | 224372 | G0_INITIAL_ORIGIN | 2026-07-24 | `31ec4d6f20bbab52` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-01_2026-07-24_r1.md` | 4815 | 954559 | G0_INITIAL_ORIGIN | 2026-07-24 | `556715b3736a3311` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-02_2026-07-24_r1.md` | 4556 | 788285 | G0_INITIAL_ORIGIN | 2026-07-24 | `047ad6eecc50e9c5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-03_2026-07-24_r1.md` | 4044 | 886061 | G0_INITIAL_ORIGIN | 2026-07-24 | `8539e9526f767383` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-04_2026-07-24_r1.md` | 3142 | 1011681 | G0_INITIAL_ORIGIN | 2026-07-24 | `6e48e28f59b99695` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-05_2026-07-24_r1.md` | 4027 | 467290 | G0_INITIAL_ORIGIN | 2026-07-24 | `eb1ee6e2e8b05da0` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-06_2026-07-24_r1.md` | 3317 | 792656 | G0_INITIAL_ORIGIN | 2026-07-24 | `5f8c34e2ede88a3f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-07_2026-07-24_r1.md` | 3280 | 1001112 | G0_INITIAL_ORIGIN | 2026-07-24 | `02d5b96b9694b289` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-08_2026-07-24_r1.md` | 5808 | 734069 | G0_INITIAL_ORIGIN | 2026-07-24 | `c97d5b50c1751f43` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-09_2026-07-24_r1.md` | 5403 | 1236230 | G0_INITIAL_ORIGIN | 2026-07-24 | `a2e06e40e0eab849` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-10_2026-07-24_r1.md` | 5120 | 929630 | G0_INITIAL_ORIGIN | 2026-07-24 | `358ba8dbddbe1367` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-11_2026-07-24_r1.md` | 4914 | 1218910 | G0_INITIAL_ORIGIN | 2026-07-24 | `dba89a3747a6f63a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-12_2026-07-24_r1.md` | 6646 | 888424 | G0_INITIAL_ORIGIN | 2026-07-24 | `b30de3325b55a978` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md` | 3655 | 1268060 | G0_INITIAL_ORIGIN | 2026-07-24 | `85731b0e11b97442` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-14_2026-07-24_r1.md` | 3548 | 862479 | G0_INITIAL_ORIGIN | 2026-07-24 | `7b5e9facb0580289` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-15_2026-07-24_r1.md` | 4879 | 725615 | G0_INITIAL_ORIGIN | 2026-07-24 | `f4b08b8a3cebc3a5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-16_2026-07-24_r1.md` | 6610 | 1258499 | G0_INITIAL_ORIGIN | 2026-07-24 | `4b5c4fff92ef1fb5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-17_2026-07-24_r1.md` | 4230 | 875539 | G0_INITIAL_ORIGIN | 2026-07-24 | `fefdeb7e9bc1314d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-18_2026-07-24_r1.md` | 6032 | 1211400 | G0_INITIAL_ORIGIN | 2026-07-24 | `90ba801d7b994a16` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-19_2026-07-24_r1.md` | 5762 | 1050408 | G0_INITIAL_ORIGIN | 2026-07-24 | `bca17d8055c21cfc` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-20_2026-07-24_r1.md` | 4566 | 1099323 | G0_INITIAL_ORIGIN | 2026-07-24 | `2cad34823f508768` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-21_2026-07-24_r1.md` | 4227 | 2134658 | G0_INITIAL_ORIGIN | 2026-07-24 | `f85206dcbe34d51b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-00_r2_2026-07-29.md` | 8657 | 1439671 | G0_INITIAL_ORIGIN | 2026-07-29 | `47ba4ff4c4aacb1e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md` | 2130 | 167318 | G0_INITIAL_ORIGIN | 2026-07-29 | `082816dcab0a70db` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-02_2026-07-29_r2.md` | 6529 | 447907 | G0_INITIAL_ORIGIN | 2026-07-29 | `c57fb7de0cc204e3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-03_2026-07-29_r2.md` | 6641 | 320954 | G0_INITIAL_ORIGIN | 2026-07-29 | `c8734c66a6ac9e51` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-04_2026-07-29_r2.md` | 4101 | 306997 | G0_INITIAL_ORIGIN | 2026-07-29 | `75936e46be1300ac` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-05_2026-07-29_r2.md` | 8040 | 469932 | G0_INITIAL_ORIGIN | 2026-07-29 | `605bb30eefbff6d8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-06_2026-07-29_r2.md` | 3370 | 351576 | G0_INITIAL_ORIGIN | 2026-07-29 | `baf882b7eec67eb8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-07_2026-07-29_r2.md` | 3401 | 182485 | G0_INITIAL_ORIGIN | 2026-07-29 | `47f4255a32fcd5ac` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-08_2026-07-29_r2.md` | 3612 | 229624 | G0_INITIAL_ORIGIN | 2026-07-29 | `9eeee54b9e0cce20` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-09_r2_2026-07-29.md` | 7141 | 866271 | G0_INITIAL_ORIGIN | 2026-07-29 | `a17f676958619ef3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-10_2026-07-29_r2.md` | 2100 | 177946 | G0_INITIAL_ORIGIN | 2026-07-29 | `117d97254d8f4af3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-11_r2_2026-07-29.md` | 5564 | 300340 | G0_INITIAL_ORIGIN | 2026-07-29 | `b50bc1b331c16302` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-00_2026-07-26_r1.md` | 4795 | 758056 | G0_INITIAL_ORIGIN | 2026-07-26 | `36937e90335a3222` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-01_r2.md` | 5502 | 2137061 | G0_INITIAL_ORIGIN | 2026-07-26 | `a60d1033806a4192` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-02_r2.md` | 2548 | 219852 | G0_INITIAL_ORIGIN | 2026-07-26 | `1aa3b211a3635caa` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-03_r2.md` | 14001 | 2184447 | G0_INITIAL_ORIGIN | 2026-07-26 | `6ced246b91df552e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-04_r2.md` | 4702 | 267659 | G0_INITIAL_ORIGIN | 2026-07-26 | `df98f16fe488bfb3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-05_r2.md` | 9258 | 2251056 | G0_INITIAL_ORIGIN | 2026-07-26 | `1fee92072a276099` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-06_r2.md` | 4400 | 1239244 | G0_INITIAL_ORIGIN | 2026-07-26 | `1812af1e33396547` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-07_2026-07-26_r2.md` | 3682 | 355981 | G0_INITIAL_ORIGIN | 2026-07-26 | `774dd2b09626252a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-08_r2.md` | 2108 | 124160 | G0_INITIAL_ORIGIN | 2026-07-26 | `8ecae3cdb1e58dcd` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-09_2026-07-26_r2.md` | 6420 | 1618666 | G0_INITIAL_ORIGIN | 2026-07-26 | `2b1bce01e06334cf` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-10_r2.md` | 7610 | 1484548 | G0_INITIAL_ORIGIN | 2026-07-26 | `9f086922d080071f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-11_2026-07-27_r1.md` | 8288 | 2992434 | G0_INITIAL_ORIGIN | 2026-07-27 | `4674186bd5ced939` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-00_r2.md` | 1421 | 90561 | G0_INITIAL_ORIGIN | 2026-07-25 | `86662c9b8fbb248d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-01_2026-07-25_r1.md` | 4946 | 915843 | G0_INITIAL_ORIGIN | 2026-07-25 | `1a1cd390d1e74460` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-02_2026-07-25_r1.md` | 6812 | 1516849 | G0_INITIAL_ORIGIN | 2026-07-25 | `8cbac40e5cb87d36` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-03_2026-07-25_r1.md` | 3298 | 529814 | G0_INITIAL_ORIGIN | 2026-07-25 | `1e447b4be051b143` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-04_2026-07-25_r1.md` | 3474 | 470135 | G0_INITIAL_ORIGIN | 2026-07-25 | `8cb93e303e49e56f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-05_2026-07-25_r1.md` | 4328 | 1209227 | G0_INITIAL_ORIGIN | 2026-07-25 | `bc6dac1242adddae` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-06_2026-07-25_r1.md` | 2913 | 390831 | G0_INITIAL_ORIGIN | 2026-07-25 | `e14031ba7975cfee` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-07_2026-07-25_r1.md` | 4547 | 607169 | G0_INITIAL_ORIGIN | 2026-07-25 | `d3c0170d8c0100f8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-08_2026-07-25_r1.md` | 3969 | 1063389 | G0_INITIAL_ORIGIN | 2026-07-25 | `6e85f1813add0ba6` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-09_2026-07-25_r1.md` | 5184 | 1130000 | G0_INITIAL_ORIGIN | 2026-07-25 | `5036cbf3ddaad97c` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-10_2026-07-25_r1.md` | 7352 | 854383 | G0_INITIAL_ORIGIN | 2026-07-25 | `8d02996479c46044` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-11_2026-07-25_r1.md` | 3774 | 2236796 | G0_INITIAL_ORIGIN | 2026-07-25 | `defcb51a39203c5f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-12_2026-07-25_r1.md` | 4132 | 590484 | G0_INITIAL_ORIGIN | 2026-07-25 | `11dd3f6e7fc1ac87` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-13_2026-07-25_r1.md` | 2316 | 226225 | G0_INITIAL_ORIGIN | 2026-07-25 | `55aa7795e184469e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-00_2026-07-27_r1.md` | 3970 | 1275800 | G0_INITIAL_ORIGIN | 2026-07-27 | `6f69241cfb21b218` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-01_2026-07-27_r1.md` | 6841 | 911332 | G0_INITIAL_ORIGIN | 2026-07-27 | `59a2fdb8415e6710` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-02_2026-07-27_r1.md` | 2561 | 806021 | G0_INITIAL_ORIGIN | 2026-07-27 | `280792eb012b46ab` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-03_2026-07-27_r1.md` | 5149 | 1718619 | G0_INITIAL_ORIGIN | 2026-07-27 | `b8005faabfcd6e8a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-04_2026-07-27_r1.md` | 3692 | 774836 | G0_INITIAL_ORIGIN | 2026-07-27 | `faff1bbf0ec81b86` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-05_2026-07-27_r1.md` | 7205 | 1823023 | G0_INITIAL_ORIGIN | 2026-07-27 | `c5d3106922b8714d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-06_2026-07-27_r1.md` | 6153 | 963206 | G0_INITIAL_ORIGIN | 2026-07-27 | `cfb81b37b08dfa38` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-07_2026-07-27_r1.md` | 2828 | 576685 | G0_INITIAL_ORIGIN | 2026-07-27 | `5801fcd0fc662710` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-08_2026-07-27_r1.md` | 10444 | 425520 | G0_INITIAL_ORIGIN | 2026-07-27 | `2a3dd6dae9ff1f09` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-09_2026-07-27_r1.md` | 2889 | 723268 | G0_INITIAL_ORIGIN | 2026-07-27 | `518da66326b67194` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-10_2026-07-27_r1.md` | 5310 | 1973047 | G0_INITIAL_ORIGIN | 2026-07-27 | `53434e3235a948bc` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-11_2026-07-27_r1.md` | 4773 | 1270060 | G0_INITIAL_ORIGIN | 2026-07-27 | `4f1b6da8af1625cf` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-12_2026-07-27_r1.md` | 3165 | 555373 | G0_INITIAL_ORIGIN | 2026-07-27 | `b481e579b7399782` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-13_2026-07-27_r1.md` | 30797 | 2642507 | G0_INITIAL_ORIGIN | 2026-07-27 | `98c4bb775c9dab43` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-00_2026-07-25_r1.md` | 3993 | 962697 | G0_INITIAL_ORIGIN | 2026-07-25 | `d116c6c8a062a4f2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-01_2026-07-25_r1.md` | 2998 | 727835 | G0_INITIAL_ORIGIN | 2026-07-25 | `a6d10b83beb4d2a7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-02_2026-07-25_r1.md` | 5455 | 2044798 | G0_INITIAL_ORIGIN | 2026-07-25 | `6cd0ee18e6209289` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-03_2026-07-25_r1.md` | 6025 | 1402987 | G0_INITIAL_ORIGIN | 2026-07-25 | `9c27096a7ea964ff` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-04_2026-07-25_r1.md` | 6271 | 694932 | G0_INITIAL_ORIGIN | 2026-07-25 | `7acc821a0180ecd2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-05_2026-07-25_r1.md` | 3599 | 545845 | G0_INITIAL_ORIGIN | 2026-07-25 | `c49e1af98d6835af` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-06_2026-07-25_r1.md` | 4960 | 1383907 | G0_INITIAL_ORIGIN | 2026-07-25 | `810a010c817b0c10` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-07_2026-07-25_r1.md` | 4586 | 1523526 | G0_INITIAL_ORIGIN | 2026-07-25 | `5add27336d62c7c7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-08_2026-07-25_r1.md` | 12242 | 1160022 | G0_INITIAL_ORIGIN | 2026-07-25 | `a311803443bcbce0` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-09_2026-07-25_r1.md` | 6034 | 852746 | G0_INITIAL_ORIGIN | 2026-07-25 | `ad68e380fd66ce95` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-10_2026-07-25_r1.md` | 5012 | 1255208 | G0_INITIAL_ORIGIN | 2026-07-25 | `5a0a03eb22b9cd5f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-11_2026-07-25_r1.md` | 4524 | 1668873 | G0_INITIAL_ORIGIN | 2026-07-25 | `f6a89b9b17ca692b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-12_2026-07-25_r1.md` | 7298 | 958329 | G0_INITIAL_ORIGIN | 2026-07-25 | `b83d1c1fedfde192` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-13_2026-07-25_r1.md` | 4673 | 1519170 | G0_INITIAL_ORIGIN | 2026-07-25 | `8b5c71f71ce6f27b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-14_2026-07-25_r1.md` | 5360 | 1570613 | G0_INITIAL_ORIGIN | 2026-07-25 | `877f75648e53cf4d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-15_2026-07-25_r1.md` | 2919 | 1265981 | G0_INITIAL_ORIGIN | 2026-07-25 | `c218984c22f4ad7c` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-00_2026-07-27_r1.md` | 3841 | 358916 | G0_INITIAL_ORIGIN | 2026-07-27 | `375e261b44ef8593` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-01_2026-07-27_r1.md` | 2986 | 298846 | G0_INITIAL_ORIGIN | 2026-07-27 | `ab8b3682db8d53cc` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-02_2026-07-27_r1.md` | 1772 | 385806 | G0_INITIAL_ORIGIN | 2026-07-27 | `2f3a41dd4f717244` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-03_2026-07-27_r1.md` | 1446 | 159725 | G0_INITIAL_ORIGIN | 2026-07-27 | `68ea2b124bc51e96` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-04_2026-07-27_r1.md` | 5253 | 1459697 | G0_INITIAL_ORIGIN | 2026-07-27 | `5a0d8a9f90746ca5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-05_2026-07-27_r1.md` | 3324 | 1198892 | G0_INITIAL_ORIGIN | 2026-07-27 | `29f3e60a18aa9b69` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-06_2026-07-27_r1.md` | 5101 | 580340 | G0_INITIAL_ORIGIN | 2026-07-27 | `4d0b664aa9b1960e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-07_2026-07-27_r1.md` | 2735 | 369290 | G0_INITIAL_ORIGIN | 2026-07-27 | `fc8848a21b97eeb2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-08_2026-07-27_r1.md` | 3289 | 413704 | G0_INITIAL_ORIGIN | 2026-07-27 | `14a6cd973c08770d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-09_2026-07-27_r1.md` | 2272 | 207579 | G0_INITIAL_ORIGIN | 2026-07-27 | `50aac0d1337e21e9` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-10_2026-07-27_r1.md` | 2463 | 212951 | G0_INITIAL_ORIGIN | 2026-07-27 | `8cb16399c91fed58` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-11_2026-07-27_r1.md` | 1921 | 250973 | G0_INITIAL_ORIGIN | 2026-07-27 | `e3e05bd1edb311b6` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-12_2026-07-27_r2.md` | 2226 | 382795 | G0_INITIAL_ORIGIN | 2026-07-27 | `94d7dfeee0caa464` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-13_2026-07-27_r1.md` | 6214 | 1572751 | G0_INITIAL_ORIGIN | 2026-07-27 | `c31009dd362b2668` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md` | 2038 | 168300 | G0_INITIAL_ORIGIN | 2026-07-28 | `d5dff5402650ad22` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-01_2026-07-28_r2.md` | 2221 | 129884 | G0_INITIAL_ORIGIN | 2026-07-28 | `65d739d26c4bf6d1` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-02_2026-07-28_r2.md` | 2469 | 136405 | G0_INITIAL_ORIGIN | 2026-07-28 | `2b990f729a8e9a64` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-03_r2.md` | 9671 | 280477 | G0_INITIAL_ORIGIN | 2026-07-28 | `ce7cbf34672150f7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-04_2026-07-28_r2.md` | 3643 | 202426 | G0_INITIAL_ORIGIN | 2026-07-28 | `73cdb100f00c5a9d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-05_2026-07-28_r2.md` | 1612 | 93332 | G0_INITIAL_ORIGIN | 2026-07-28 | `89224e1c978db76a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-06_r2.md` | 1983 | 144844 | G0_INITIAL_ORIGIN | 2026-07-28 | `bd7f6fd73ced8de2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-07_r2.md` | 2295 | 118528 | G0_INITIAL_ORIGIN | 2026-07-28 | `41c0b900ccbaa55b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-08_2026-07-28_r2.md` | 1898 | 133161 | G0_INITIAL_ORIGIN | 2026-07-28 | `c40d824245c86bc8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-09_2026-07-28_r2.md` | 3804 | 161416 | G0_INITIAL_ORIGIN | 2026-07-28 | `275b94f0d31f969e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-10_2026-07-28_r2.md` | 4395 | 177680 | G0_INITIAL_ORIGIN | 2026-07-28 | `ce946b96f4e28dd7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-11_r2.md` | 3333 | 175630 | G0_INITIAL_ORIGIN | 2026-07-28 | `f7ffdb03ae2fee3b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-12_2026-07-28_r2.md` | 9476 | 310350 | G0_INITIAL_ORIGIN | 2026-07-28 | `d6e30a08de779c4e` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md` | 5408 | 999090 | G1_MID_UPGRADE | 2026-10-21 | `40dbad69f95116b3` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md` | 15017 | 3932632 | G1_MID_UPGRADE | 2026-10-18 | `8b24552df8c06194` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md` | 13910 | 6071444 | G1_MID_UPGRADE | 2026-10-17 | `cf53c7ba47f23936` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md` | 6575 | 314073 | G1_MID_UPGRADE | 2026-10-18 | `1ce5ce5c75625e8b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-04.md` | 8728 | 1731833 | G1_MID_UPGRADE | 2026-10-13 | `043e11077b75ba24` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-05.md` | 4084 | 1366016 | G1_MID_UPGRADE | 2026-10-13 | `3b27ba6d5b59070b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-06.md` | 2795 | 417243 | G1_MID_UPGRADE | 2026-10-18 | `d63a97aba34762b9` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-07.md` | 7502 | 684005 | G1_MID_UPGRADE | 2026-10-13 | `eb1af9c2a925060b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-08.md` | 4053 | 673494 | G1_MID_UPGRADE | 2026-10-13 | `8e4c91b7e9169d9a` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-09.md` | 1648 | 551721 | G1_MID_UPGRADE | 2026-10-20 | `91bd81f55530b5d8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-10.md` | 9660 | 650687 | G1_MID_UPGRADE | 2026-10-20 | `32337c346b189478` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-11.md` | 6155 | 455558 | G1_MID_UPGRADE | 2026-10-20 | `e4861e939703f899` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-12.md` | 5015 | 1158205 | G1_MID_UPGRADE | 2026-10-20 | `c5ee1727df69a173` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-13.md` | 5863 | 1021919 | G1_MID_UPGRADE | 2026-10-13 | `5c865243809c3641` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md` | 4489 | 353895 | G1_MID_UPGRADE | 2026-10-19 | `8d23830e3341b8c1` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-15.md` | 5121 | 1967852 | G1_MID_UPGRADE | 2026-10-18 | `f0aa7eda95db1512` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16.md` | 13217 | 897682 | G1_MID_UPGRADE | 2026-10-19 | `1ee6352c8e03bdc4` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md` | 7354 | 2406990 | G0_INITIAL_ORIGIN | 2026-08-07 | `08800e556dd0e90a` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-18.md` | 2668 | 392632 | G1_MID_UPGRADE | 2026-10-18 | `b81327e5a1880b88` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-19.md` | 5564 | 925608 | G1_MID_UPGRADE | 2026-10-19 | `868dfbd5bdc18656` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md` | 48894 | 3356359 | G1_MID_UPGRADE | 2026-10-18 | `dbff497779fce751` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md` | 9856 | 2130404 | G1_MID_UPGRADE | 2026-10-13 | `75dd56317ead881b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md` | 8350 | 582197 | G1_MID_UPGRADE | 2026-10-20 | `10ab984e6f3f436b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md` | 4652 | 674467 | G1_MID_UPGRADE | 2026-10-20 | `5be9540226605ec6` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md` | 7790 | 1072620 | G1_MID_UPGRADE | 2026-10-20 | `b39177ce5e9177f3` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25.md` | 2690 | 639799 | G1_MID_UPGRADE | 2026-10-20 | `ce4629fcd012240e` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26.md` | 3857 | 706024 | G1_MID_UPGRADE | 2026-10-19 | `53409f14b426bacc` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md` | 2759 | 479013 | G1_MID_UPGRADE | 2026-10-20 | `d8972bcd6affdebe` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md` | 5688 | 954583 | G1_MID_UPGRADE | 2026-10-20 | `03c0d432a7459d24` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md` | 12393 | 1121976 | G1_MID_UPGRADE | 2026-10-07 | `58da77b9eb59cc1d` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_不可降級不可壓平成小節或附錄的一級章節_r2.md` | 4633 | 1078834 | G1_MID_UPGRADE | 2026-10-13 | `a5accbca7c713e54` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md` | 1186 | 138822 | G1_MID_UPGRADE | 2026-10-13 | `52cbd267bf3437ea` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_專家角色職位與專精領域總表.md` | 803 | 118145 | G0_INITIAL_ORIGIN | 2026-08-07 | `bf41063fb3acbf38` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md` | 2428 | 810686 | G1_MID_UPGRADE | 2026-10-13 | `bfbd461115253d55` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md` | 4636 | 647953 | G1_MID_UPGRADE | 2026-10-13 | `8032d76d6ce36e99` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md` | 5216 | 2805083 | G1_MID_UPGRADE | 2026-10-13 | `f81ed77726783835` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG｜整合校正十問.md` | 832 | 135475 | G1_MID_UPGRADE | 2026-10-13 | `01a3f2c933fe72a8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 2166 | 340710 | G2_CURRENT_LATEST | 2026-11-21 | `db3fe55e6336a9c5` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 1908 | 595408 | G2_CURRENT_LATEST | 2026-11-21 | `eae610cee1c79cae` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md` | 7182 | 1579164 | G1_MID_UPGRADE | 2026-10-16 | `f0eb41ae4593be8c` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SWOF_SQS-THC_PIPD-LS-PKG_全DOC藍圖.md` | 6273 | 756608 | G0_INITIAL_ORIGIN | 2026-08-07 | `3ddb214e9bc11525` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00_藍圖+skeleton.md` | 2658 | 496349 | G0_INITIAL_ORIGIN | 2026-08-07 | `98b920063bca40ac` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01_藍圖+skeleton.md` | 8097 | 1883651 | G1_MID_UPGRADE | 2026-10-17 | `359ac397bd15bf12` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02_藍圖+skeleton.md` | 10162 | 3582819 | G1_MID_UPGRADE | 2026-10-13 | `13571cd43a846d45` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03_藍圖+skeleton.md` | 5051 | 456306 | G1_MID_UPGRADE | 2026-10-17 | `77708a5e90525e19` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-04_藍圖+skeleton.md` | 4032 | 1252240 | G1_MID_UPGRADE | 2026-10-17 | `1024a0d3b8c391fc` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-05_藍圖+skeleton.md` | 2709 | 616112 | G1_MID_UPGRADE | 2026-10-13 | `bc00ee320a48a6d7` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-06_藍圖+skeleton.md` | 4430 | 1496538 | G1_MID_UPGRADE | 2026-10-17 | `7031e8402e1048da` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-07_藍圖+skeleton.md` | 3196 | 502758 | G0_INITIAL_ORIGIN | 2026-08-07 | `d9fc56ea4bcfb538` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-08_藍圖+skeleton.md` | 2515 | 439290 | G1_MID_UPGRADE | 2026-10-17 | `dc8f041dd769098b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-09_藍圖+skeleton.md` | 3607 | 625622 | G1_MID_UPGRADE | 2026-10-17 | `5009326b41c86d3c` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-10_藍圖+skeleton.md` | 3746 | 827955 | G1_MID_UPGRADE | 2026-10-17 | `73a1071ce068b28d` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-11_藍圖+skeleton.md` | 4103 | 980379 | G1_MID_UPGRADE | 2026-10-17 | `fdd91c87c1142395` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-12_藍圖+skeleton.md` | 3287 | 790304 | G1_MID_UPGRADE | 2026-10-17 | `6cab7c68395aead7` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-13_藍圖+skeleton.md` | 3560 | 422099 | G1_MID_UPGRADE | 2026-10-17 | `b3a8eee811f261ea` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14_藍圖+skeleton.md` | 3844 | 452312 | G1_MID_UPGRADE | 2026-10-17 | `d7d9c3b8069251ca` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-15_藍圖+skeleton.md` | 2261 | 675805 | G0_INITIAL_ORIGIN | 2026-08-07 | `e1b741a0eb31961f` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16_藍圖+skeleton.md` | 3859 | 440222 | G1_MID_UPGRADE | 2026-10-18 | `443972dfd077e067` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17_藍圖+skeleton.md` | 3488 | 1628819 | G0_INITIAL_ORIGIN | 2026-08-07 | `e859efadd69a9fa9` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-18_藍圖+skeleton.md` | 3597 | 320707 | G0_INITIAL_ORIGIN | 2026-08-07 | `5c68037b286ec6b8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-19_藍圖+skeleton.md` | 2820 | 256051 | G1_MID_UPGRADE | 2026-10-13 | `f268c9e5ee415d2f` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20_藍圖+skeleton.md` | 3723 | 599943 | G1_MID_UPGRADE | 2026-10-18 | `22b0292980e698cc` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21_藍圖+skeleton.md` | 2520 | 493920 | G1_MID_UPGRADE | 2026-10-17 | `fca742f5d605c97f` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22_藍圖+skeleton.md` | 1681 | 333924 | G1_MID_UPGRADE | 2026-10-17 | `95e4b7dcb98f6da8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23_藍圖+skeleton.md` | 1842 | 394595 | G1_MID_UPGRADE | 2026-10-18 | `89ccdebc0373726d` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24_藍圖+skeleton.md` | 3671 | 636191 | G1_MID_UPGRADE | 2026-10-17 | `d7b50924a0e9e305` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25_藍圖+skeleton.md` | 1656 | 347419 | G1_MID_UPGRADE | 2026-10-18 | `a810c5790d9cd2ed` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26_藍圖+skeleton.md` | 2067 | 340996 | G1_MID_UPGRADE | 2026-10-18 | `153fd51dff7551fd` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27_藍圖+skeleton.md` | 1089 | 190288 | G1_MID_UPGRADE | 2026-10-18 | `e6a569a18f0ad777` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28_藍圖+skeleton.md` | 2060 | 553783 | G1_MID_UPGRADE | 2026-10-13 | `e11daf70126248d6` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29_藍圖+skeleton.md` | 10714 | 785380 | G1_MID_UPGRADE | 2026-10-18 | `c3bb68684b4d9851` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_SPEC檢測驗收.md` | 316 | 45960 | G2_CURRENT_LATEST | 2026-11-16 | `5eef3c1f7f0ba86b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_不可降級壓平一級章節.md` | 869 | 107668 | G2_CURRENT_LATEST | 2026-11-17 | `197d9b3491f32094` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_主體_主軸_核心_角度.md` | 554 | 67481 | G2_CURRENT_LATEST | 2026-11-16 | `d9e4c20bbc7b4e39` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_專業角色總表.md` | 676 | 113279 | G2_CURRENT_LATEST | 2026-11-15 | `a01291af1c215329` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md` | 311 | 38495 | G2_CURRENT_LATEST | 2026-11-16 | `1a19ffb496a95df9` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_校正回答.md` | 958 | 99650 | G2_CURRENT_LATEST | 2026-11-16 | `9d200ed368630c34` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_校正提問.md` | 912 | 123008 | G2_CURRENT_LATEST | 2026-11-13 | `c7ebc287ec5f1935` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md` | 440 | 55568 | G2_CURRENT_LATEST | 2026-11-16 | `0a9eda25f3dd4926` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_全階段藍圖_r2.md` | 1513 | 731397 | G2_CURRENT_LATEST | 2026-11-17 | `b1d1325101b80d71` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md` | 4645 | 2068053 | G2_CURRENT_LATEST | 2026-11-17 | `afae9f500d95611a` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_總藍圖_r2.md` | 663 | 99212 | G2_CURRENT_LATEST | 2026-11-17 | `2901328286c2d3c0` |

<!-- /ALL_680_SOURCE_INDEX -->
