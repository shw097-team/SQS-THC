# SQS-THC 升級版研究整合報告

## 以 Phase 1 AES/CKRS 研究為主角度，結合【3】升級規劃的完整升級、修補與擴充

> **報告日期**：2026-12-25（Asia/Taipei）
> **任務**：`SQS-THC-AES-UPGRADE-20261225`
> **主角度**：`research/aes-ckrs-loop-sqs-thc-2026-12-25/ckrs/research-report.md`（Phase 1 封存）
> **主標的**：`source/歷史資料庫/【3】升級規劃`（R3；65 files / 22.18 MB / 212,468 lines）
> **控制棧**：AES `1.0.0` / AMBP `2026.12.23-r14` + CKRS `0.7.0`（live binding `VERIFIED_READBACK`）
> **Claim ceiling**：`CORPUS_RESEARCH_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`。
> 所有 AES/CKRS local receipts 均為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`；
> 非 host attestation、production、live trading、broker write、正式 release 或外部獨立認證。
> **初始前提**：依授權，`SWOF`、`FHS` 均視為尚未實作、無證可行的基座/技術；其需求
> 一律改寫為 AES 全棧/全內鏈，或已查核之外部工具。R3 的 `AUTHOR_DESIGN_ONLY`、
> `NOT_OBSERVED`、`NOT_RUN`、`HOLD`、`UNBOUND` 不得被本報告升格為 PASS。

---

## 1. 執行摘要

1. **Phase 2 的升級主線不是改寫金融核心，而是把 R3 的四階段/PLP/WnM-B 規劃接上 AES 全棧控制面。**
   R3 方案明確採單一產品主根、四個交付 PH（PH01–PH04）、三個正式候選 Baseline
   加一個 `BL-01S-PROPOSED` Gate、PH00 Foundation Fit；金融真相仍由原 SQS 五 Kernel/
   原 R02/R09/R00/R13 等持有（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L33-L40,L145-L158`）。

2. **R3 最新主線為 2026-11-15 r4 微重構藍圖/方案；Phase 1 另引 2026-11-21 R6 SST_PLP r2，日期較晚且屬另一條來源/軸。**
   Phase 2 以 Phase 1 為主角度並列整合，**不以 r4 覆寫較晚的 R6 七根/Exit 方向**。
   r4 自標 `AUTHOR_DESIGN_ONLY`、`original_reader_ack: NOT_OBSERVED`、`native_host: NOT_PROBED`、
   `independent_checker: NOT_RUN`、`release: NOT_GRANTED`、`financial_order: DENY...`
   （`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1-L25`）。
   它補上 Phase 1 之前沒有的 PH00 Foundation Fit、五窄腰明列、`WnM→B` 分包、
   Hermes v0.23.1 目標、17 技術區塊、440/513/54/378 的 explicit crosswalk 與 G0–G10 施工順序。

3. **Phase 1 的「五窄腰為 GAP」已被 R3 修補，但仍是作者端設計陳述。**
   R3 r4 明列「語義五窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、
   Evidence/Reconciliation」，並強調五 Kernel 與五窄腰不是一對一微服務
   （`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L103-L126`；
   同見 `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63`）。
   Phase 1 的「R2 無 literal、R6 兩份文件列法不同」仍為真，因此應從 `GAP-HOLD` 升級為
   「R3 design-level 五窄腰已具名，但原 Owner/Reader 未簽」。

4. **FHS 在 R3 有兩種必須分開的軸：五個 Typed Seam（S1–S5）＋ Phase 1 的七個影響根。**
   R3 方案 §04.3 定義 FHS S1–S5：S1 Source/Intent→PI、S2 PI→PD/ECP/TQAEP、
   S3 PLAN/Policy→HGK Admission、S4 HGK Work→Runtime→World、S5 Raw/Oracle→Checker/Publisher
   （`...方案_2026-11-15_r1.md:L243-L253`）；r4 另列 FHS L0/L1/L2、GENIE WM/B、Host 等
   Foundation 消費（`...藍圖_r4.md:L128-L140`）。Phase 1 的 `startup/build/CI/profile/runtime/
   GENIE/DEV-admission` 七根是另一種影響域軸；兩者不是同一命名空間，應做正交 crosswalk，
   不得再互相取代或說「七根證明五 seams」。

5. **升級版以 AES 1.0.0 取代 FHS 的 PH00/工程硬依賴與 SWOF 的八 Ports 工程需求。**
   FHS S1–S5 對應 AES GoalCard/KCKR OutcomeContract、PlanRevision/Blueprint Compiler/FDE、
   HostReceipt/LaneMatrix/activation、DispatchTicket/ExecutionGrant/EffectAttempt、
   CKRS evidence/challenge + AES reviewer/acceptance receipts；FHS 七根對應
   startup/build/CI/profile/runtime/GENIE/DEV-admission 的 AES 控制鏈。原 R02/R09/R00/R13/R16/R18
   與 SBL/HGK 正式權威仍保留，不因 AES 取代工程基座而移轉。

6. **R3 是 Hermes v0.23.1 Native-first，但本研究升級為「AES Native-Codex-first + Hermes optional UI adapter」。**
   R3 的 Hermes Pin 只是 design pin：`DESIRED_VERSION→DOWNLOADED_ARTIFACT→INSTALLED_BINARY→
   LOADED_RUNTIME→ACTUAL_INVOKED→ORIGINAL_CONSUMER_QUALIFIED` 六分；`native_host` 未 probe
   （`...藍圖_r4.md:L159-L174`；`...方案_2026-11-15_r1.md:L284-L300`）。AES 1.0.0 在本輪已通過
   doctor 並有 Plan/Lane/Grant/Activation local receipts，因此應作主控制面；Hermes 只在真
   Host probe 合格後作 UI/可選 adapter，不得成必要硬依賴。

7. **`WnM→B` 是 R3 最重要的需求升級，但不能變成第二 scheduler/第二 PIPD。**
   用戶明確問 W 包是否對 Agent/Token 過大，要求每 W 下規畫 B；方案採「每 W 必評估 B，
   一般 2 批，小/不可分割可 1 批，中/高風險 3–6」，B 由 FUO/Owner/WriteSet/Effect/Oracle/
   Rollback 決定，`W` 需有完整 Requirement Coverage、Batch Registry、整合 Oracle、Receiver
   （`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L9-L20`；
   `...方案_2026-11-15_r1.md:L365-L415`）。在 AES，W 對應 PlanRevision 的 phase/checkpoint，
   B 對應 bounded task + LaneLease/Grant + CKRS dynamic DAG slice；Native Codex 仍是唯一 scheduler。

8. **R3 的 440/513/54/378/199/101/42 是正交分母，不是服務或安裝清單。**
   `7 Primary Kinds = 1+39+94+16+18+12+19 = 199`；ICT/SMC 35/28/19/19=101（另有 34/35 roster gap）；
   MS-CEP 7×6=42；技術身份 `43+24+62+257+54=440`；加 73 workflow routes = 513；
   54 Golden + 378 Tool×Kind；另有 18 BASE、34 Legacy（18 PI+16 PD）、37/43 WP、FHS 22 WP/36 edge。
   R3 方案明言這些是不同 namespace 的設計登錄分母，不可相加為部署數
   （`...方案_2026-11-15_r1.md:L183-L195`；`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L5-L13`）。

9. **R3 技術選型保留「金融/資料/方法真相 + 薄 adapter + 最大化外部輪子」，但需要以 AES TRC 再准入。**
   17 技術區塊中，SQLite WAL/FTS5、DuckDB/Parquet/Arrow、Python/Pydantic/JSON Schema/uv、
   pytest/Hypothesis/Ruff、OpenSpec 作 view、MLflow/Qlib 條件式、GitHub Actions/OCI 供應鏈等
   可保留作外部工具；Hermes Host 不是必要上游，Temporal/Restate/Kafka/Redis/K8s/Neo4j
   不應作單機預設（`...技術選型...升級藍圖.md:L52-L70`；`...藍圖_r4.md:L178-L202,L224-L229`）。
   外部工具必須經 AES TRC/SBB（version pin、license、probe、consumer、ProviderOFF、rollback）；
   `AES loop audit` 的 packaged runtime 失敗已如實保留，不冒充 TRC live PASS。

10. **升級版完整結論：保留 SQS 金融主權 + 採納 R3 的結構化升級資產 + 以 AES 作薄控制/證據平面 + 外部工具作可退 adapter。**
    建議執行 `U0 邊界凍結 → U1 R3/AES crosswalk → U2 PH00/FHS S1–S5 取代 → U3 WnM/B 施工包 → U4 AES+CKRS 整合 → U5 17 區塊工具 TRC → U6 真 Repo/Host late binding → U7 獨立 R16/R18/Release`（與 §12.2 表一致；舊 Phase 1 `W0–W6` 與 R3 `G0–G10` 僅為 lineage，不再作現行施工 wave 名）；
    在此之前全部維持 `AUTHOR_DESIGN_ONLY / TEST_ENV_ONLY`。

---

## 2. 研究範圍、方法與證據等級

### 2.1 授權 corpus 實際規模

| Root ID | 檔案數 | Bytes | Lines | CJK chars | 角色 |
|---|---:|---:|---:|---:|---|
| `R3_UPGRADE_PLAN` | 65 | 23,260,953 | 212,468 | 1,514,240 | 本次主標的 |
| `R0_PRIOR_RESEARCH` | 112 | 4,179,417 | 107,693 | 206,637 | Phase 1 主角度 |
| `R6_SWOF_ARCHIVE` | 71 | 70,519,686 | 391,063 | 3,188,552 | 二級連續性核對 |
| `R1_SQS_THC` | 102 | 127,592,641 | 845,324 | 8,161,442 | 二級連續性核對 |
| `R2_DESIGN_INTENT` | 314 | 55,830,316 | 445,018 | 2,253,114 | 二級連續性核對 |
| **合計** | **664** | **281,383,013** | **2,001,566** | **15,323,985** | unique SHA 619、duplicate SHA groups 41 |

完整檔案/SHA/lines/首次標題/關鍵詞見 `evidence/corpus-inventory.json`、
`evidence/corpus-map.md`。全量是 metadata/hash/keyword map，非逐行語義 PASS。

### 2.2 方法與動態 DAG

1. **AES 1.0.0 + CKRS 0.7.0 重掛載與 doctor**：`aes doctor --ckrs-root` 回
   `VERIFIED_READBACK`；`ambp_revision=2026.12.23-r14`，CKRS tree pin
   `25df2984…e8a7a`。
2. **Goal → Plan → TASKS**：新建 `SQS-THC-AES-UPGRADE-20261225` GoalCard、
   PlanRevision（T01–T12）、4 條 disjoint read-only lanes（3 來源/技術 lane + 1 fresh verifier）
   與對應新 worktrees；Main 是唯一 canonical writer，lane 只作 bounded research/verification。
3. **CKRS brief / O0–O8 動態 DAG**：12 個 requested dimensions；O1 做 12 個 scoped
   exact-lexical ledgers（R3 + Phase 1 baseline）；O3 三路深讀；O4 以嚴格 report-audit
   找缺口，必要時 O1b/O3b；O6 因 claim ceiling、FHS/SWOF 取代、工具母數及決策翻轉風險
   triggered；O7 才寫唯一 canonical report；O8 在 audit/manifest 後關閉。
4. **R3 65 檔全量 inventory**：先看 headings/frontmatter 與章節索引，再深讀核心藍圖/方案/
   設計討論；不以關鍵詞字數當語義判決。
5. **Phase 1 baseline 對照**：逐段比對前輪報告的 FHS 七根、五窄腰 gap、SWOF 八 Ports、
   三來源邊界，產出 `patch/phase1-to-phase2-delta.md`。
6. **外部工具查核**：本 session 的 live `web_search` 只回傳 OpenSpec / Temporal / MLflow
   3 個主題之公開官方文件摘要（lane l2 `WEB-U2-01..03`）；其餘 DuckDB、SQLite WAL、
   Hypothesis、GitHub Actions、XQ/XScript、skfolio/MAPIE 為 R3 文件已記之
   official URL（`R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH`，`WEB-R3-01..06`），
   不是 fresh 查核；Restate、pytest、Arrow 等未查核，保留 `GAP-WEB-01`。全部只作
   版本/採納補充，不能升格 Host/Runtime Qualified（`tools/external-tool-evidence.md`）。
7. **AES/CKRS receipts**：CKRS ledger-summary/report-audit/manifest-verify、AES bind-ckrs-v050/
   orchestrate activate/grant/verify-grant，以及 GitHub push/readback；全部 `TEST_ENV_ONLY`。

### 2.3 證據等級

| 等級 | 定義 | 本次例 |
|---|---|---|
| L0 | 檔案存在/SHA/lines/metadata | 664 files inventory |
| L1 | 原文明文、精確 locator，只代表文件主張 | R3 r4/方案/4stage locators |
| L2 | 多文件相互支持/衝突 | 五窄腰、FHS S1–S5、17 區塊、WnM/B |
| L3 | 本次實際在授權環境操作且有 receipt | CKRS DAG/audit/manifest、AES doctor/activation/grant、web search 查核 |
| L4 | 真 runtime/真 host/獨立 checker | **未達**；R3 `native_host NOT_PROBED`、`independent_checker NOT_RUN` |
| L5 | production/外部簽章/release | **不宣稱**；`release NOT_GRANTED`、`FIN_ORDER=DENY` |

---

## 3. 用戶原始意圖（original_intent）

### 3.1 升級後仍不變的原始意圖

R3 與 Phase 1 共同維持：「以 SQS-THC 為唯一金融產品，台股當沖 ICT/SMC 的
資料/方法/情境/風控/人工/執行/真實對帳/研究為一體；不要第二金融 Kernel、第二 Risk
Governor、第二交易 SSOT、定義 XQ UI 為 Broker 真相、讓 AI 取代真實 R00/R09/R16/R18。」
（Phase 1 報告 C01/C10；R3 `方案_2026-11-15_r1.md:L145-L158`；`...藍圖_r4.md:L35-L42`）。

### 3.2 R3 新增/強化的用戶升級意圖（直接討論原話）

| 意圖 | 用戶直接問題/要求 | R3 落地 |
|---|---|---|
| 先修鏈路/阻斷/治理過重，避免 MVP 前先堆全套發行治理 | 「是否要先大致修補這些問題…利於後續規劃 SQS-THC_MVP→…」；「治理過重、不適合全自動化執行、無法 Native E2E…」 | 微重構藍圖、PH00–04、兩條 FUO、3 BL+Proposed、最小修改半徑（`...方案_2026-11-15_r1.md:L33-L52`） |
| MVP 不可過度縮水/過度延後 | 「是否縮水太過度?或是延後太多項目?是否有和目前FHS匹配?」；檢查低阻力/短工期/高必要性項目被砍 | 4-stage 全分母、F01–F16、PH01 兩個 E2E 都要真有成果（`...方案_2026-11-15_r1.md:L110-L193`） |
| 最大化重用外部輪子、減少自造 | 「哪些設計、基礎設施、產品、技術…可大幅整合導入 HERMES/CODEX/外部開源…避免自造輪子」 | 17 技術區塊、Use-before-Build、Fit/Gap、NoFit/Exit、440/513 母數（`...技術選型...升級藍圖.md:L36-L70`） |
| 單人非工程 owner 的 Native E2E 自主閉環 | 「MVP能力必須支援…全AI方式 Native E2E＜自主執行閉環、無人值守高自動化＞」，自探索→自設計→自實作→…→自驗收/交付，單人只關鍵介入 | G0–G10、Hermes Native-first、Graduated Autonomy Three-Lane、max 3 workers（`...方案_2026-11-15_r1.md:L957-L1008`；4stage `L1042-L1051`） |
| W 包過大，需 B 批次 | 「PLP_W0~Wn 的波次實作執行控制包…是否過於龐大?是否要在W下再規畫B批次…輕負擔和TOKEN」 | `WnM` unique wave contract + `Wn-Bm` batch control；每 W 必評估、一般 2 B、可 1/3–6（`...微重構升級_討論.md:L15-L20`；`...方案...:L365-L415`） |
| Hermes v0.23.1 對齊但不失主權 | 「目前SWOF決定使用Hermes v0.23.1…微重構升級與技術選型是否也要對應調整?」 | Hermes 0.23.1 design pin、六分狀態、Host pending、不因其版本改金融/治理權威（`...方案...:L119,L284-L300`） |
| 不升 SWOF_SQS-THC 內部基建而迷失產品 | 「本次討論都是討論PLP產出與執行的規劃，並非在升級SWOF_SQS-THC內部基礎設施」 | PLP 是規劃 read-through Project Master，不改五 Kernel/金融真相（`...藍圖_r4.md:L103-L155`） |

### 3.3 非目標（升級版必須明確保留）

1. 不建第二金融 Product/Kernel/Writer、第二 Broker SSOT、第二 Risk Governor、第二
   PIPD Compiler、第二 FDA Router、第二 scheduler/queue、第二 proof platform
   （`...技術選型...升級藍圖.md:L11`；`...方案...:L38`）。
2. 不把 R3 的 `440/513` 當成要部署 513 個套件；不把 199 Native 當 199 服務。
3. 不把 Agent、Kanban、Prompt、RAG、UI、Paper、CI green、hash、文件存在升格
   R00/R09/R13/R16/R18 或 production/release。
4. 不做 Live broker write / production / remote release；`FIN_ORDER=DENY`（除另行完整
   原金融授權）；本輪只研究/文件/本地 receipts。
5. 不以新的外部工具熱度、GitHub stars、單一網頁或 AI 對話取代原 Owner/Reader/法律/
   數據權利。

---

## 4. 設計與升級原意（design_intent）

### 4.1 R3 的單一產品與四階段

R3 方案與 r4 均定義「單一產品主根、PH01–PH04、三個正式候選 BL 加一個
`BL-01S-PROPOSED` Gate、PH00 Foundation Fit；PH01–04 是同一產品 Parent+Delta」：

| Product PH | Baseline | 最低 FUO / 必要邊界 |
|---|---|---|
| PH01 | BL-01 `SQS-THC_MVP` | 有權資料→FiveClocks/PIT→Context→ICT/SMC→Scenario→R09→NoTrade 或 Paper/Replay→可重開報告；另有工程 Native E2E；`FIN_ORDER=DENY` |
| PH02 | BL-01S-PROPOSED `SQS Standalone Complete` | SWOF_OFF 下 SQS 自有六 WF/18 phase/MS-CEP/四 Storage Plane/XQ 適用；`S2-CORE-OFFLINE`、`S2-XQ-QUALIFIED`、`S2-OVERALL` 分三 Gate，未經 Owner 不當正式 Baseline |
| PH03 | BL-02 `SWOF_SQS-THC_MVP` | 8 個 SW-01..08 read-only Shared Ports 的 On/Off 增益；相同 Dataset/PIT/Cost/OOS；SWOF_OFF 仍保持 SQS 核心 |
| PH04 | BL-03 `SWOF_SQS-THC Full` | 正式適用產品/風控/研究/運維/DR/Legacy/R16/R18；完整版≠券商 Live |

（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L48-L59`；
`...4階段版本_全域整合工程藍圖.md:L35-L43`；`...方案_2026-11-15_r1.md:L145-L160`）

PH00 是 Foundation Fit，不是第五個產品 Edition：它以 FHS vNEXT L0/L1/L2 的
Source/Capability/Consumer/Repo/Host 適用性為視圖，不把 FHS W0 或 GENIE PH00 當
SQS 已完成；只對欠 FHS 能力的具名 B 設 `BLOCKED_BY`（`...藍圖_r4.md:L128-L140`；
`...方案...:L225-L241`）。本升級將 PH00 的 FHS 消費替換為 AES capability/foundation contract。

### 4.2 五個 Kernel 與五個語義窄腰

R3 明確分開：

- **五 Kernel（邏輯責任，不是五微服務）**：Financial Contract (`fsdt`)、Temporal/PIT
  FiveClocks、Knowledge/Provenance、Harness/WorkOrder/Receiver、Capability/Qualification。
- **五語義窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、
  Evidence/Reconciliation。
（`...藍圖_r4.md:L126`；`...4階段版本...:L63`；`...方案...:L154-L156`）

此點是對 Phase 1 報告的正式 patch：Phase 1 曾記錄 R2 無 literal「五窄腰」、R6 DOC-00
與 DOC-16 列法不同；Phase 2 應升級為「R3 design-level 五窄腰有明確五列，但原 Owner/
Original Reader 仍未簽，R6 舊列法保留為血緣」。

### 4.3 WnM 與 B 批次：唯一 W 聚合，B 為 bounded 執行包

`WnM` 是唯一 W 級聚合主包，必須含完整 Wave FUO、Requirement Coverage/OriginalID/NEG/
Oracle、架構差額、Batch Registry/DAG、ECP/WorkOrder 映射、整合測試、Evidence/Checker/
Publisher/Rollback/Resume。`Wn-Bm` 是 B 級最小執行包，含受影 Source、WorkOrder/ECP、
局部 POS/NEG、Scope/WriteSet/Repo/Host、OperationID、Recovery、Result（`...方案...:L365-L415`；
`...藍圖_r4.md:L231-L295,L361-L429`）。

B 分割公式：`B ≔ (單一 FUO 或不可拆 Outcome) ∩ (單一 Owner/Effect/Permission/
WriteSet/Repo/Oracle/Recovery)`；每 W 必評估，通常 2 批起，真正不可分割可 1 批；
中型 3–4、複雜 5–6 是初始建議，非 schema 上限；超過 6 先檢查是否應拆 W，不強迫空 B。
每 B 只買必要 Source Slice，量測 Input/Total Tokens、重讀 bytes、退回次數、Oracle 缺陷率、
rework、復原時間；若 B 提升整合成本，退 1B 或縮 W（`...藍圖_r4.md:L286-L295`；
`...方案...:L399-L415`）。

### 4.4 同一金融產品、兩條不可互代的閉環

- **金融 Loop-F**：Rights/PIT→Context→ICT/SMC→Hypothesis/Scenario→R09→NoTrade/Paper/
  Replay→Evidence Report。
- **工程 Loop-E**：Intent→原 SBL/PIPD→原 HGK WorkOrder/ECP→Runner/Codex→真 Build/Test/
  Readback→原 R16→原 R18。
兩者 PASS 不可互相抵銷；DEV ECP 不授 FIN_ORDER，Paper 不代表 Broker Fill
（`...方案...:L155-L158`；`...藍圖_r4.md:L433-L465`）。

### 4.5 R3 文檔世代與反覆修補

- **2026-09-18**：`SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md`；早期 SWOF-F/GENIE 融合。
- **2026-10-07/10-16**：外部輪子抽取、SWN-AQTDT×MS-CEP FULL_REPAIR、7 Primary Kinds projection。
- **2026-11-05**：4-stage 全域整合工程藍圖 r2；PIPD 微重構、MVP 討論。
- **2026-11-06**：技術選型/外部輪子藍圖 r2（Hermes v0.22.5、17 blocks、440/513）。
- **2026-11-15**：r4 微重構藍圖 + 整合方案 r1（Hermes v0.23.1 target、WnM/B、PH00 Foundation、五 seams）。
- **2026-11-21**：R6 `SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`（Phase 1 基線；日期較晚、屬 R6 軸，與 R3 r4 並列，不互相覆寫）。
- **2026-12-25**：本 Phase 2 研究以 Phase 1 AES/CKRS 結果重新整合，提出 AES-first 升級。

---

## 5. 升級版需求、痛點與目標（requirements / pain_points / goals）

### 5.1 升級版需求族（REQ-U）

以下 REQ-U 為 Phase 1 REQ-01..22 的升級/擴充；括號為增量來源。

| ID | 升級後需求 | 必要 POS/NEG | 來源 |
|---|---|---|---|
| REQ-U01 | 單一產品主根與四個交付 PH；PLP 不改金融核 | 第二金融 Writer/第二 Product→DENY；PH00 不當 Edition；PH02 BL-01S 未核只 Proposed | r4 L48-L59；方案 L33-L40 |
| REQ-U02 | 保留五 Kernel 與五窄腰，責任分離不變 | Kernel/waist 不一一對應微服務；缺任何 waist 或把 Kernel 當 service→HOLD | r4 L126；4stage L63 |
| REQ-U03 | PH00 Foundation Fit 使用者是 SQS，不依賴 FHS 全產品完工 | FHS W0 完成≠SQS PH01；缺 Consumer ACK 只局部 `FHS_PORT_UNBOUND` | r4 L128-L140；方案 L225-L241 |
| REQ-U04 | FHS S1–S5 五 Typed Seam 保留原 ABI 並做正交 Crosswalk | S1≠本地 S1；S1–S5 與七根不得混同名；未 ACK→HOLD | 方案 L243-L253 |
| REQ-U05 | WnM 是唯一 W 聚合主包；B 為 daily bounded 執行包 | 不可只有 W 目錄；B 不能拆散 atom/Effect；每 W 必評估 B 但不強制空 B | r4 L275-L295；方案 L365-L415 |
| REQ-U06 | 每 B 最小 ReadSet/Scope/Effect/Owner/Oracle/Recovery/Evidence | B 需完整可消費，不能超 Scope/超 Token；W 全部 B Done 不自動 W PASS | r4 L361-L429 |
| REQ-U07 | 兩個獨立 FUO：金融 research/Paper/Replay 與工程 Native E2E | CI-only/CLI demo 不代非工程新手 UX；NoTrade 是合法成功 | 方案 L141-L158 |
| REQ-U08 | 金融真相與原 R02/R09/R00/R13/R16/R18 主權 | AI/GUI/RAG/Swarm 改寫 veto/fill→DENY；Paper≠BrokerFill | 方案 L155-L158；r4 L431-L480 |
| REQ-U09 | 五時鐘/PIT/Rights/RuleSnapshot/Five Clocks 全鏈 | future/unclosed/rights revoked/current rule 改過去→LOOKAHEAD_REJECT/RIGHTS_DENY | r4 L450,L5739；4stage L158 |
| REQ-U10 | 440/513/54/378/199/101/42/34 Legacy/37-43 WP 原身份不可壓平 | 不可把 count 當服務數/安裝數；不可加總不同 namespace | 方案 L183-L195；技術選型 L11 |
| REQ-U11 | 原 30 DOC/199/101/42/440 等逐 identity 追蹤，不用摘要代替 | 刪任一 ID/Child/NEG→TRACE_HOLD；不造新 P1/P2 | r4 L504-L548,6493-6524；方案 L39 |
| REQ-U12 | 17 技術區塊 Use-before-Build + Fit/Gap + NoFit/Exit | 未 pin/license/probe/consumer/ProviderOFF→HOLD；外部熱門不能當 admission | r4 L178-L229；技術選型 L52-L70 |
| REQ-U13 | Native-first 但不是 Swarm-first；先單 worker，平行需 disjoint | 同 WriteSet/共用 Lease/多 Agent 投票改風險→DENY；不自動全 Kanban | r4 L165-L176；4stage L1042-L1051 |
| REQ-U14 | Hermes v0.23.1 pin 狀態六分，Host 未觀測只 PLAN/DRAFT | tag 當 installed/actual served→HOST_PENDING；升級不得破金融 ABI | r4 L159-L174；方案 L284-L300 |
| REQ-U15 | SBL `integrations/pipd/` 是 R3 聲稱的當前 PIPD canonical；PLP/AES 僅 read-through/projection | Sidecar 自稱 canonical/PIPD Compiler→HOLD；仍需當期原文 Reader | r4 L147；方案 L259 |
| REQ-U16 | AES 全棧作工程控制面：Goal/Plan/Lane/Grant/Effect/Review/JIT | 第二 scheduler/queue/daemon 或 AES 當金融 Writer→DENY；未授權 scope→DENY | AES 1.0.0；本升級 |
| REQ-U17 | CKRS 產出可追溯研究/證據/反證/動態 DAG/manifest | 檢索 hit/hash/單頁網頁不得升 semantic/runtime PASS | CKRS 0.7.0；本輪 |
| REQ-U18 | 以 AES TRC + 外部工具查核取代 R3 Hermes/440 全依賴 | TRC packaged `FAIL_CLOSED` 必保留；不可宣已全部工具 qualified | AES audit receipt；web |
| REQ-U19 | Phase 2 report 要覆蓋 12 維度與 R3 65 檔 strict coverage | 缺維度/假 locator/未覆蓋→report-audit fail，O4 gap | CKRS |
| REQ-U20 | 所有 W/B/AES 工作要有 Stop/Resume、UNKNOWN reconcile、Rollback | UNKNOWN 盲重試/無 LastGood/偽原子跨庫→HOLD/DENY | r4 L467-L491；4stage L982-L992 |
| REQ-U21 | 任何新工具/服務需量測效益 > 維護成本，OEI 硬項為 0 | 第二 canonical writer/duplicate scheduler/finance source >0→ARCHITECTURE_HOLD；第二 DB/Graph 未證前不預設 | 4stage L1601-L1608；r4 L224 |
| REQ-U22 | 正確聲稱：AUTHOR_DESIGN_ONLY→TEST_ENV_ONLY→真 Host→R16/R18→Release | 設計 PASS/CI/hash/Tag/AI consensus 升格→claim violation | R3 frontmatter；AES/CKRS 限制 |
| REQ-U23 | 外部 web 工具以官方/原 repo 證據記錄 URL、查詢日、可退 | 單一 mirror/星數/截圖宣合格→UNVERIFIED；ai 建議非 Owner | CKRS rules；web evidence |
| REQ-U24 | privacy/security/rights/secret 邊界 | Secrets/Broker creds/個資入 Chat/LLM/CI log→DENY；來源 prompt injection 當資料 | r4 L155；Phase1 limits |
| REQ-U25 | 遷移/legacy/版本可逆、只有 affected cone 失效 | 全部重蓋章/無差別重跑/提前 archive Legacy→ROLLBACK_HOLD | r4 L491；4stage L1459,L1505 |

### 5.2 R3 升級痛點（Phase 2 增量）

| 痛點 | 具體失敗 | 證據/推論 |
|---|---|---|
| P2-01 巨型 W / Token 膨脹 | 整 W 都塞給 Agent，Context/重讀/Token 超限；B 太少 vs 太多都傷 | 討論 L15-L20；方案 L114-L121 |
| P2-02 W/PH/Stage 名稱碰撞 | `W0` 同時是 PLP/PIPD/SQS upgrade/L1/financial week/FHS/GENIE，造成錯誤 Gate | r4 L257-L273；4stage L82-L94 |
| P2-03 過度治理/過早全產品發行 | 把每任務要求當 Release，治理成本壓過 MVP/FUO | 討論 L14、L672-L677；4stage L1601-L1608 |
| P2-04 工具清單膨脹 | 440/513 被當 513 安裝或工具名錄，HARD 被降 OPTIONAL | 技術選型 L11,L52-L70；方案 L130 |
| P2-05 假 Native/假 Host | Hermes tag = installed、Kanban Done = WorldDone、Plugin ESM 未 load | r4 L159-L174；4stage L1053-L1056 |
| P2-06 FHS/SWOF 未做卻當基座 | PH00 等 FHS S1–S5/Genie WM/B，但 FHS L0-L2 只設計、SWOF W1-W5 未派發 | 4stage L23-L31；r4 L29,128-140 |
| P2-07 多重 PIPD/Writer 競爭 | PLP、SBL integrations/pipd、Sidecar、OpenSpec 可能被當不同 Canonical | r4 L147；方案 L259 |
| P2-08 母數/身分 34–35 缺口 | ICT35 宣稱但表列 34，Tool 54/378/440 易重複或漏 | 方案 L188,L190-L192；4stage L1588-L1598 |
| P2-09 證據層偷升格 | 文件/作者測試/論文/搜尋結果被當 runtime/production/checker | r4 L38；4stage L18 |
| P2-10 參考實作過度耦合外部 Host | Hermes v0.22.5/0.22.7/v0.23.1 版本漂移，Host 未 probe 即寫死流程 | 技術選型 L39/L57；4stage L1054；r4 L159-L174 |

### 5.3 升級目標（可觀察）

| 層 | 升級後目標 | 驗收判準 | 不可越界 |
|---|---|---|---|
| G-U1 產品主權 | 單一產品根 + PH00–04 + 3 BL/1 Proposed | 每個 PH 有 Baseline/Parent/Delta/FUO/HOLD；金融 Writer 不變 | 不把 PH02 變第四正式版 |
| G-U2 研究可讀/可追 | 12 維度 + R3 全部 65 檔引索；AES/CKRS receipts | strict report-audit、evidence axes、manifest verify | 不宣 100% 逐行深讀 |
| G-U3 WnM/B 可施工 | 每 W 有完整覆蓋；每 B 可單獨讀/測/回滾 | Batch Registry、B Control Card、來源切片、Token metrics | 不建第二 scheduler/queue |
| G-U4 工程控制 | AES Goal/Plan/Grant/Effect/Review 與 W/B 對接 | PlanRevision、Grant/Lease、EffectAttempt、acceptance | 不取代 R09/R13/金融 |
| G-U5 風險/金融安全 | 原控制不降級，不因外部工具/Agent 自動化放寬 | R09/R00/R13/R16/R18 invariants；NoTrade 合法 | Live/Production 不聲稱 |
| G-U6 工具精簡 | 17 區塊 Fit/Gap、TRC、外部查核；OEI 硬項 0 | pin/license/probe/consumer/rollback；未證→HOLD | 440/513 不當安裝清單 |
| G-U7 完整交付 | 全部研究/證據/腳本/回執上傳並遠端讀回 | GitHub HEAD + 關鍵檔 SHA 一致 | local 只到 TEST_ENV_ONLY |

---

## 6. 功能與母數（functions）

### 6.1 產品功能 F01–F16（R3 方案）

R3 方案用 F01 首次啟用/安全狀態、F02 Rights、F03 FiveClocks/PIT、F04 市場規則/交易日、
F05 Context/Universe、F06 ICT/SMC、F07 Scenario/反例、F08 R09/NoTrade、F09 Paper/Replay、
F10 可重開報告、F11 真 Repo E2E、F12 SWOF Shared ABI、F13 MS-CEP/SWN-AQTDT、F14 Durable/
Provider-off、F15 台股全日/XQ/XS、F16 SRE/Release/Exit 覆蓋全部 PH 與負例
（`...方案_2026-11-15_r1.md:L160-L181`）。

### 6.2 正交母數（不可相加）

| 母數 | 數量/含義 | 本次立場 |
|---|---|---|
| 七 Primary Kinds | PRODUCT 1 + CAPABILITY 39 + ARTIFACT 94 + COMPOSITION 16 + LIFECYCLE 18 + PLATFORM 12 + RUNTIME_UNIT 19 = 199 | 保留原 identity/namespace，不是 199 服務（r4 L616-L864；方案 L187） |
| ICT/SMC | 35 Objects + 28 Modules + 19 Workflows + 19 Grammars = 101 | 原文有 34/35 roster gap，列 CR（方案 L188；4stage L1588-1598） |
| MS-CEP | 7 relation × 6 fitness = 42 觀測 | 每格有 MethodVersion/Oracle/POS-NEG，非 42 風險判決（4stage L961；方案 L189） |
| 技術槽 | ECP_TECH43 + NOBJ24 + DCCF62 + GLOBAL_TECH257 + TOOL_R2_TECH54 = 440 | 具名技術/方法身份，非部署數（方案 L190；技術選型 L11） |
| 513 | 440 + 73 SWOF workflow routes | 正交於產品 199，不可再相加（方案 L191） |
| 54 Golden / 378 Kind | 工具 Golden POS/NEG/EDGE/SEC 與 Tool×PrimaryKind 差異化 | 是驗收/適用性分母，不是安裝數（技術選型 L13,L2110-L2547） |
| 六金融 WF / 18 phase | WF-01..06；週 W0–W8、日 D0–D8 | 金融時序；不可與工程 W/PIPD W0 混（4stage L1006；r4 L269-271） |
| 18 BASE / 34 Legacy | 18 Brownfield 基座；18 PI + 16 PD 歷史包 | Shadow/Parity/Owner Adoption 才退場 |
| 工作件事 | SQS Upgrade 37 WP、L1 Master 43 Proposal、FHS 22 WP/36 Edge | 不同 namespace，多對多 crosswalk（4stage L82-94） |
| 17 技術區塊 | Host/Codex/PIPD/Skill/Python/Local state/PIT/Numeric/Experiment/Knowledge/UX/CI/Agentic CI/XQ/Finance/SRE/Supply | 是選型邊界，不是 17 個服務（r4 L178-202） |

### 6.2A 440/513/54/378 的逐列審計（lane-l2 增量）

- **440 五 namespace**：`ECP_TECH43=43`、`NOBJ24=24`、`DCCF62=62`、
  `GLOBAL_TECH257=257`、`TOOL_R2_TECH54=54`，合計 440；唯一鍵是
  `原 Namespace::原 ID`，不是 440 個不同軟體包。DOC17 初選欄逐列實數：
  `REUSE_SELECTED=209`、`DEFER_WITH_TRIGGER=126`、`RESEARCH_ONLY=62`、
  `ADAPT_WHEEL=43`；440 列狀態均帶 `DESIGN_DECISION_NOT_INSTALLED`
  （`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1109,L1110-L1111,L1157-L1159,L1185-L1187,L1251-L1253,L1512-L1514`）。
- **440 的 Requiredness/action 異質**：ECP_TECH43 有 18 列 `HARD`
  （Python/Pydantic/JSON Schema/pytest/Hypothesis/Parquet/DuckDB/MLflow/Qlib/
  OTel/GitHub Actions/CODEOWNERS/SBOM/Attestation/SLSA/Sigstore/OpenSSF/XQ-XS）；
  全表 action：`NO_INSTALL_UNTIL_NAMED_NEED=237`、`EVAL_ONLY_PENDING_ECP_NEED=142`、
  `REUSE_EXISTING_FIRST__PROBE=40`、`HARD_SOURCE_OBLIGATION__FITGAP_OR_OWNER_CR=18`、
  `BASE_REQUIRED__PROBE=3`。`HARD` 是來源義務，不等於今天安裝。
- **513 = 440 tools + 73 SWOF workflow routes**：73 routes 全部 `ADAPT_WHEEL`，
  `ROUTE_ONLY / WF293_CHILD_ID_UNBOUND / NO_FIN_EFFECT`（技術選型 L1570-L1572,L1975-L2050）。
- **54 Golden**：54 個 `GOLD-D17-TECH-001..054` 全部含 `EXPECTED_NOT_OBSERVED`；
  其中 50 列為 `DESIGN_ONLY / NOT_QUALIFIED`，4 列（`GOLD-D17-TECH-038/040/041/044`）
  為更嚴的 `FINANCIAL_EFFECT_DENY / NO_TRADE`；兩類都不是 runtime pass、原
  TestRunner/Oracle 均未綁定（技術選型 L2110-L2113；lane l4 P2-03 校正）。
- **378 Tool×Kind**：54×7；逐列 `DESIGN_APPLICABLE=181`、`CONDITIONAL=94`、
  `NOT_APPLICABLE_UNTIL_PD=50`、`INDIRECT_ONLY=35`、
  `NOT_APPLICABLE_TO_NATIVE_COMPOSITION=14`、`BLOCKED_EFFECT=4`（L2167-L2170,L2544-L2547）。
- **BASE18×TOOL54=972**：只是候選組合，不是 972 份已驗收 Row；不應建 972 個服務/檔案
  （技術選型 L2548-L2550）。18 BASE RepoPath 多為 `BLOB_UNVERIFIED`、`RepoContext=UNBOUND`。
- **ICT 34+1**：35 Objects 中 34 上游原列 + 1 個 `RouteBackRecord` 候選仍
  `OWNER_RECONCILIATION_REQUIRED`/`CR_ICT_34_35`；PLP r4 CH-13 用
  「34 Upstream + 1 Owner Pending candidate」，不是 35 approved（4stage L1511；r4 L6583）。

### 6.3 階段交付/治理功能

- PH00 Foundation manifest/authority routing/host capability/no-fit/fallback；
- PH01 兩條 E2E（金融/工程）＋可重開報告；
- PH02 standalone offline core / XQ qualified / overall 三分；
- PH03 shared port On/Off 對照與增益；
- PH04 R13/R16/R18/DR/release/rollback；
- 另有 WnM/B 控制、ReadSet/Source Slice、Effect/Permission 分型、Stop/Resume、Reconcile、
  Affected-only requalification（`...方案...:L957-L1008`）。

---

## 7. 技術選型升級與外部工具查核（comparison）

### 7.1 17 技術區塊的升級判決

R3 技術選型（2026-11-06）與方案（11-15）共識：優先順序為
`原有 Owner/BASE → Native 合格能力（R3 Hermes v0.23.1；本升級改 AES Native-first）
→ 已准入 OSS → 薄 adapter → 有 Fit/Gap 的新 package → 有實測收益才新增 service`
（`...技術選型...升級藍圖.md:L52-L70`；`...方案...:L284-L300`）。

| 區塊 | R3 選擇/限制 | Phase 2 AES-first 升級裁決 |
|---|---|---|
| T01 Native Agent Host | Hermes v0.22.5 blueprint vs v0.23.1 r4 target；Pin≠Installed | **AES 1.0.0 + Native Codex 為主控制面**；Hermes 只在真 Host probe 合格後為可選 UI adapter |
| T02 Coding Executor | Codex CLI/SDK bounded runner | 保留；以 AES LaneMatrix/worktree/DelegationReceipt/ExecutionGrant 約束 |
| T03 Spec/PI/PD | SBL integrations/pipd/ + OpenSpec view | 保留原 SBL canonical；AES Blueprint Compiler/CKRS 為 view/evidence，OpenSpec 只 author view |
| T04 TDD/Skills | pytest/Hypothesis/Ruff、Superpowers subset | 保留，作為 Verification JIT/acceptance fixture，不能當 R16 |
| T05 Python/Schema | Python/Pydantic/JSON Schema/uv/lock | 保留並 pin；AES scripts stdlib 優先 |
| T06 Local State | SQLite WAL/FTS5 + Hermes Kanban SQLite | 保留 SQLite/FTS5；AES state.db + CKRS ledger 為控制；不建第二 canonical queue |
| T07 PIT Analytics | DuckDB/Parquet/Arrow + 原 Rights/PIT | 保留，不默升 DuckDB format；AES CKRS/Plan 只讀 evidence |
| T08 Numeric/ETL | NumPy/SciPy/pandas/Polars/TA-Lib conditional | 保留，MethodVariant/Oracle 不變 |
| T09 Research/Experiment | FAR/AMSE/TrialRegistry + MLflow/Qlib conditional | 保留原 Trial 真相；MLflow/Qlib 只條件式，需 TRC/SBB |
| T10 Knowledge/Retrieval | SWNDF + FTS5/BM25；向量/Graph 未證前不預設 | CKRS exact-lexical/QMD optional + locator/evidence；不建第二 RAG SSOT |
| T11 UX/Chart | Hermes SDK + Lightweight Charts/Streamlit conditional | Hermes optional；AES/CKRS 研究報告/read-only WorkSurface；真 UI 需 Host probe |
| T12 GitHub CI | Actions + full SHA lockfiles | 保留作 CI evidence；AES acceptance/verify 仍獨立，CI green≠R16 |
| T13 Agentic CI | gh-aw optional read-only triage | 不設硬依賴；AES tool admission 另審 |
| T14 XQ/XS/FDA | 原 Fabric FDA Router/Lease/7 slots | 保留唯一 FDA Router；AES 不取代 R13/Broker 真相 |
| T15 Finance/Risk | 原 R02/R09/R00/R13 | 不可亂動；AES 不生成/解除 veto |
| T16 Telemetry/SRE | 原 Journal + limited OTel/trace | AES EffectAttempt/Delegation receipts 可作 trace；不建第二 SRE SSOT |
| T17 Supply/Scale | SBOM/Scorecard/SLSA optional, no K8s/Redis/Kafka default | AES TRC + external tool license/probe/ProviderOFF/rollback；scale 另議 |

### 7.2 外部工具 web 查核（fresh 與 R3-secondary 嚴格分開）

搜尋日 2026-12-25；**非** runtime qualification、非 license clearance。本 session 實際
`web_search` 只有 lane l2 執行一次，平台額度只回傳 **3 個主題**：

| 類別 | 工具/主題 | 證據等級 | 來源 |
|---|---|---|---|
| fresh `web_search` 命中（3） | OpenSpec、Temporal、MLflow | `WEB_SEARCH_PUBLIC_SUPPORT` | 平台搜尋摘要＋官方 URL 清單，記於 `lanes/l2-tech-selection/web-evidence.json` 的 `WEB-U2-01..03` |
| R3-secondary 官方 URL（非 fresh 抓取） | DuckDB、SQLite WAL/FTS5、Hypothesis、GitHub Actions lockfiles、XQ/XScript、skfolio/MAPIE | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH` | 授權 R3 文件已記錄之 official URL，本地 2026-12-25 讀取，記於 `WEB-R3-01..06` |
| 未查核 / 額度耗盡缺口 | Restate、pytest、Apache Arrow 等本輪未取得 fresh 結果 | 保留 `GAP-WEB-01` | 不宣稱查到 |

**更正聲明**：先前草稿曾稱「Main 另一次 web_search 補充取得 DuckDB/Restate/Arrow/
SQLite/pytest/Hypothesis」等；該陳述不成立，已刪除。DuckDB/Arrow/SQLite/pytest/
Hypothesis 等僅為 R3 文件所列官方 URL 的 secondary 參照，不是本次 fresh web_search
命中。完整 URL、查核日與限制見 `lanes/l2-tech-selection/web-evidence.json` 與
`tools/external-tool-evidence.md`。

**裁決**：外部工具只可作 R3 提出且經 AES TRC/SBB Fit/Gap 的 adapter；不因搜尋命中或
GitHub stars 升格；Temporal/Restate 只在原生 scheduler 有實測瓶頸時作互斥試點，不是
單機預設；DuckDB/Arrow/SQLite/pytest/Hypothesis 為保留的可退工具，MLflow/OpenSpec 為
條件候選（且 MLflow/Qlib ECP HARD 不得由作者單方降級）；Notebook/瀏覽器/QLib 等未證
不預設。

---

## 8. Phase 1 → Phase 2 升級/修補/擴充（comparison）

| Phase 1 結果 | Phase 2 升級/修補 | 證據 |
|---|---|---|
| FHS 七根（startup/build/CI/profile/runtime/GENIE/DEV-admission） | 保留七根，新增正交 FHS S1–S5 Typed Seam；兩軸做 crosswalk，不可互換 | r4 L128-L140；方案 L243-L253；Phase 1 SST_PLP L370-L382 |
| 五窄腰：R2 無 literal、R6 列法不一，GAP-HOLD | R3 design-level 五窄腰明列：Intent/Method-Analysis/Risk-NoTrade/External-Facts/Evidence-Reconciliation；原 Owner 未簽仍 HOLD | r4 L126；4stage L63；方案 L156 |
| PH00 未出現 | 新增 PH00 Foundation Fit（非 Edition）；將 FHS consumer 改 AES Foundation Contract | r4 L128-L140；方案 L225-L241 |
| 只有 W/Plan/task 概念 | 加入 WnM 唯一保真 Wave 包 + B 批次公式/Registry/ReadSet/Token metrics；對應 AES Plan+Grant+DAG | r4 L275-L295,L361-L429；方案 L365-L415 |
| Hermes/Codex 為候選 runtime | 升級為 AES/Native Codex-first；Hermes optional UI adapter；Hermes pin v0.23.1 不是 all-in | r4 L159-L174；方案 L284-L300；AES doctor |
| SWOF 八 ports read-only 的原則 | 保留 SW-01..08 逐 payload/owner/權限；加入 S1/S2 zero dependence、S3/S4、OFF parity | 4stage L991-L1004；Phase 1 SST_PLP L555-L572 |
| PIPD/SBL 邊界由 Phase 1 的高階描述 | 補上 R3 所稱 SBL `integrations/pipd/` U04 current writer、`sbl-tpm-sp` view、原 Reader 未綁 | r4 L147；方案 L259 |
| 440/54/199 只列為母數 | 加入 440=43+24+62+257+54、513=440+73、54 Golden、378 Kind、101/34 gap、18 BASE/34 Legacy/37-43 WP | 方案 L183-L195；技術選型 L11-L13 |
| 原外部工具未做 fresh web 查核 | 新增 web supplement：fresh `web_search` 3 主題（OpenSpec/Temporal/MLflow）＋6 項 R3-secondary URL，URL/日期/限制齊全，`GAP-WEB-01` 保留，不作 runtime claim | `tools/external-tool-evidence.md` |

完整修補清單與決策見 `patch/phase1-to-phase2-delta.md`、`patch/decision-register.md`、
`replacement/sw-of-fhs-to-aes-upgrade-matrix.md`。

---

## 9. SWOF/FHS → AES 全棧/全內鏈（comparison）

### 9.1 FHS S1–S5 Typed Seam → AES

| FHS seam | 原作用（R3 方案） | AES 全棧承接 | 保留邊界 |
|---|---|---|---|
| S1 Source/Intent/Profile→PI | 原 Goal/Requirement→PI 保留 SourceSHA | AES GoalCard/GoalBinding + CKRS OutcomeContract/ResearchHandoff；Blueprint Compiler view | 不由 AES 自簽原 Canonical PI |
| S2 PI→PD/ECP/TQAEP | Repo late bind/effect/oracle/consumer | AES PlanRevision(CAS)/LaneMatrix/HostReceipt → ExecutionGrant/Lease → EffectAttempt；FDE Assure | 原 SBL PIPD Writer、Original Reader、R16/R18 保留 |
| S3 PLAN/Policy→HGK Admission | WorkID/Subject/Scope/PolicyEpoch | AES activation/host receipt/read-only handoff + scope proof；HGK 仍原 Issuer | AES 不取代 HGK 或假冒 Grant |
| S4 HGK Work→Runtime→World | Hermes/Codex→Worktree/WorldRaw | Native Codex scheduler + DispatchTicket + DelegationReceipt + EffectAttempt + repo readback | Hermes optional UI；R13 broker world 不在範圍 |
| S5 Raw/Oracle→Checker/Publisher | Batch Evidence→WM Closure→PH 合格 | CKRS evidence/challenge + AES reviewer/acceptance receipts + manifest | 原 R16 Checker/R18 Publisher 不由 AES 自簽 |

### 9.2 FHS 七根 → AES full-inner-chain

| 七根 | AES 取代 | 負例/FirstFail |
|---|---|---|
| startup | Native Codex Goal + AES GoalBinding + CKRS brief；不需 FHS/GENIE 啟動 | FHS init 缺失不得阻研究；缺 host→HOST_PENDING |
| build | Git/Python + AES TRC 8 mandatory tools 目標；pin/probe/consumer/rollback | TRC packaged runtime `FAIL_CLOSED` 必揭露；不把工具存在當合格 |
| CI | Verification JIT + Acceptance/ReviewerReceipt + CKRS audit/manifest | CI green/self-check≠R16；假 grant→DENY |
| profile | LaneMatrix + bounded subagents + disjoint worktrees | profile 名稱 risk≠R09；越 scope→DENY |
| runtime | Native Codex scheduler + AES state ledger + CKRS O0–O8 dynamic DAG | 第二 dispatcher/queue、UNKNOWN 盲重試→DENY |
| GENIE | CKRS read-only evidence + optional shared ports | 不得變硬依賴/新增 Issuer；OFF 仍可 SQS_ONLY |
| DEV-admission | PlanRevision + ExecutionGrant/Lease + EffectAttempt/readback | 無 grant/stale plan/未授權寫入→DENY |

### 9.3 SWOF 八 Ports → AES/CKRS read-only

SW-01 decision projection→CKRS report/evidence ledger/handoff；SW-02 capability result→AES TRC receipt +
CKRS evidence；SW-03 bounded task→DispatchTicket/DelegationReceipt/LaneLease/budget；SW-04 risk
summary→只讀保存原 R09 veto evidence；SW-05 screen observation→operator-fed intake/truthful
raw；SW-06 domain oracle→CKRS challenge + AES acceptance/oracle digest；SW-07 contract
handoff→Goal/Plan/activation/CKRS binding/DeliveryManifest；SW-08 external fact→只收錄已授權
R13 read-only raw/hash，缺則 OUT_OF_SCOPE/HOLD（`R3_UPGRADE_PLAN/...4階段...:L991-L1004`；
Phase 1 SST_PLP L555-L572）。逐 Port 必須有 schema/rights/Consumer ACK/ProviderOFF 8 負例；
SWOF_OFF 仍核心可用。

---

## 10. 反證、衝突與 HOLD（counterevidence）

1. **FHS/SWOF 不是可行基座**：R3 4stage L23-L31 明言 FHS `effect_permission=NONE`/導航、
   FHS `source_state=PROPOSED_NOT_OWNER_RATIFIED`、SWOF `W0 開始; W1–W5 尚未派發`；
   所有 R3 前件/current host 未證。任何用 FHS/SWOF 當已完工基座的推論 fail。
2. **Hermes 版本漂移**：技術選型 L39/L57 uses v0.22.5；4stage L1054 checks v0.22.7 SDK；
   r4/方案 target v0.23.1（r4 L159-163）——都是 design pin，`native_host NOT_PROBED`；
   不得以 tag 當 installed/loaded/actual served。
3. **R3 自身 claim ceiling**：r4 `claim_ceiling AUTHOR_DESIGN_ONLY`、`original_reader_ack
   NOT_OBSERVED`、`original_t4_t5 HOLD`、`native_host NOT_PROBED`、`independent_checker NOT_RUN`、
   `release NOT_GRANTED`、`financial_order DENY...`（r4 L11-L18）。
4. **FHS 五 Seam vs Phase 1 七根**：不能不說明就合併；R3 S1–S5 是 typed seam 介面流程，
   Phase 1 七根是 hard dependency 影響域；同一數字 S1/S2 也與產品 Stage S1–S4 不同
   （r4 L131/L133 明言不推測 S1..S5 同本地 S1..S4；方案 L253）。需正交 mapping/HOLD.
5. **五窄腰**：R3 明列不等於 Owner 已批准；R2 literal absent、R6 兩列法不同仍在血緣；
   R3 五窄腰 exact schema/Stage acceptance 待原 DOC-03 Owner 確認。
6. **34/35、440/513 等異質分母**：方案 L188、4stage L1588-L1598 表明 ICT 35 vs 34 row gap；
   440/513/199/101/42 不可相加；F-26..F-36 audit 找不到 exact locator、仍 HOLD；不得補
   空白當完成。
7. **SBL U04/PIPD canonical**：R3 r4/L147 稱 SBL `integrations/pipd/` current writer；
   r4 frontmatter/original files mutation false；本地無該 repo，僅文件 claim，需真 Repo late bind。
8. **Hermes/gstack/OpenSpec web**：R3 web 查核自標 `SAME_UPSTREAM`/`FUNCTION_DOC_ONLY`/
   `VERSION_LINEAGE_ONLY`/`AUTHOR_CANDIDATE`；不等於 licensed/qualified/runtime。
9. **R3 的 `source_snapshot_sha256`/counts 與先前文件 (284/274/267) 不同快照**：
   不可用 count 相減證明缺失或完成；本輪 inventory 65 files 為本次實際 corpus。
10. **AES 不是萬能**：Phase 1 `aes loop audit` packaged runtime `FAIL_CLOSED`（TRC/JIT/EDL/
    FSOC evidence 缺）；本輪同樣重跑並保留；AES local receipts `TEST_ENV_ONLY`，不能冒充
    R16/R18，也不可取代金融真相。
11. **MLflow/Qlib Requiredness 衝突**：ECP TECH-14/15 是 `HARD`，但 TOOL54 欄列
    `EVAL_ONLY_WHEN_GAP`/`EVAL_ONLY_COMPARATOR`；不得作者私降 OPTIONAL，須原 ECP Owner
    Fit/Gap 裁決（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1110-L1111` 等）。
12. **r4 FHS/GENIE bytes 自相矛盾**：r4 L29 說 FHS/GENIE 原始 bytes 可讀並重算 SHA，
    但同檔 CR19 也把 GENIE/FHS 四上游附件列 bytes 無法本地 SHA 核對；需 Original Reader
    澄清，不可單邊採信（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L29,L6349`；方案只有 SST-CR-01..18，無 CR19）。
13. **SWOF 八 Port 作者候選命名不一致**：r4 §3.16/4stage L991-L1004 的官方 Port 名稱，
    與 r4 §09.4 另列的作者候選 `UNVERIFIED_PORT_MAPPING/SWOF_OFF` 語義可能不一致；
    `SW-01..08` 只能按官方 PIPD DOC-14 schema 對映，另一套未證命名不得實作。
14. **FiveClocks 欄位 alias 漂移**：R3 r4 L5739 使用 `event_at/observed_at/available_at/
    known_at/decision_as_of`，Phase 1 引用的 FSDT DOC-06 canonical 為
    `event_time/observed_at/technical_ready_at/authorized_available_at/decision_time`；
    欄位版本/alias 未關閉，AES adapter 必須 explicit mapping，不得猜（U3-C57；
    `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5739`）。
15. **SBL U04 cutover 範圍有限**：R3 所稱 SBL `integrations/pipd/` current writer 只是
    Source Writer cutover 文件 claim，不等於 34 Legacy PI/PD 已轉移；本地未綁 SBL repo，
    需真 Repo late binding（U3-C65）。
16. **早期 SWOF 整合假設 vs 最新可選 SWOF**：2026-10-13 早期升級藍圖仍以 SWOF Shared
    Fabric 為前提；最新 r4/方案把 SWOF 降為 PH03/PH04 optional Shared Ports、`SWOF_OFF`
    保持核心；舊假設不得覆蓋最新代際（U3-C66）。
17. **R3 無 AES/CKRS/PA-ASES 字面**：65 檔 R3 均無本輪替換技術名稱；SWOF/FHS→AES/CKRS
    是 Phase 2 的設計推論/工程映射，不是 R3 已作技術選型或 Owner 決策（U3-C68）。

### 10.1 R3 方案明列 Open CR（保留）

`SST-CR-01` BL-01S 正式 vs Proposed；`SST-CR-02` PH01-04 vs PH-00-06 crosswalk；
`SST-CR-03` WM 唯一主寫；`SST-CR-04` B Sidecar schema 與 PIPD@2 對接；`SST-CR-05`
FHS S1–S5/PH00 F0–F3；`SST-CR-06` Hermes v0.23.1 local Windows；`SST-CR-07`
advanced-delegation；`SST-CR-08` Kanban Worker/Swarm crash/resume；`SST-CR-09`
Codex repo/HEAD/WriteSet；`SST-CR-10` R16/R18 有效收據；`SST-CR-11` ICT 34/35；
`SST-CR-12` DOC17 HARD/Requiredness；`SST-CR-13` 34 Legacy archive 時點；`SST-CR-14`
37/43 WP 對應；`SST-CR-15` PH01 UX/資料 E2E；`SST-CR-16` XQ/XS 7 槽；`SST-CR-17`
SWOF ABI/On-Off 增益；`SST-CR-18` PH04 Full vs Live 分離
（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L987-L1010`）。

---

## 11. 取捨（tradeoffs）

1. **完整 30 DOC/199/440 母數 vs 可操作的 MVP**：保留原分母與 identity，但用 PH/Stage/
   Proposed Gate 和 B 分批降低首期讀取/施工負擔；不以刪分母求輕。
2. **WnM/B 細化 vs 過度治理**：每 W 必評估 B，但小 W/不可分割用 1 B；不為形式建空 B，
   不讓 B 增加第二 Compiler/Policy/Checker；若 B 使整合成本上升就退 1B/縮 W。
3. **AES Native-first vs Hermes UI-first**：AES 可本地重驗、thin、fail-closed receipts；
   Hermes 是 R3 指定 UI/Agent host 但未 probe；取捨是 AES 主控制 + Hermes 選配 UI，避免
   把未證 host 當 hard dependency。
4. **最大外部工具重用 vs 第二 SSOT/queue**：OpenSpec/pytest/DuckDB/SQLite/MLflow 等
   只做 adapter/evidence；Temporal/Restate/K8s/Kafka 不做單機預設；外部工具是手段不是
   新 canonical writer。
5. **證據完整 vs 任務速度**：完整 R3 65 檔/inventory/12 ledgers/3 lanes/verifier 比快速
   單模型摘要慢，但可避免把 440 當安裝數、把 FHS 設計當實作；代價是保留大量 HOLD。
6. **金融主權 vs 自動化自主**：接受 AI 自探索/設計/實作/修補/測試/候選驗收，但不讓
   AI 擁有 R00/R09/R13/R16/R18；自動化只限研究及受權工程，效果仍受原 Owner/Reader。

---

## 12. 建議（recommendation）

### 12.1 採納主案

**「SQS 金融 Product 不動 + R3 PLP/WnM-B 作為規劃/需求骨架 + AES 1.0.0 全棧作工程控制與證據 + CKRS 0.7.0 作研究 DAG + 已查核外部工具作可退 adapter」**。
不採納：A. 以 FHS/SWOF 作硬基座；B. 以 Hermes v0.23.1 作唯一必要 Host；C. 把 440/513
全裝；D. 以 AES 取代 FSDT/金融 Writer；E. 平行三套 AgentOS/PLP/PIPD。

### 12.2 建議施工波次（提案，未執行）

| Wave | 工作 | Exit Gate | 禁止 |
|---|---|---|---|
| U0 | Owner/HL 邊界 freeze：SQS 金融 Writer、R3 PH00-04/Stage/WnM-B 命名空間、AES 控制面角色 | Owner CR + HGK scoped WorkOrder | 不在文件自簽正式接管 |
| U1 | R3↔Phase1↔AES crosswalk：五窄腰、五 Seams×七根、199/101/42/440/513/54/378 原 ID | 每 ID 有 source/owner/consumer/POS/NEG；缺→HOLD | 不把母數當服務數 |
| U2 | PH00 Foundation：FHS S1–S5 改 AES Goal/Plan/Grant/Effect/Review contracts；Hermes optional | S1–S5、七根、8 ports 逐項 POS/NEG/ProviderOFF | 不重建 FHS/GENIE/第二 scheduler |
| U3 | WnM/B 施工包：每 Ready W 一份 WM，B0..Bm 控制卡；ReadSet/Token metrics | W coverage 100%、B 有 Scope/Effect/Oracle/Recovery；無空 B | 不把 Task Done 當 W/R16 PASS |
| U4 | AES+CKRS 整合：Goal/Plan/LaneMatrix/Grant/Lease/Effect/Trc、12 dimensions O0-O8 | AES doctor/activation/grant/verify；CKRS audit/manifest | 不假造 loop audit PASS |
| U5 | 17 區塊外部工具 TRC：pin/license/probe/consumer/ProviderOFF/rollback；live web補充 | 每 tool 有 source/URL/日/version/exit；未證 HOLD | 不裝無 Need 重工具 |
| U6 | 真 Repo/Host/原 Reader late binding：SBL PIPD/SBL AI/原始 R1/R2/R6 | 真 HEAD/ACL/dirty/PolicyEpoch/Windows-XQ Build/Raw | 不直寫 Live/Release |
| U7 | 獨立 R16/R18/Rollback/Readback | 同 Candidate/Scope/Host 原收據 | 本報告不宣 U7 完成 |

### 12.3 決策與後續 backlog

1. Owner 先裁決 R3 `SST-CR-01..18` 與 Phase 1 的 `DR-01..10`（PIPD canonical、五窄腰、
   34/35、Hermes/AES 介面、W/B schema、Live 分離）。
2. AES Blueprint Compiler 把 REQ-U01..25 編成 source-bound REQ→AC→oracle；Main 保持單一 writer。
3. 先做 WnM/B Pilot（小型 W 1 vs 2 B、中型 W WM+3-4 B、高風險 5-6 B）；量
   `tokens_saved/first_fail/rework` 後才擴大。
4. 建立 AES TRC provider matrix + 外部工具 URL/license/probe receipts；優先保留
   Codex/pytest/Hypothesis/SQLite FTS5/DuckDB/Parquet/Arrow/Python uv；MLflow/OpenSpec 條件。
5. 真實 R3 source SHA/owner reader 與 repo HEAD 由原 Owner/Reader late binding；
   FHS/SWOF 不列為實作前件。

---

## 13. 限制（limitations）

1. R3 65 檔已全量 inventory，核心藍圖/方案/討論深讀，但其 280MB corpus 非逐行獨立
   語義簽核；R3 文件自標 `BYTE_FOUND/CLAUSE_PROJECTED/AUTHOR_PRECHECK` 不等於 U4。
2. R3 與原三來源均為作者端設計候選/歷史資料；無真 SBL/HGK/Hermes/Windows/XQ/FDA/
   Broker/Production；`original_reader_ack NOT_OBSERVED`、`native_host NOT_PROBED`。
3. Web search 資料是 2026-12-25 的公開網頁/文件補充，非直接 runtime/版本/授權驗證；
   個別 URL 可能異地/時間漂移；不得當作已安裝。
4. AES/CKRS local receipts 只到 L3 `TEST_ENV_ONLY`；host authenticity false；AES loop audit
   packaged runtime 之 fail closed 已保留，未把任何 TRC/EDL/FSOC 缺件補成 PASS。
5. 本研究不提供真 Repo code patch、不操作 GUI/券商/市場資料；所有 W/B 與路線圖皆
   `PROPOSED/READ/DRAFT`，待 Owner/原 Reader 合法施工。
6. 外部工具清單以 R3 已提及者為上限；沒有對 440 個逐一 web 查核，也沒把 search hits
   當工具資格；`54 Golden/378 Kind` 的逐行未重驗，僅保留分母與來源。

---

## 14. 證據索引與 material claims（evidence）

> 機器可驗 explicit locator 示例（相對於 R3 source root）：
> `file:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:126`。
> 其餘使用 `R3_UPGRADE_PLAN/<rel>:Lx-Ly`；所有 claims 的短引均為來源原文片段，
> 只作定位，不取代上下文；完整 link 清單見 `ckrs/source-manifest.json`。

| Claim ID | 層級 | 主張 | 精確 locator | 短引/證據 |
|---|---|---|---|---|
| U-C01 | FACT | R3 r4 是 AUTHOR_DESIGN_ONLY；host 未 probe、reader/checker/release 未完成、financial order DENY | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1-L25` | `claim_ceiling: AUTHOR_DESIGN_ONLY`；`original_reader_ack: NOT_OBSERVED`；`native_host: NOT_PROBED`；`independent_checker: NOT_RUN`；`release: NOT_GRANTED` |
| U-C02 | FACT | R3 方案採單一產品根、PH01–04、三個正式 BL 加 BL-01S-PROPOSED Gate、PH00 Foundation Fit | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L33-L40` | 「單一產品主根、四個交付 PH、三個正式候選 Baseline 加一個 Proposed Gate」 |
| U-C03 | FACT | PH01 BL-01、PH02 BL-01S、PH03 BL-02、PH04 BL-03；PH02 未核准只 Proposed；兩條金融/工程 FUO | `R3_UPGRADE_PLAN/...方案_2026-11-15_r1.md:L145-L158` | 「PH01 BL-01…PH02 BL-01S-PROPOSED…PH03 BL-02…PH04 BL-03」；「兩條獨立、同樣不能假裝完成的 E2E」 |
| U-C04 | FACT | R3 r4 五 Kernel 與語義五窄腰明列；不是七套微服務 | `R3_UPGRADE_PLAN/...藍圖_r4.md:L103-L126` | 「語義五窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation」 |
| U-C05 | FACT | 五窄腰也見 4stage 與方案；Phase 1 的 R2 literal 空缺仍保留歷史 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63`；`...方案...:L154-L156` | 「五窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation」 |
| U-C06 | FACT | PH00 Foundation Fit 是 FHS L0/L1/L2 與 GENIE WM/B 的適用性消費視圖，不是第五 Edition；FHS 未完成不全域阻 SQS 合法 READ/DRAFT | `R3_UPGRADE_PLAN/...藍圖_r4.md:L128-L140`；`...方案...:L225-L241` | 「PH00 Foundation Consumer 不要求上游全系統完成」；「只對依賴 FHS 某個原 Consumer 的具名 B 設 BLOCKED_BY」 |
| U-C07 | FACT | FHS 五 Typed Seam S1-S5 定義；S1 Source/Intent→PI，S2 PI→PD/ECP/TQAEP，S3 PLAN/Policy→HGK Admission，S4 HGK Work→Runtime→World，S5 Raw/Oracle→Checker/Publisher；S1-S5 不與本地 S1-S4 混 | `R3_UPGRADE_PLAN/...方案...:L243-L253` | 「FHS 五個原 Typed Seam 的承接」；「不推測 S1..S5 同本地 S1..S4」 |
| U-C08 | FACT | R3 技術選型有 17 區塊；優先 Existing→Native→OSS→Thin Adapter→New package→New service；不因 440/513 部署 513 套件 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52-L70` | 「不能因 440 個源 ID 或 DOC17 的 513 行就部署 513 個套件」 |
| U-C09 | FACT | R3 tech blueprint 用 Hermes v0.22.5、r4/方案目標 v0.23.1、4stage SDK 參考 v0.22.7；都是 design pin，Host 未證 | `...技術選型...升級藍圖.md:L39,L57,L74`；`...藍圖_r4.md:L159-L174`；`...4階段版本...:L1054` | 「Hermes v0.22.5 Desktop Host」；「Desired/Downloaded/Installed/Loaded/Invoked/Qualified」；「v0.23.1」 |
| U-C10 | FACT | WnM 是唯一 W 聚合主包；B 是 bounded 執行包；每 W 必評估 B，一般 2、可 1/3-6，依 FUO/Effect/Oracle 拆；B 不重建完整 PIPD | `R3_UPGRADE_PLAN/...方案...:L365-L415`；`...藍圖_r4.md:L286-L295` | 「WnM 是唯一 W 級聚合主包」；「B≔(單一 FUO 或不可拆分 Outcome)∩(單一 Owner/Effect/Permission/WriteSet/Repo/Oracle/Recovery)」 |
| U-C11 | FACT | WnM 必含完整 Wave FUO、Requirement Coverage、Batch Registry/DAG、整合 Oracle、Evidence/Checker/Receiver/Rollback；all_batches_done 不構成 W 正式合格 | `R3_UPGRADE_PLAN/...方案...:L365-L397`；`...藍圖_r4.md:L275-L294` | 「all_batches_done=true 不構成 W 正式合格」 |
| U-C12 | FACT | 用戶明確問 W 包龐大/Token，要求 W 下規畫 B 批次；並要求不過度治理/過度工程 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L9-L20` | 「PLP_W0~Wn 的波次實作執行控制包…是否過於龐大?…在W波次之下，再規畫各波次的B批次」 |
| U-C13 | FACT | 用戶要求 MVP 不可縮水/延後關鍵必要項目，應比對 FHS 適配及 CP 值 | `R3_UPGRADE_PLAN/...討論/SQS_PLP_MVP_討論.md:L1283-L1297` | 「是否縮水太過度?或是延後太多項目?是否有和目前FHS匹配?」 |
| U-C14 | FACT | 用戶要求最大化外部輪子重用、非工程單人 Owner、Native E2E 自主閉環、無人值守（分析部分）、不過度治理 | `R3_UPGRADE_PLAN/...討論/SQS_PLP_MVP_討論.md:L1874-L1889` | 「最大化運用外界現有輪子/開源/工具/方案」；「Native E2E 自主執行閉環」；「不過度工程化」 |
| U-C15 | FACT | R3 17 技術區塊包含 Sampling/T01 Host/T02 Codex/T03 PIPD/OpenSpec/T04 pytest/Hypothesis/T05 Python/Pydantic/T06 SQLite/T07 DuckDB/Parquet/T08 NumPy/SciPy/T09 MLflow/Qlib/T10 SWNDF 等 | `R3_UPGRADE_PLAN/...藍圖_r4.md:L178-L202`；`...技術選型...升級藍圖.md:L54-L70` | 17 區塊名稱；「不重建第二 Trial SSOT」；「不預設 GraphDB」 |
| U-C16 | FACT | R3 明確列出 199/101/42/440/513/18BASE/34Legacy/37-43WP 正交分母，不可相加 | `R3_UPGRADE_PLAN/...方案...:L183-L195` | 「PRODUCT 1、CAPABILITY 39、ARTIFACT 94、COMPOSITION 16、LIFECYCLE 18、PLATFORM 12、RUNTIME_UNIT 19，共 199」；「440/513…正交」 |
| U-C17 | FACT | ICT 35/28/19/19 但原文承認 34/35 差額；不得以名稱 ICT35 代替逐 ID | `R3_UPGRADE_PLAN/...方案...:L188`；`...4階段...:L1588-L1598` | 「原報告指出一項 34／35 差額，須保留 CR」；「NO_EXACT_LOCATOR_IN_MICRO_BLUEPRINT」 |
| U-C18 | FACT | R3 金融真相與安全：FSDT/R02/R09/R00/R13/R16/R18 權威不被 Agent/AI/PLP 改寫；DEV ECP 不授 FIN_ORDER | `R3_UPGRADE_PLAN/...方案...:L155-L158,L259-L263` | 「金融判斷由原 R02/R09/R00/R13」；「DEV ECP 不授 FIN_ORDER」 |
| U-C19 | FACT | R3 4stage 的 5 Kernels/5 waists、PH-00..06 與 PH00..04 是不同工作軸；不得混同名 | `R3_UPGRADE_PLAN/...4階段...:L63,L82-L94`；`...藍圖_r4.md:L257-L273` | 「PLP PH-00..06、PIPD W0..W6…不得混用」；「確定相等的只有經原 Writer 出具明示 ABI/ID 映射」 |
| U-C20 | FACT | R3 4stage 明確評測 7 個 XQ/XS effect slots；FIN_ORDER 仍另案；GUI ACK≠Broker Fill | `R3_UPGRADE_PLAN/...4階段...:L73,L991-L1004` | 「7 種互不替代效果，最後一種 FIN_ORDER 仍由原金融 Owner 另案 Gate」 |
| U-C21 | FACT | 8 個 SWOF Shared Ports 在 R3 4stage 完整列 payload/direction/owner；S1/S2 不依賴，S3/S4，SWOF_OFF 仍核心 | `R3_UPGRADE_PLAN/...4階段...:L991-L1004` | 「S3/S4，S1/S2 零依賴」；「SWOF_OFF 保持」；「effect_intent=NONE」 |
| U-C22 | FACT | R3 4stage 對過度工程的 OEI 定義：2*new canonical writers +2*duplicate scheduler +2*duplicate finance sources + new services + parallel UI + unpinned runtimes；前三硬項 0 | `R3_UPGRADE_PLAN/...4階段...:L1601-L1608` | 「OEI = 2*new_canonical_writers + 2*duplicate_schedulers + 2*duplicate_finance_sources + ...」 |
| U-C23 | FACT | R3 4stage 的 PH-00..06 包括 PH-03 SWOF Producer/8 ports、PH-05 XQ/XS、PH-06 SRE/DR/Legacy；PLP/Finance 分開 | `R3_UPGRADE_PLAN/...4階段...:L82-L90` | 「PLP PH-00..06」表；「不得混用」 |
| U-C24 | FACT | R3 方案明确 CR-01..18 未決；包括 BL-01S、PH crosswalk、WM、B sidecar、FHS S1-S5、Hermes 0.23.1、Codex repo、R16/R18、ICT 34/35、DOC17 requiredness、Legacy、37/43 WP、UX、XQ、SWOF Producer、Live | `R3_UPGRADE_PLAN/...方案...:L987-L1010` | 「CR 表是新增方案候選，不取代原 DOC-29 50 個 Decision Dispositions」 |
| U-C25 | FACT | R3 4stage 起源/版本是 AUTHOR_DESIGN_ONLY/SOURCE-BOUND PATCH CANDIDATE；FAIL-CLOSED/HOST_PENDING/OWNER_PENDING/INDEPENDENT_CHECKER_PENDING，沒有原 Owner/Host/R16/R18/Grant | `R3_UPGRADE_PLAN/...4階段...:L1-L9` | 「法位 AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE；發布裁決 FAIL-CLOSED / HOST_PENDING / OWNER_PENDING / INDEPENDENT_CHECKER_PENDING」 |
| U-C26 | FACT | R3 方案 final suggestion Hermes v0.23.1 Native-first、not Swarm-first；先單 worker，後有證據平行；不重造第二 SDK/Queue/Scheduler/FDA | `R3_UPGRADE_PLAN/...方案...:L37-L40` | 「Hermes v0.23.1 Native-first，非 Swarm-first」；「不另造第二…」 |
| U-C27 | FACT | R3 方案 §05.3 17 blocks 與 r4 §05.3 給出不同版本/候選（OpenSpec v2.0 條目、Hermes 0.23.1、gstack 1.99.2、CI lockfiles、SLSA v1.2、SQLite WAL/DuckDB、Codex、Hypothesis 等） | `R3_UPGRADE_PLAN/...藍圖_r4.md:L208-L229`；`...方案...:L284-L300` | 「版本 Pin≠Installed≠Loaded≠ActualServed；缺雙獨立同命題證據者 TECH_SUPPORT_PARTIAL」 |
| U-C28 | FACT | R3 4stage 的 4 阶段/BL/PH 與 Phase 1 前輪不同：新增 PH00 Foundation、BL-01S Proposed、S1-S5、WnM/B；本報告作升級修补而非改寫原 R3 | `R3_UPGRADE_PLAN/...方案...:L33-L40`；`...4階段...:L35-L43` | 四階段篇/方案篇對照；PH00 非 Edition |
| U-C29 | FACT | R3 文檔中出現 284/274/267 等不同來源快照；不能相加或相減推論缺件 | `R3_UPGRADE_PLAN/...藍圖_r4.md:L29`；`...技術選型...升級藍圖.md:L23-L25` | 「本輪物理邊界 284 個 root MD」；「本輪開始前可回讀 274 份 Markdown」 |
| U-C30 | L3 | 本研究以 AES 1.0.0 + CKRS 0.7.0 執行 inventory、JIT DAG、report-audit、manifest、AES binding/activation/grant 與外網查核；全部 local receipts 只到 TEST_ENV_ONLY | `evidence/corpus-inventory.json`；`control/receipts/`；`tools/external-tool-evidence.md` | AES doctor VERIFIED_READBACK；CKRS 664 files；external web 2026-12-25 公開資料 |

> 限制：U-C01–U-C29 為 R3 文件層級事實（L1/L2），不是原 Owner/Reader 的獨立認證；
> U-C30 為本次工具/操作事實（L3），不含 L4/L5。所有外部網頁查核只作選型支持，URL/日期
> 見 `tools/external-tool-evidence.md` 與 `lanes/l2-tech-selection/web-evidence.json`。

---

## 15. 附錄：R3 全 65 檔來源索引與導覽

- Phase 2 inventory：`evidence/corpus-inventory.json`、`evidence/corpus-map.md`
- Phase 2 PLAN/TASKS：`PLAN.md`、`TASKS.tsv`、`control/execplan.json`
- AES 控制 receipts：`control/receipts/`、`control/state.db`、`control/activation.json`
- CKRS 狀態：`ckrs/brief.json`、`ckrs/jit-state.json`、`ckrs/searches/`
- lanes：`lanes/l3-upgrade-blueprint/`、`lanes/l1-upgrade-intent/`、`lanes/l2-tech-selection/`、`lanes/l4-verifier/`
- 升級修補矩陣：`patch/phase1-to-phase2-delta.md`、`patch/decision-register.md`
- 取代矩陣：`replacement/sw-of-fhs-to-aes-upgrade-matrix.md`
- 外部工具：`tools/external-tool-evidence.md`
- 來源 manifest：`ckrs/source-manifest.json`
- 交付 manifest：`ckrs/delivery-manifest.json`、`AES-DELIVERY-MANIFEST.json`
- GitHub readback：`control/receipts/github-readback.json`

<!-- R3_SOURCE_INDEX_APPENDIX -->

本附錄由 `evidence/corpus-inventory.json` 自動生成，列出 R3 全部 65 個授權來源檔。
檔名出現只證明已納入 inventory/導航，不證明逐行語義已深讀。

| R3 相對路徑 | Lines | KB | SHA-256 prefix |
|---|---:|---:|---|
| `【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` | 3339 | 169.3 | `9c10d92ff94c6f11` |
| `【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/Taleb&外部整合_總討論.md` | 3574 | 109.8 | `0f334bd1546ac58c` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖.md` | 2427 | 187.4 | `e32a4dff4cc65b2d` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/MS-CEP_藍圖.md` | 1629 | 187.6 | `2826897405546aad` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-SCOPED ENGINEERING CONVERGENCE_藍圖.md` | 1979 | 229.2 | `38c08e4268b815bd` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` | 1726 | 661.0 | `1feea7cbe689ffa0` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-TW-GOTD_藍圖.md` | 3142 | 814.1 | `a2c17ee7034d7ee1` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWN-AQTDT × MS-CEP × SWOF_藍圖.md` | 10209 | 1328.1 | `8b0a42a08e6cf7e1` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWN-AQTDT_藍圖.md` | 2253 | 360.6 | `0015c72839002115` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF-F_SQS-THC_升級藍圖.md` | 2589 | 212.0 | `b5087abaa1b986fc` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS-THC_Graduated_Autonomy_MARCA_Three-Lane_Composition_藍圖.md` | 1849 | 179.1 | `8077e72e229a80a7` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS-THC_升級整合工程藍圖.md` | 9701 | 1469.0 | `aab3802d3efd478e` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS_FDA_XQXS_外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 1420 | 126.6 | `238fb8ce9bf18331` |
| `【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` | 3339 | 169.3 | `9c10d92ff94c6f11` |
| `【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md` | 9701 | 1469.0 | `aab3802d3efd478e` |
| `【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md` | 1741 | 115.1 | `e8b1bcf5f6544f91` |
| `【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SWOF_SQS-THC_跨藍圖整合工程方案.md` | 1112 | 109.0 | `c61130f19f18cd2c` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP/MS-CEP_總討論.md` | 5892 | 317.8 | `c5418975f7fe65bb` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP/MS-CEP_藍圖.md` | 1629 | 187.6 | `2826897405546aad` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP_藍圖.md` | 1629 | 187.6 | `2826897405546aad` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP × SWOF_藍圖_2026-10-10_r2_FULL_REPAIR_FAIL-CLOSED.md` | 10209 | 1328.1 | `8b0a42a08e6cf7e1` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP_升級總討論.md` | 2763 | 161.4 | `0e2e3100556aa6b7` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_總討論-1.md` | 6842 | 410.6 | `bd9d569af107c5a3` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_總討論-2.md` | 1672 | 88.9 | `8459b16a47241e46` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_藍圖.md` | 2253 | 360.6 | `0015c72839002115` |
| `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT_藍圖.md` | 2253 | 360.6 | `0015c72839002115` |
| `【1】SQS-THC→SWOF_升級/【3】SQS-TW-GOTD/SQS-TW-GOTD_總討論.md` | 3058 | 182.0 | `e7bd60d8ce400e47` |
| `【1】SQS-THC→SWOF_升級/【3】SQS-TW-GOTD/SQS-TW-GOTD_藍圖.md` | 3142 | 814.1 | `a2c17ee7034d7ee1` |
| `【1】SQS-THC→SWOF_升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition/SWOF_SQS-THC_Graduated_Autonomy_MARCA_Three-Lane_Composition_藍圖.md` | 1849 | 179.1 | `8077e72e229a80a7` |
| `【1】SQS-THC→SWOF_升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition/Three-Lane Composition_總討論.md` | 2051 | 118.5 | `240b9f11a7f3fb7b` |
| `【1】SQS-THC→SWOF_升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE/SQS-SCOPED ENGINEERING CONVERGENCE_總討論.md` | 1997 | 122.4 | `fb2e196e2716b3d9` |
| `【1】SQS-THC→SWOF_升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE/SQS-SCOPED ENGINEERING CONVERGENCE_藍圖.md` | 1979 | 229.2 | `38c08e4268b815bd` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級總討論.md` | 26541 | 636.0 | `80b07ef2b5381282` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md` | 2589 | 212.0 | `b5087abaa1b986fc` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-10_SQS × SWNDF AI量化 Data Brain／Knowledge／Memory Fabric.md` | 2235 | 49.9 | `17b6b4546f04efc2` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-11_SWNDF 作為 AI Trading Agent Federated State Fabric.md` | 2092 | 45.3 | `ca2a57fe7d9d3f83` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-12_ECP 驅動的 NEED、Capability 與 Provider 必要性.md` | 1684 | 33.4 | `0eff790ee950bbb2` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-13_SQS-THC ECP W0–W8 × SWOF-F  SWOF GENIE 深度整合與受控演化規劃.md` | 1882 | 39.9 | `24c536daf185ea72` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-14_SQS-THC ECP TradingDay D0–D8 × SWOF-F  SWOF GENIE 深度整合、閉環與 Controlled RSI 工程規劃.md` | 2150 | 46.6 | `c4dd9a907915b193` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-15_SQS-THC ECP DOC-00～DOC-18 × SWOF-F  SWOF GENIE 全域深度整合與閉環演化工程規劃.md` | 2770 | 53.2 | `da950ef535ccafcd` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-1_SQS-THC × SWOF-F 深度整合與 FAR 應用.md` | 768 | 29.3 | `5c6bedbcf6eebddf` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-2_SQS-THC ECP 偏見、劇本、MTF、回測、績效與 Controlled RSI.md` | 2002 | 48.9 | `3c8615be370f920a` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-3_SQS-THC Trading Intelligence Domain OS 升級後實質能力、用戶體感與工程表現.md` | 953 | 27.1 | `3c5265c146c810ff` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-4_SQS-THC Trading Intelligence Domain OS × SWOF-F 七大基礎能力深度整合補充.md` | 1647 | 37.6 | `196f4707e9154a4b` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-5_SQS 專屬 UI  GENIE Manager SQS WorkSurface.md` | 1896 | 42.6 | `6befdbd5e1390361` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-6_SWOF-F  SWOF GENIE 內部基礎設施、Profile、OS、Stack、Factory、Domain 全量總表.md` | 1632 | 54.4 | `8c1554fd460bc91a` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-7_SQS-THC TW-ICT_FSDT-Stack 台股當沖 ECP 每週→每日完整工作流程與 SWOF 整合.md` | 1495 | 49.4 | `e2711523c3622a66` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-8_SQS-THC ECP Schema、SPEC 編譯棧與週／日 ICT 交易方法重新鑑定.md` | 1703 | 42.8 | `beb818fd737b5db2` |
| `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-9_SQS 跨市場分析、Five-Book 知識整合、Method Registry 與 TQAEP.md` | 2124 | 50.3 | `ca4d5e1bbccfc676` |
| `【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_7_Primary_Kinds_總討論.md` | 1768 | 58.9 | `1e71f0f4bafbf28a` |
| `【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` | 1726 | 661.0 | `1feea7cbe689ffa0` |
| `【1】SQS-THC→SWOF_升級/【8】XQXS &外部整合/SWOF_SQS_FDA_XQXS_外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 1420 | 126.6 | `238fb8ce9bf18331` |
| `【1】SQS-THC→SWOF_升級/【8】XQXS &外部整合/XQXS&外部整合_總討論.md` | 3646 | 104.4 | `0a9f988cd9dd6d02` |
| `【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT&外部整合_總討論.md` | 2497 | 91.1 | `2c9a767f12e2f96c` |
| `【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 2427 | 187.4 | `e32a4dff4cc65b2d` |
| `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md` | 2128 | 884.1 | `632ff4ec2cf6395b` |
| `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md` | 2356 | 620.3 | `f264565f04460079` |
| `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md` | 6858 | 2563.8 | `d4f6fadf075e0cb5` |
| `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` | 3086 | 1790.7 | `a084eb9e658f08e9` |
| `【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md` | 1108 | 100.6 | `82507f096e1bed53` |
| `【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md` | 1342 | 162.8 | `4f1c3c10b9a70f1f` |
| `【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md` | 5558 | 358.9 | `ceaca79c6070b0c9` |
| `【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md` | 2679 | 181.2 | `66e6d30228c0765a` |
| `【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md` | 3466 | 198.1 | `c492599c288b30e1` |
| `【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md` | 3292 | 182.7 | `36e478a61bd84f61` |

<!-- /R3_SOURCE_INDEX_APPENDIX -->
