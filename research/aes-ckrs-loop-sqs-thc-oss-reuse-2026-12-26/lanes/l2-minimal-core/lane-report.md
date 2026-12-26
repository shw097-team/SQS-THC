# lane l2-minimal-core：SQS-THC 最少、最簡、最薄、最快的自建與外部導入邊界

> Phase 4「SQS-THC 外部導入與最小自建」lane `l2-minimal-core`。工作樹：`research/_worktrees/wt-p4-u2`；branch：`phase4/l2-minimal-core`；HEAD：`8c8c4484eae422df8b3ec2ff42645b60c693bd30`。唯一寫入位置：本 lane 目錄；未修改 main、其他 worktree、來源 corpus 或 repo 實作。
>
> Claim ceiling：`SOURCE_BASED_DESIGN_ANALYSIS_ONLY_WITH_LOCAL_STRUCTURAL_CHECK`。本文只做來源導讀、設計裁決與本地檔案／引文檢查，不是 Owner 核准，不是 Host 或 runtime 實測，不是 production 或 live 授權，也不代表任何工具已安裝或已 Qualified。所有「可直接採用」均指設計上可優先評估、封裝或沿用其已存在的介面，仍須保留版本、授權、Windows／Host、probe、consumer、ProviderOFF、退出與獨立驗收閘門。

## 0. 執行裁決：最少不是砍掉金融核心，而是把商品能力全部推到邊界外

### 0.1 最短答案

**最小自建邊界是：一套金融真相，加上一條不可偽造的權威／效果／證據因果鏈，其餘一律外部採用、薄接、投影或只讀參考。** 這不是「少寫幾份文件」，也不是把 SQS-THC 縮成一個 LLM 或通用 AgentOS；相反，正是因為金融主權、人工授權、世界事實與獨立證據不能外包，所以自建面必須縮到只保留這些不可轉移的契約與守衛。R2 最終整合收斂藍圖把核心結論寫成「FSDT 是唯一金融 Kernel；Spartoi AgentOS 是唯一控制真相；Hermes 是預設 Manager；Codex 是受限主 Worker；外部成熟能力最大化復用，只自建不可外包的權威、權限、HumanGate、Receipt／Reconciliation、風險否決與薄 Binding」〔`R2_DESIGN_INTENT:SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L44`〕；R2 輕治理鑑定更直接給出工程命令：「保留必要治理，刪除治理副本；保留能力，刪除重複控制面；直接使用成熟工具，只自行建造不可外包的權威邊界」與「Build only the authority boundary; reuse the commodity capability.」〔同目錄 `最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L73-L75,L333-L344`〕。

因此，本 lane 採以下單句邊界：

```text
SQS-THC minimum self-build
= Product/Owner/SoD/HGK authority boundary
+ FSDT Financial Contract Kernel
+ Causal Time/PIT/Rights/Rule/ClosedBar gate
+ Financial waiver contracts (Intent / Method / Risk / External Fact / Evidence-Reconcile)
+ Independent Validation / TQAEP / Claim Ceiling
+ World Fact / BoR / UNKNOWN reconciliation
+ Minimal anti-corruption ports and provider admission
+ Append-only evidence/replay ledger schema
```

以上在 §3 被壓縮成 **8 個薄元件（TC-01..TC-08）**，不是 8 個微服務，也不是 8 個常駐程序；它是 8 組可版本化的 typed schema、純 reducer／guard 與本地 receipt。任何一組若開始需要自己的 scheduler、queue、查詢引擎、UI framework、資料庫引擎或 policy platform，就已經長成第二平台，必須退回。

### 0.2 五條不可顛倒的裁決

1. **只有金融語義、世界效果、授權與獨立驗收不可外包；計算、儲存、索引、呈現、測試執行、模型推論與工具管理都可外部化。** R2 P0-CIP 主軸把「權威守恆 × Typed Contract × 受限智能體執行 × 獨立驗證／Survival Veto × Execution Reconciliation × Evidence 回流」列為可逆閉環〔`R2_DESIGN_INTENT:SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md:L38-L46`〕；R3 能力鑑定也把「一套金融主權」與「沒有 SLO／效能反證，不新增 Kubernetes／多個資料庫／第二執行主權」並列〔`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1278-L1289`〕。
2. **外部工具只能提供能力，不能取得 Owner truth。** R2 P0-CIP 工程規則 R-01 明定「Reuse capability, not authority」〔`R2_DESIGN_INTENT:SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L597-L609`〕。因此，一個外部工具即使有最成熟的 solver、最漂亮的 UI 或最多的功能，也只能在 Port 後方作 supplier。
3. **不刪保護表換速度。** 最小化只能刪重複控制面、治理副本、第二 scheduler／DB／router／pipeline、非必要 UI 與安裝目錄，**不得刪除** R09 hard veto、R00 Human Authority、R13 世界事實、R16 Independent Checker、R18 Release Authority、Rights／PIT、HITL finite token、claim ceiling、OriginalID–Child–NEG–Requiredness–Oracle 或三 OFF 仍可用的界線。這些是安全與法位的降級紅線，不是可選功能。
4. **先外部、再薄接、最後才自建，且自建要以「不可外包的 invariant」為觸發。** R3 技術選型優先序為「原已存在／既有 BASE → 合格 Native → 已准入 OSS → 薄 adapter → 經 Need/FitGap 的新套件 → 有實證才新增服務」〔`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52`〕。本 lane 只把 FSDT、因果閘、授權／證據 reducer、世界事實邊界與 port schema 提前到 MVP；其他一切延後到有量測缺口才自建。
5. **所有「作者側 PASS」均不能升格。** 來源文件、hash、manifest、CI 綠燈、檢索命中、覆蓋率 1.0、模型自評或 local receipt，都只證明其自身 artifact 或結構；不證明 Owner 批准、runtime、Paper／Shadow、Broker 事實、production 或已安裝。R5 SST 自身就把 `claim_ceiling: AUTHOR_DESIGN_ONLY`、`host_state: HOST_PENDING`、`repo_binding: REPO_UNBOUND`、`fin_order: DENY` 寫在 frontmatter〔`R5_LEGACY_ARCHIVE:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L32`〕。


### 0.3 本 lane 的判決邏輯

本文不急著列工具，而先用三個問題切開每一個能力：第一，它是否決定「什麼在金融上正確」或「誰有權授權」？若是，留在 protected core。第二，它是否改變外部世界效果、資料權利或對帳事實？若是，至少保留最小邊界與 receipt，不能把效果直接交給工具。第三，它是否只是計算、儲存、檢索、呈現、執行測試或傳輸？若是，優先採用成熟外部元件，只加必要的 anti-corruption adapter。只有當一個能力同時牽涉 authority／effect／evidence，且沒有外部元件能在不移轉主權的前提下表達它時，才進入 §3 的 thin self-build。這個順序能讓「最大化外部導入」與「最小自建」同時成立，而不是口號上的二選一。

## 1. 不可外包／必須自建（MUST_SELF_KEEP／MUST_NOT_OUTSOURCE）

本節的判定不是「不想外購」或「偏好自寫」，而是以三種不可移轉性檢查：**authority**（誰有權簽署、否決、發行）、**effect**（誰能建立與撤回世界效果、去重與對帳）、**evidence**（誰能定義 claim ceiling、獨立判定與來源撤回）。若三者任一會因外包而移轉到 supplier 或工具，即列 protected core；可借用的只限表示、計算、檢索、儲存、傳輸、UI 與測試執行。

| ID | Protected invariant | 為何不能外部化（authority／effect／evidence） | 可外部借用 | 最小自建工件／介面 | 負例 |
|---|---|---|---|---|---|
| P-01 | 單一產品主根、Product Constitution、NonGoal、ActiveContractPointer 與 OwnerMap | authority：產品使命與責任邊界只能由原 Product／Human Authority 持有；外部框架的 tenant、workspace、agent、profile 或 repo 名稱都不是產品 owner，不能反向定義 SQS-THC | JSON Schema／Pydantic、Git、現有 HGK／Owner workflow、OpenSpec 僅作 lossless view | `ProductManifest`、`OwnerMap`、`AuthorityDecision`、`ActivePointer`；所有變更具有 scope、policy epoch、approver、expiry、revocation | 以 Hermes profile、Codex session、GitHub org、第二 repo 或 UI workspace 當第二產品根；以工具名或 alias 改寫 mission |
| P-02 | FSDT Financial Contract Kernel 是唯一金融語義與唯一 canonical financial writer | authority＋evidence：金融物件、幣別／單位／tick／lot／rounding、狀態、clock、error algebra 與 handoff 若由 Host、UI、vendor schema 或 agent 定義，整條研究、風控、執行與對帳鏈就沒有共同真相；FSDT 不可被第二 Kernel、RAG 或工具 schema 反寫 | Python、Pydantic／JSON Schema 做 representation；套用 NumPy／Decimal 做運算；外部 strategy、model、UI 只吐 typed candidate | `FinancialContract`、`CanonicalObjectEnvelope`、`ClockVector`、`FinancialErrorAlgebra`、`KernelPort`；單一 writer function，版本／SourceSHA／migration／LossReport 一體 | 讓 broker JSON、pandas column、XScript 變數、Prompt 或 ORM model 成為 canonical position／method；在同一 repo 建第二金融 Kernel；用未約束 float 或 guess default 補未知 |
| P-03 | R02／R09／R00／R13／R16／R18 的分權，與 Human Owner、SoD、HITL finite token | authority＋effect：R09 hard veto、R00 真人授權、R13 世界事實、R16 獨立檢查、R18 發行是保護角色而非功能名稱，不能由同一個模型換 profile 冒充；Human Owner 是單一人格，但不是可兼任所有保護角色的單一 principal | 外部模型、工具、psychological safety lens、諮詢顧問、計算庫；HumanGate 介面可用現成簽核或檔案 | `AuthorityContext`、`RoleBinding`、`SoDDecision`、`HumanApprovalToken{subject_hash, operation, target, scope, data_class, approver, issued_at, expiry, nonce, rollback}`、`VetoReceipt` | Maker 自批、R09 被 R00／AI／swarm majority 覆寫、同一模型三個 profile 當三個獨立 checker、token 跨 action row 重用、無 expiry／revocation |
| P-04 | 金融 domain contracts／schema、Canonical Objects、五個語義窄腰與 typed handoff | evidence＋authority：五窄腰（Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation）是跨域契約，不是五個可互換的 JSON；誰能改變哪一種物件、哪個階段可消費，必須留在產品法律位 | JSON Schema 2020-12、Pydantic、既有 FSDT 物件表、外部方法庫（AQT／Taleb／ICT&SMC）作 donor | `IntentEnvelope`、`MethodSpecEnvelope`、`RiskDecision`、`OrderIntent`、`ExternalFactEnvelope`、`EvidenceEnvelope`；每個 envelope 有 schema version、owner、SourceSHA、requiredness、POS/NEG、oracle、failure algebra | 把訊號當 OrderIntent、Setup 當 RiskAuthorization、Paper fill 當 BrokerFill、把相容欄位硬合併；缺 schema／clock／rights 仍默認成功 |
| P-05 | Requirement／SPEC 的 OriginalID–Parent–Child–NEG–Requiredness–Oracle 與雙向 lineage | evidence：若摘要、總表或 RAG 可以壓平 child requirement、negative case、requiredness 或 oracle，後續驗收與回溯就失去分母；authority：原始 Requiredness 只能由原 Owner／Reader 裁決，不能由作者或 LLM 降級 | Git、SQLite（ledger/index）、OpenSpec／Spec Kit 僅作 author view、外部 test runner、CKRS 作 locator 查找 | 一個 canonical `OriginalIDRef{namespace, id, parent, source_sha, span, requiredness, neg_refs, oracle_ref, writer, reader, state}` 與雙向 trace reducer；缺 child、NEG、oracle 或 owner 即 `TRACE_HOLD` | 用摘要替代原文、只留標題不保留 child/NEG、把 HARD 改 OPTIONAL、造第 35 個 ICT object 或第 80／83 之外的 B 數、把 440／513／54／378 當安裝數 |
| P-06 | FiveClocks／PIT／RightsEpoch／Retention／RuleSnapshot／Calendar／ClosedBar 的因果與權利判斷 | authority＋evidence：資料「存在」不等於決策時可知，也不等於 consumer 有權使用；rights、撤權、revision、市場規則、收盤棒與 decision cutoff 必須可在 replay 中重現，不能由資料供應商或檔案 mtime 決定 | DuckDB／Parquet／Apache Arrow 作列式分析與保存；SQLite WAL／FTS5 作 metadata／receipt／index；TWSE／TPEx 官方規則；licensed data provider | `ClockVector` 與 alias adapter、`RightsEpoch`、`RuleSnapshot`、`CalendarSnapshot`、`DatasetVersion`、`CausalGate`、`InvalidationEvent`；future／unclosed／revoked／stale／unknown 時拒絕或 HOLD | 用單一 timestamp 取代 FiveClocks；用 current rule 改寫過去；日 OHLCV 冒分鐘或盤中權利；忽略 `known_at > decision_as_of`；撤權後仍可讀 cache／index；把 `available_at` 猜成 `published_at` |
| P-07 | 獨立 validation／TQAEP／claim ceiling 與不可互補的狀態 ladder | evidence：validation 若由 maker、模型自評、CI 綠燈或商業平台分數決定，就不是獨立證據；claim ceiling 只能由授權證據支撐，不能由 hash、README、覆蓋率或檔案存在提升 | pytest／Hypothesis／Ruff、GitHub Actions、SBOM／SLSA／Sigstore 等產生 execution evidence；CKRS 僅作研究證據與 report-audit；外部 auditor 可讀 raw | `TQAEPCase`、`ExpectedObserved`、`ClaimRecord`、`ClaimCeilingReducer`、`ValidationReceipt`、`ReleaseEligibility`；maker 與 checker 分權、缺少 receipt 即 `HOLD` | 以 CI 綠燈、manifest hash、單元測試、LLM 自評或作者 PASS 宣 R16／R18；把 local receipt 當 host attestation；以歷史 claim 或行銷數字補測試缺口 |
| P-08 | Broker BoR／外部世界事實／R13 reconciliation 與 UNKNOWN query-before-retry | effect＋evidence：券商、交易所、清算與外部系統的事實只能由受權 external BoR 提供；SQS 可以保存、投影、比對與拒絕，但不能從 UI、Paper 或模擬器推導 BrokerFill；未知效果未向原世界 reader 查清前不得重試 | 券商／資料商正式 API（若有授權）、Fabric FDA Router／Lease 既有邊界、XQ／XS read-only 介面、Paper／Replay 模擬器（僅測試） | `ExecutionAttempt`、`BrokerFact`、`Fill`、`PositionDelta`、`ReconciliationCase{operation_id, status, world_reader, evidence_ref, retry_eligible}`；`UNKNOWN → HOLD → query` 狀態機與 idempotency key | GUI ACK、截圖、log、Paper fill、XQ 顯示成功當成交；UNKNOWN 盲重試或猜 `NOT_APPLIED`；由工具直接寫券商或重建第二 BoR |
| P-09 | HG-KSEOS 治理／發行、PolicyEpoch、WorkOrder、Effect Grant 與 Release | authority：正式治理、發行、權限與世界效果必須由原 HGK Issuer／PolicyEpoch／Release 鏈簽發；研究工具的 Goal／Plan／Lease 只能做受控研究與工程交接，不能自稱治理 issuer | 現有 HGK、Fabric Fabric／FDA、原生 Codex 的 plan／grant 概念（只作工程控制映射）、Git 與簽章工具 | `PolicyEpoch`、`WorkOrderRef`、`EffectGrantRef`、`ReleaseGate`、`HGKPort` 之唯讀投影與請求介面；AES／CKRS 只能寫本地 receipt，不能寫 HGK 或 Release truth | 以 AES activation／grant、CKRS manifest、作者 Blueprint 或 AI plan 假造 HGK Issuer；以研究報告自簽 Release；工具部署當成政策生效 |
| P-10 | 最小 anti-corruption ports 與 provider／tool admission | authority＋effect：若外部套件直接呼叫 canonical writer、DB、broker 或改變 gate，框架就把架構權限偷走；port 的責任是隔離 representation／protocol 與 domain semantics，同時保存 license、pin、probe、consumer、ProviderOFF、rollback、exit | JSON Schema／Pydantic、既有 adapter／SDK、套件管理與簽章工具；OpenSpec、MCP、skills、plugins 等只可作為被准入 supplier | 六個 logical ports（見 §3 的 TC-07）、`ProviderBinding`、`AdmissionReceipt`、`ProviderOffSwitch`、`LossReport`、`RollbackPlan`；任何未具名 provider 或越界 payload → `NOT_ADMITTED` | 讓外部工具直接 import FSDT 內部或寫 DB；把工具清單／440 目錄當安裝清單；沒有 exit／ProviderOFF 就進 critical path；第二 package manager、第二 router 或第二 runtime |
| P-11 | Append-only evidence／replay ledger 與 source withdrawal 傳播 | evidence：沒有不可變事件、收據、來源 SHA 與撤回級聯，claim ceiling、replay、rights 與事故恢復都無法證明；ledger 的權威在於 append-only 與可重播，不在於自寫資料庫 | SQLite WAL／FTS5、Git object／commit、檔案系統、現有日誌與 OTel；CKRS／AES ledger 只作研究／工程 receipt | `EventEnvelope{event_id, aggregate_id, seq, type, occurred_at, observed_at, actor, policy_epoch, source_sha, prev_sha}`、`Receipt`、`ReplayCursor`、`RevocationEvent`；純 reducer 重建 projection，不覆寫歷史 | 以 mutable table、ZIP、memory、UI log 當 canonical ledger；只刪主資料不撤回衍生索引／cache；replay 結果不同仍宣 PASS；把 hash 存在當作內容正確 |


### 1.1 三軸不可外包測試：八個容易誤判的邊界例

- **資料供應商 vs Rights／Rule 判斷：** 外部供應商可以提供合法的 Parquet／API bytes，也可以提供官方文件連結；但「這筆資料在 `decision_as_of` 是否可知、是否已收盤、特定 consumer／purpose 是否仍有 rights、當日適用哪個 RuleSnapshot」是 SQS 的 causal gate 判斷，不能由供應商預設為 true。供應商若因商業方便回傳 `available`，仍必須經 TC-03 重算；否則就只能作 reference。
- **Backtest library vs 獨立 validation：** DuckDB、NumPy、pandas 或任何回測 library 可以算出 equity curve、Sharpe、drawdown 與成本；但「OOS 分母是否完整、trial registry 是否揭露失敗試驗、成本／容量／TCA 是否足夠、Paper／Shadow 可否 promotion」是 R16／R18 與 claim reducer 的權責，不是 library 的輸出欄位。
- **LLM planner vs Owner／HumanGate：** Hermes、Codex 或其他模型可以拆任務、寫 plan、產生測試草稿與候選解，但「OwnerMap 是什麼、R00 是否批准、R09 是否 veto、這個 HITL token 是否覆蓋此 action row」不能由語言模型自報。模型愈強，愈需要把 authority 放在 model context 之外。
- **Vector／Graph 索引 vs Knowledge SSOT：** FTS5、Qdrant、Neo4j 或 GraphRAG 可以提高 recall，但 retrieval 命中的是 projection；若沒有 approved prose／contract、span、SourceSHA、rights 與 freshness，命中就只是候選材料。索引可重建，知識的 canonical 身分不能被索引供應商反向定義。
- **Workflow engine vs Gate／PhaseGraph：** 既有 scheduler 或 queue 可以負責等待、重試、lease 與 timeout，但不能決定金融 WF-01..06／W0–W8／D0–D8 的責任與 R09／R00 gate。工程工作流與金融相位是不同命名空間，不能因為都能畫 DAG 就合併。
- **XQ 畫面 vs 世界事實：** XQ／XS 的盤面、欄位、回報或截圖可以作為觀察輸入，但 GUI 顯示、Paper 成交與模擬器輸出都不能升成 BrokerFill；只有受權外部 BoR／world reader 可以決定 position／cash／fill，且 UNKNOWN 必須查清再決定是否重試。
- **方法書 vs 方法 Truth：** AQT、Taleb、TW-ICT、ICT&SMC、XQ／XS 的專業方法可以作為規則、風險語言與 test oracle 的 donor；但它們沒有 SQS／SWOF／FHS 的歷史連結，也不能取代原金融 Owner。引用一個方法不等於核准策略，更不等於實盤可獲利。
- **Spec view工具 vs PIPD Writer：** OpenSpec、Spec Kit 或 Blueprint Compiler 可以把 canonical requirement 轉成可讀視圖或施工清單；但若 round-trip 後遺失 OriginalID、Child、NEG、Requiredness、SourceSHA 或 Owner，那個視圖就不是 lossless，必須拒絕升格，原 PIPD／SBL Writer 仍是唯一 canonical。

### 1.2 外包失敗的五種形態

第一是 **authority leakage**：外部工具以 tenant、workspace、profile、role 或 model system prompt 冒充 Owner 或 Governance；表面只是權限設定，實際是把產品與金融主權搬到供應商。第二是 **schema capture**：先採用某個 vendor／DSL／database schema，之後所有 domain object 都為它讓路，造成 FSDT 被反向定義。第三是 **evidence inflation**：把 log、hash、coverage、search hit、CI 綠燈或 UI 成功當成 semantic／runtime／release 證據；這會使 claim ceiling 失效。第四是 **effect leakage**：外部工具直接觸發 browser、desktop、repo、broker 或資料寫入，繞過 scope、lease、ProviderOFF 與 reconciliation；世界效果一旦無法撤回，就不只是軟體 bug。第五是 **exit failure**：沒有 export、uninstall、rollback、fallback 或 licence 可撤回，導致工具成為單點依賴，最後只好把保護規則降級。這五種失敗正好對應 §1 的 authority／effect／evidence 三軸，也是為何 P-01 至 P-11 不能以「供應商也很專業」為由外包。

**Protected core 的工程結論：** P-01 至 P-11 不是 11 個服務，而是不可外包的責任面。可外購的是這些責任面的「表達、執行輔助、搜尋、計算、儲存與呈現」；不可外購的是「誰有權定義、誰能改變效果、誰能宣告證據成立」。這也解釋了為何 Phase 3 把 FSDT、R09、R00、R13、R16、R18、HGK 與 Rights／PIT 放在不可替代核心〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L32-L39,L50-L66,L86`〕。


### 1.3 保留保護不等於保留舊平台或全部文件工件

最小自建保留的是不可外包的責任與判斷，不是把 R1／R2／R3／R5 的每一個舊目錄、每一張總表、每一個治理解釋層都變成 runtime 模組。原 corpus 中的 13 冊 SQS 工程文檔、30 冊 FSDT 技術文檔、19 冊 ECP、92 DOC／81 H1 追蹤分母，主要價值是來源、設計原意、需求、反例、責任與可追溯 lineage；其中許多內容應留在知識與證據平面，只在需要時被 TC-01／TC-05／TC-08 引用，不應各自長成一個 registry service 或 control plane。R2 輕治理鑑定之所以說只需要五個唯一治理工件，正是要區分 canonical registry 與 derived views，而不是要求把所有矩陣都部署〔`R2_DESIGN_INTENT:SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L282-L292`〕。

這也說明「保留 R09、R00、R13、R16、R18」不等於要建造五個常駐 agent 或五個微服務；它們是責任 slot 與不可兼職的授權位置，可以用同一個本地程序中的純函式、不同 typed receipt 與外部原 Owner／HumanGate 來實現。相反地，若把它們做成五個各自有 scheduler／queue／DB／UI 的服務，不但更重，還會製造五套狀態與五個可被繞過的邊界。最小自建的正確形狀是「一個金融真相、數個責任契約、少數薄 reducer、可替換外部 supplier」；這也是後續所有 D-01..D-14 裁決的共同尺度。

## 2. 可大幅外部採用（OUTSOURCE_COMPONENT／ADOPT_OR_ADAPT）

### 2.1 五類決策與使用方式

- **A｜DIRECT_ADOPT**：成熟、介面清楚、可本地保存、可退出；用既有版本 pin 與 lockfile，先重用不重寫。
- **B｜THIN_ADAPTER**：外部能力可用，但必須在 SQS 邊界前後加 schema、rights、scope、audit、loss 或 projection adapter；adapter 只翻譯 representation，不翻譯 authority。
- **C｜CONDITIONAL_PILOT**：需量測 Need／SLO／Windows／Host／license／rights／Probe／ProviderOFF 才試點；不能在沒有證據時成為必要依賴。
- **D｜REFERENCE_ONLY**：方法、學派、benchmark、舊平台與外部研究只作 donor／negative fixture／設計參考，不可成為 canonical truth 或 strategy 有效證明。
- **E｜MUST_SELF_KEEP／DO_NOT_OUTSOURCE**：屬 §1 的 protected core；外部只能在 read-only／adapter／evidence 角色協助。

### 2.2 十七個技術區塊的 A–E 裁決

下表承接 Phase 2／Phase 3 的 17 技術區塊；「可借用」只代表本研究的採用邊界，不代表已安裝、已許可或已通過 Windows／Host qualification〔`R0_PHASE2:ckrs/research-report.md:L384-L434`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L48-L66`〕。

| 區塊 | 內容 | 類別 | 可外部採用（具名） | 薄接／保留邊界 |
|---|---|---|---|---|
| T01 | Native Agent Host | C（Hermes）；A（Native Codex 控制概念） | Native Codex／Codex CLI 作 bounded worker；Hermes Desktop／Chat 僅在真 Host probe 合格後作 optional UI | 不自建第二 AgentOS；不把 profile 當 R09／Owner；Host 未證只准 read／draft |
| T02 | Coding Executor | A／B | Codex CLI／SDK、Git、Git worktree、PowerShell／Python 標準工具 | 必須受 WorkOrder／WriteSet／grant／lease 約束；模型 provider 不等於 executor |
| T03 | Spec／PI／PD | B／C（view）；E（canonical writer） | OpenSpec、GitHub Spec Kit、SBL PIPD 原 Reader 作 round-trip 候選；OpenSpec 僅 lossless author view | 原 PIPD／SBL／ECP writer 不可被 second sidecar 取代；缺 OriginalID／NEG 回 `TRACE_HOLD` |
| T04 | Skill／TDD | A／B | pytest、Hypothesis、Ruff；Superpowers 只作精簡 method／reviewer 候選 | 外部 Skill 不等於 R16；金流 negative／edge／security fixtures 必須在自有 Oracle |
| T05 | Language／Schema | A／B | Python、Pydantic、JSON Schema 2020-12、uv／lockfile、YAML、Decimal 等 | schema 是 representation；circular import 或 optional 欄位不得破壞 Windows／XQ ABI 與必填欄 |
| T06 | Local State | A／B | SQLite WAL、SQLite FTS5、檔案系統；DuckDB 只作分析；Git 作版本 | 自寫 schema／ledger 薄層；不自寫 DB engine／queue；SQLite 不是 Broker／Microsoft KB SSOT |
| T07 | PIT Analytics | A／B | DuckDB、Parquet、Apache Arrow；必要時 Polars／pandas 作 ETL | 所有 read 經 rights／PIT／clock adapter；不得默升新 data format 或破壞舊 reader |
| T08 | Numeric／ETL | A／C | NumPy、SciPy、pandas；Polars／TA-Lib 只在有量測效能或相容性需求時試點 | 數值 library 只算數，不決定 MethodVariant／Oracle；研究輸出只到 candidate |
| T09 | Experiment／Research | C／D（工具）；E（Trial／Validation 真相） | MLflow、Qlib、skfolio、MAPIE、PyOD、pyextremes 等只在 Need／license／FitGap 後作 eval／pilot；FAR／AMSE／TrialRegistry 屬原研究體 | ECP HARD 與 DOC17 RESEARCH_ONLY 衝突保持 `HARD_SOURCE_FITGAP_HOLD`；不建第二 Trial SSOT、不自動 promotion |
| T10 | Knowledge／Retrieval | A／B（lexical）；C／D（vector／graph） | SQLite FTS5／BM25、精確 lexical、locator／evidence、CKRS；QMD optional；Qdrant／Neo4j／GraphRAG 只作 recall Need 試點或 reference | approved prose／contract 才是 SSOT；index／memory／graph 是可重建 projection；撤回必須級聯 |
| T11 | UX／Chart | C／D；A（唯讀呈現） | Markdown／TSV／JSON 報告；Hermes optional UI；Lightweight Charts／Streamlit／Plotly 只在有真實 UX Need 與 Host probe 時試點 | UI／dashboard 不進 runtime critical path；GUI ACK 不等於 Fill；不自建 UI framework |
| T12 | GitHub CI | A／B | GitHub Actions、lockfiles、CODEOWNERS、Syft／Cosign／SBOM／SLSA／Sigstore／OpenSSF | CI 只產生 evidence；R16／R18／Release 仍分離；hash 與 readback 不是 semantic truth |
| T13 | Agentic CI | C／D | gh-aw／GitHub agentic workflows 僅可作 read-only triage、review 或 diagnostic 候選 | 不成 critical path，不 merge／release／授予金融權限；屬 reference／pilot 而非核心 |
| T14 | XQ／XS／FDA／Desktop | B／C（依槽）；E（FDA Router／R13 world facts） | 既有 Fabric FDA Router／Lease／Capability Matrix、XQ／XS read-only、pywinauto／UIA 僅作受界 adapter 候選 | 七槽逐一 build／SKU／lease／rights 驗證；live submit 永 DENY；不建第二桌面控制或券商 router |
| T15 | Risk／Finance Core | E（protected）；D（方法 donor） | AQT／Taleb／TW-ICT／ICT&SMC 只作 method donor／reference；NumPy／SciPy 只作計算 | FSDT、R02／R09／R00／R13／R16／R18 全部保留；外部方法不得寫 veto／order／BoR |
| T16 | Observability／SRE | B／C | 本地 journal／SQLite receipts；OpenTelemetry、Prometheus、Grafana、Langfuse、Arize Phoenix 只在跨 consumer 可觀測 Need 時試點 | 不自建 SRE SSOT；metrics／log 不是 validated evidence；未知效果先 reconcile |
| T17 | Supply／Scale | A（供應鏈標準）；C／D（重型基礎設施） | GitHub、lockfiles、SBOM／SLSA／OpenSSF／Sigstore；Temporal、Restate、Kafka、Redis、PostgreSQL、TimescaleDB、Velero、Neo4j、Kubernetes 僅在實測瓶頸時個別試點 | 單機 Windows 不預設分散式基礎設施；不自寫 scheduler／queue／service mesh；保留 ProviderOFF 與 rollback |

### 2.3 明確「不要自建」清單

1. **不要自寫 scheduler／queue／workflow engine／AgentOS。** 以 Native Codex 的 plan／task／worktree 與 Git 為工程控制主軸；Temporal、Restate、Kafka、Redis、Kubernetes 只在有量測瓶頸時另案試點〔`R0_PHASE2:ckrs/research-report.md:L386-L411`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L50,L63,L88`〕。
2. **不要自寫 DB／儲存引擎／全文索引／檔案格式。** 使用 SQLite WAL／FTS5、DuckDB／Parquet／Arrow 與 Git；SQS 只維護 schema、rights、PIT、receipt 與 projection，不自造資料庫〔`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L99-L132`〕。
3. **不要自寫 RAG／向量／Graph／Memory 平台。** 先 SQLite FTS5／BM25、精確 lexical 與 anchor-first locator；Qdrant／Neo4j／GraphRAG／向量索引只在 Recall 缺口被量測且 rights 可傳播時單獨試點〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L40,L81`〕。
4. **不要自寫 spec compiler／package manager／blueprint compiler。** 原 PIPD／SBL／ECP 是 canonical writer；OpenSpec／Spec Kit 只作 view；AES Blueprint Compiler／CKRS 只作研究／工程 view 或 evidence，不建立第二規範權威〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L74`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L147`〕。
5. **不要自寫 experiment tracking／backtest framework／第二 Trial registry。** 既有 pytest／Hypothesis、NumPy／SciPy／pandas／DuckDB 可重用；MLflow／Qlib 等須先解 Requiredness 衝突與 FitGap；FAR／AMSE／Trial 的責任由原研究域保留〔`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L65,L1107`〕。
6. **不要自寫 CI／telemetry／SBOM／簽章系統。** 用 GitHub Actions／lockfiles、SBOM／SLSA／Sigstore／OpenSSF／Syft／Cosign 與 OTel 等外部工具；SQS 只留 evidence envelope 與 claim ceiling，不自建 CI 或 SRE 平台。
7. **不要自寫 UI framework／chart engine／dashboard。** 先 Markdown／TSV／JSON／報表；需互動時才評估 Lightweight Charts／Streamlit／Plotly 或 Hermes optional UI；人類可讀輸出是 projection，不是 runtime 輸入〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L42`；`R2_DESIGN_INTENT:TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md:L5-L23`〕。
8. **不要自寫第二金融 Kernel／第二 Risk Governor／第二 OMS／第二 BoR。** 這是 P-02、P-03、P-08 與 Phase 3 全部 14 域的單一主權紅線；外部只能是 adapter 或 supplier。
9. **不要自寫第二 PIPD／Issuer／Checker／Publisher／FDA Router。** 保留原 SBL `integrations/pipd/`、HGK Issuer／WorkOrder、R16 Checker、R18 Publisher、Fabric FDA Router／Lease；工具名稱與方法庫不得升成這些權威〔`R5_LEGACY_ARCHIVE:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1252-L1258`〕。
10. **不要自造方法 Truth 或資料 Truth。** AQT、Taleb、TW-ICT、ICT&SMC、XQ／XS 是 donor／reference；FinMind、Shioaji、TWSE／TPEx 等在 rights、license、entitlement 與 official rule 邊界下使用；只有受權資料與原方法版本可以進 domain contract。


### 2.4 外部採用的決策順序與供應商治理

外部採用要按「先決定不可外包 invariant，再選供應商，最後才決定是否寫 adapter」的順序。實作時先用 Need 與 Existing 檢查：如果原 repo／BASE 已有相同能力，優先重用；若沒有，才評估已准入 OSS；若 OSS 只能在特定 Host／Windows／版本下工作，就先做無狀態、可移除的 thin adapter；只有在 adapter 無法表達 invariant、或量測顯示 adapter 成本長期高於自建時，才考慮一個有 Fit/Gap 的新元件。任何情況下都不因工具受歡迎、GitHub stars、版本清單或 vendor 展示而直接進 critical path。

供應商治理至少要保留七個欄位：`capability_need`（哪個 domain 需要）、`original_requirement_ref`（哪個 OriginalID／Requiredness）、`license_and_rights`（程式授權與資料權利）、`version_pin_and_source`（不可變版本與 hash）、`host_windows_probe`（實際可載入／可呼叫的證據）、`consumer_ack`（下游接受範圍）、`provider_off_and_exit`（關閉、匯出、卸載、回滾策略）。若缺少 any 一欄，就只能 `REFERENCE_ONLY` 或 `PILOT_NOT_QUALIFIED`，不能說 `ACTIVE`。此治理本身就是 TC-07 的內容，不应外包给工具目錄或 marketplace。

外部工具的「成本」也不能只算安裝時間。若它引入第二套 schema、背景 daemon、常駐資料庫、不可匯出的資料格式、額外權限或需要另一套 scheduler，真實成本會報復性地轉為維護、升級、可觀測、法遵與退出成本。對最小 MVP 而言，**一個能由本地檔案保存、可 deterministic replay、可由標準工具檢視、可移除而不影響金融真相的供應商，遠比功能多但會奪取控制面的平台更可採用。**


### 2.5 供應商選擇與退出判準

選擇供應商時，先看它能否在不清空 SQS 邊界的情況下替換：若今天移除該工具，FSDT、clock／rights gate、R09 veto、R16 收據與 append-only ledger 是否仍完整？若答案是否定，就不是單純 supplier，而是 critical dependency，必須先降級或改採可退出方案。再看它是否接受 typed input／output；只能吃自然語言、要 SQS 把 canonical schema 貼進 prompt、或回傳不可驗的 narrative，最多只能作研究助理，不能進入決策主鏈。最後看它是否提供明確的 license、版本、安全、Windows／Host、成本與退出資料；缺少任何一項，就只能列在 reference／pilot，而不是 accepted。

退出判準也要在採用第一天就存在：可 export 的格式、可刪除的本機狀態、可關閉的 provider switch、可回滾的設定與可驗證的 LastGood。若工具寫入外部世界效果，還必須有 world reader 與 reconciliation；若工具只做索引或快取，則必須能從 canonical source 重建。這使得「外部最大化」不是把主權押在供應商，而是讓每一個 supplier 都成為可割捨的商品能力；也讓 SQS 在供應商漲價、停維護、版本不相容或安全事件時，仍可保留合法 read／draft／replay 與核心金融真相。

## 3. Thin Self-Build Surface：8 個薄元件，而不是第二平台

**設計原則：** 每個薄元件只做「typed schema＋確定性 guard／reducer＋fixture／negative test」，不自己做通用引擎；所有外部能力都經 TC-07 port 或 TC-04 projection 進來。複雜度上限以定性方式約束：**若需要自己的常駐 scheduler、queue、query optimizer、storage engine、UI framework、policy language、plugin marketplace 或第二套 canonical DB，即超出 thin surface。** 新增欄位必須有 OriginalID、owner、reader、negative case、oracle 與退出路徑；不滿足就回 `HOLD`。


### 3.1 八個元件之間的單向資料流

資料流必須保持單向：外部 provider 先經 TC-07 的 `ProviderAdmissionPort` 與 envelope；進入後由 TC-03 檢查 rights、PIT、rule、closed bar 與 alias；通過的 domain input 才可進入 TC-04 的 method／risk／decision waists，並在需要金融語義時呼叫 TC-02 的 `KernelPort`；所有 authority／scope／token／active pointer 檢查由 TC-01 負責；任何世界效果或外部事實只能經 TC-06；每個階段的 claim、negative、receipt 與撤回以 TC-08 追加記錄；最後 TC-05 依原 checker／TQAEP 決定可否維持或提升 claim。這條鏈上沒有「UI 直接寫 DB」、「研究工具直接送 broker」、「檢索結果直接改 FSDT」或「外部 method 直接設 Active」的邊。

反向流只允許以 candidate／proposal／learning 形式回到入口，並重新經過 TC-01、TC-03、TC-04、TC-05；不能以 mutation canonical truth 的方式回寫。這也是「Evidence 回流」的正確含義：回流的是可審查的 change proposal 與 learning candidate，不是绕过 gate 的新真相。

### 3.2 Thin surface 的合併與拒絕膨脹規則

八個元件可以共用同一個 Python package、同一個 SQLite 檔與同一個 schema registry，但邏輯責任必須可分辨；不能因為共用套件就互相 import 私有實作。每個 aggregate 只能有一個純 reducer；若兩個元件需要修改同一 aggregate，應以事件與明確 owner 分開，不得雙寫。新需求先檢查是否能由既有欄位、negative fixture 或 adapter 滿足；只有當它帶來新的不可外包 invariant、且沒有既有元件能承擔時，才允許增加第九個元件，並必須同時提出刪除或降級某個舊元件的條件。

每個元件都應可在沒有背景服務的單機模式下執行：輸入是版本化檔案或 SQLite rows，輸出是 typed packet／receipt／projection；成敗必須由 deterministic fixture 判別。若某元件需要網路、常駐 process、外部帳號或真 Host 才能做基本驗證，它已越過 thin surface，應回到 TC-07 的 provider admission，而不是把環境需求寫進 core。


### 3.3 分辨 thin surface 是否已長成第二平台的十個警訊

第一個警訊是同一種 aggregate 出現第二個 writer 或第二份 state；第二是新的元件自帶 scheduler、queue、daemon 或 background worker；第三是新增自己的資料庫引擎、查詢語言、快取叢集或索引格式；第四是把 UI／Notebook／Prompt 的狀態當成 canonical state；第五是工具清單變成安裝清單，或供應商目錄取代 provider admission；第六是每個 domain 各自長出自己的 gate、claim ceiling 或 release 流程；第七是同一份 OriginalID 被摘要、表格、RAG 與 registry 各自保存而無法雙向回查；第八是為了「統一」而把所有 port 合成一個通用訊息匯流排或 service mesh；第九是 local test／hash／CI 被文件寫成 Host／Runtime／R16／R18 證據；第十是新增功能時先問「能不能做成一個新服務」，而不是先問「是否只是既有 schema 的一個欄位或 adapter」。

只要出現任一警訊，正確動作不是再增加一層治理，而是回退到最小責任面：找出現有 TC 元件是哪一個 invariant 沒被表達，補 schema／fixture／adapter，而不是新增平台。這也是「最薄」和「可施工」能同時成立的原因：薄的不是責任，而是實作載體；完整保留的是 authority、effect、evidence 與退出路徑。

### TC-01｜Normative Authority & HG-KSEOS Bridge（責任：P-01、P-03、P-05、P-09）

- **承擔 invariant：** 單一產品主根、OwnerMap、SoD、Gate／Phase、OriginalID–Child–NEG–Requiredness–Oracle、HITL finite token、Release eligibility；HGK 只以外部 issuer／reader 角色被引用，不被複製。
- **對外 interface／typed schema：** `AuthorityContext`、`OwnerBinding`、`SoDCheck`、`GateDecision`、`OriginalIDRef`、`HumanApprovalToken`、`HGKWorkOrderRef`、`ReleaseEligibility`。所有決策都帶 `subject_hash`、`scope`、`policy_epoch`、`expiry`、`revocation` 與來源 locator。
- **複雜度原則：** 只做宣告式 registry、純檢查器與可重算 projection；不自帶 RBAC／SSO／IAM、流程引擎或簽核平台。既有 HGK／Owner 流程是唯一外部發行權威。
- **可接受 supplier：** JSON Schema／Pydantic、Git、SQLite receipts、現有 HGK／Fabric 介面、OpenSpec view。
- **驗收：** POS＝有效來源、owner、scope、token 可通過且 child／NEG／oracle 可回查；NEG＝第二 writer／owner、maker=checker、token 重用、缺 SourceSHA、缺 HGK receipt 全部 `DENY`／`HOLD`；Oracle＝固定 fixture、獨立 checker 收據、OriginalID 雙向 trace。
- **missing／UNPROVEN fallback：** `HOST_PENDING`／`REPO_UNBOUND`／`HGK_UNBOUND` 時只准 read／draft 與研究，不准發 grant、release 或改 active pointer。

### TC-02｜FSDT Contract Kernel Core（責任：P-02、P-04）

- **承擔 invariant：** FSDT 是唯一金融語義與 canonical financial writer；單位、幣別、tick／lot／rounding、狀態、clock、error algebra、版本遷移與 handoff 均在一個核心；外部 schema 只能映射，不能反向定義。
- **對外 interface／typed schema：** `FinancialContract`、`CanonicalObjectEnvelope`、`InstrumentIdentity`、`ClockVector`、`FinancialError`、`KernelPort`；輸出為 `IntentEnvelope`／`RiskDecision`／`OrderIntent`／`ExecutionEvent` 的 typed handoff，不接受未版本化 raw dict。
- **複雜度原則：** 單一 declarative schema registry＋純驗證／純轉換函數；不內建 broker、回測、資料庫或優化器。金錢與數量使用有約束的定點／Decimal 表示，禁止以未約束 float 當 canonical 值。
- **可接受 supplier：** Python、Pydantic／JSON Schema、Decimal、NumPy／SciPy（只做非 canonical 計算）、現有 FSDT repo 契約與 fixtures。
- **驗收：** POS＝同版本、同單位、同 formula 的契約可驗證且可 round-trip；NEG＝forged owner、currency mismatch、pending corporate action、missing clock、未知 schema、UI／vendor 反寫 → `REJECT`／`ABSTAIN`；Oracle＝contract fixtures、error algebra 測試、schema compatibility／LossReport。
- **missing／UNPROVEN fallback：** schema 或版本未綁、時鐘缺失、幣別／單位未知 → `NOT_ADMITTED`／`HOLD`，不得以 0、TWD 或 latest 預設補值。

### TC-03｜Causal Time／PIT／Rights／Rule Gate（責任：P-06）

- **承擔 invariant：** 資料只有在 `known_at`／`authorized_available_at` 不晚於 `decision_time`、bar 已收盤、規則與日曆有效、rights／retention／revision 滿足時才可進入決策；撤權與修訂必須向 derivations 傳播。
- **對外 interface／typed schema：** `ClockVector{event_time, observed_at, technical_ready_at, authorized_available_at, decision_time, order_time?}`、`AliasMap`、`RightsEpoch`、`RuleSnapshot`、`CalendarSnapshot`、`DataUseDecision`、`RevocationEvent`、`InvalidationGraph`。
- **複雜度原則：** 純時間／權利／規則 predicate＋小型 receipt 表；不內建 ETL、trading calendar 服務或資料平台；時鐘 alias 必須 explicit version mapping，禁止猜欄位。
- **可接受 supplier：** DuckDB／Parquet／Arrow 做列式讀取，SQLite／FTS5 做 metadata 與 receipt，TWSE／TPEx 官方規則與合法資料供應商提供 rights metadata。
- **驗收：** POS＝合法事件在 decision cutoff 前可用且 rights 有效、closed bar 與 rule snapshot hash 匹配；NEG＝future／unclosed bar／`known_at > decision_as_of`／撤權／rule stale／missing alias → `LOOKAHEAD_REJECT`／`RIGHTS_DENY`／`HOLD`；Oracle＝固定時間軸、假日／盤中／修訂／撤權 fixtures。
- **missing／UNPROVEN fallback：** 資料 rights 未綁或規則未知只准合法歷史 replay／read；不得做 current decision、不得升格為盤中或即時；alias 未解即 HOLD。

### TC-04｜Decision & Risk Waist Contracts（責任：P-03、P-04、P-06）

- **承擔 invariant：** Signal ≠ OrderIntent；Setup ≠ RiskAuthorization；NoTrade 是合法成功；Approval ≠ Submit；R09 veto 與 R00 human authority 不可被 Agent／模型投票、UI 或 prompt 改寫。
- **對外 interface／typed schema：** `SetupQualification`、`TradeHypothesis`、`RiskBudget`、`RiskDecision{subject_hash, limits, expiry, veto}`、`HumanApproval`、`OrderIntent`、`NoTradeRecord`；五窄腰以 tagged union 分型，階段不可互換。
- **複雜度原則：** 合約 schema＋純 guard／reducer；不自帶最佳化器、風控計算平台、OMS、策略引擎或 portfolio service。數值計算可由外部 library 執行，但其輸出只是輸入，不是授權。
- **可接受 supplier：** NumPy／SciPy 等計算庫、AQT／Taleb 的參考規則（只作 donor）、外部 optimizer 或 model 作 candidate supplier。
- **驗收：** POS＝有來源的 hypothesis 經 R09／R00 後可以產生 NoTrade 或 Paper candidate；NEG＝無 invalidation、過期 setup、缺 risk budget、未知 limits、AI 覆寫 veto、直接把 setup 寫成 OrderIntent → `NO_SETUP`／`NO_TRADE`／`DENY`；Oracle＝五窄腰 fixture 與 ruin／unknown／irreversibility negative tests。
- **missing／UNPROVEN fallback：** 缺 method、risk limits、owner、clock 或 approval 時，預設 `NO_TRADE`／`HOLD`；不得用分數、收益率或模型信心補位。

### TC-05｜Independent Validation & Claim Ceiling Reducer（責任：P-07、P-11）

- **承擔 invariant：** Maker 不得自簽，R16 與 R18 分離，TQAEP 的每個 claim 都要能追到 POS／NEG／Oracle、來源 SHA 與 observed raw；claim ceiling 只能依證據分層，不能由 hash、CI、覆蓋率或作者宣告抬升。
- **對外 interface／typed schema：** `TQAEPCase`、`ExpectedObserved`、`ValidationReceipt`、`ClaimRecord`、`ClaimCeiling`、`UnresolvedTT`、`ReleaseEligibility`；每個 receipt 指明 candidate／scope／host／policy epoch／checker。
- **複雜度原則：** 純 reducer＋fixture registry；不自建 BI、測試管理 SaaS 或 LLM judge。測試執行交給 pytest／Hypothesis／CI，獨立判定留給原 checker。
- **可接受 supplier：** pytest、Hypothesis、Ruff、GitHub Actions、SBOM／簽章工具、CKRS report-audit／evidence ledger（只作研究證據）。
- **驗收：** POS＝獨立 checker 收據與 candidate hash 相符且 POS／NEG／Oracle 完整，方可維持對應 claim；NEG＝maker self-attest、stale hash、只測 POS、LLM 自評、報告 coverage 1.0 → `HOLD`／`FAIL_CLOSED`；Oracle＝TQAEP fixtures、tamper case、missing receipt case。
- **missing／UNPROVEN fallback：** 無獨立收據只到 `DESIGN_ONLY`／`TEST_ENV_ONLY`；不可宣 runtime、Paper／Shadow、release 或 production。

### TC-06｜World Fact／BoR／Reconciliation Port（責任：P-08）

- **承擔 invariant：** OrderIntent ≠ SubmitAttempt ≠ BrokerAck ≠ Fill；只有受權外部 BoR／world reader 的事實可以進入持倉、現金、PnL 與 reconciliation；UNKNOWN 必須 query-before-retry。
- **對外 interface／typed schema：** `ExecutionAttempt`、`BrokerAck`、`Fill`、`PositionDelta`、`CashDelta`、`BrokerFactEnvelope`、`ReconciliationCase`、`RecoveryReceipt`；具 `operation_id`、idempotency key、reader id、evidence ref、retry eligibility。
- **複雜度原則：** 純狀態機＋append-only receipt；不自建券商 gateway、下單伺服器、第二 OMS 或第二 BoR。實際外部效果必須走原 FDA Router／Lease 或授權 BoR。
- **可接受 supplier：** 合法 Broker／清算 API、Fabric FDA Router／Lease／read-only XQ observation、Paper／Replay simulator（只作測試）、SQLite journal。
- **驗收：** POS＝受權 fact 能對帳至 position／cash 並且 unknown 被關閉；NEG＝GUI／Paper／mock 冒充 fill、UNKNOWN 盲重試、缺 world reader、缺 reverse／reconcile → `HOLD`／`DENY`；Oracle＝broker fixture、duplicate event、lost ACK、partial write 與 crash replay。
- **missing／UNPROVEN fallback：** 無合法世界 reader 或 broker 憑證、host 未綁 → `HOST_PENDING`／`OUT_OF_SCOPE`；只保存 intent 與 read-only evidence，`FIN_ORDER=DENY`。

### TC-07｜Anti-Corruption Ports & Provider Admission（責任：P-10）

- **承擔 invariant：** 外部能力只能經最小 port 進入，不得取得 canonical writer、UI 不能改金融語義、工具不能繞過 gate；任何 provider 都必須可 pin、可撤、可 ProviderOFF、可回滾。
- **對外 interface／typed schema：** 本 lane 主張把 R2 的九個候選 port 壓成 **六個 logical ports**：`KernelPort`（FSDT typed handoff）、`ControlPort`（Host／Worker／WorkOrder／Gate）、`DataKnowledgePort`（rights-bound dataset／index／evidence）、`ResearchPort`（method／quant／backtest candidate）、`ExecutionFactPort`（observation／BoR／reconcile）、`ProviderAdmissionPort`（tool／plugin／skill lifecycle）。共同 envelope 至少含 `subject_id, schema_version, source_sha, rights_epoch, policy_epoch, scope, purpose, effect_class, idempotency_key, provider_off, rollback`。
- **複雜度原則：** 只有 interface schema、payload validator、admission reducer、probe／exit registry；不自建 ESB、API gateway、service mesh、plugin marketplace、第二 package manager 或第二 AgentOS。
- **可接受 supplier：** JSON Schema／Pydantic、既有 FSDT／HGK／FDA SDK、OpenSpec view、SQLite receipts、Git、外部套件與簽章工具。
- **驗收：** POS＝具名 provider 有 license／version／probe／consumer／exit，payload 只經 port 且不改 canonical truth；NEG＝未 pin／未 license／未知 host／payload 含 effect escalation／偽造 approval → `NOT_ADMITTED`／`NACK`；Oracle＝port contract tests、ProviderOFF 測試、越 scope 測試。
- **missing／UNPROVEN fallback：** provider 未綁或 probe 未完成 → `NOT_ADMITTED`；SQS 以 read／draft 或本地離線工具繼續，不得把工具列入 critical path。

### TC-08｜Append-only Evidence／Replay Ledger（責任：P-07、P-11）

- **承擔 invariant：** 事件、收據、來源 SHA、policy epoch 與撤回事件不可被覆寫；同一事件序列可重播同一 projection；hash／readback 與 semantic claim 分層，缺來源、缺 receipt 或 tamper 即 fail closed。
- **對外 interface／typed schema：** `EventEnvelope{event_id, aggregate_id, seq, type, occurred_at, observed_at, actor, policy_epoch, source_sha, payload_sha, prev_sha}`、`Receipt`、`ReplayCursor`、`RevocationEvent`、`ProjectionView`。只使用 SQLite WAL／FTS5 schema、索引與純 reducer，不自寫 storage engine。
- **複雜度原則：** 單一 append-only table 與少量 projection view；不引入 event-sourcing framework、訊息佇列、第二 DB 或第二 scheduler。
- **可接受 supplier：** SQLite WAL／FTS5、Git、檔案系統、CKRS／AES 的 local manifest（只作研究／工程 receipt）。
- **驗收：** POS＝重播事件序列得到相同 projection，所有 claim 可追到 raw 與 source；NEG＝覆寫過去事件、缺 receipt、hash mismatch、撤回後仍讀取 → `QUARANTINE`／`HOLD`；Oracle＝replay determinism、tamper、wipe／restore、revocation propagation fixtures。
- **missing／UNPROVEN fallback：** ledger 不可讀或備份未驗 → 只讀／禁止新效果；不得用 projection 反推 canonical truth。

**Thin surface 的防止膨脹規則：** 這 8 個元件合計只允許一個 canonical financial writer、一個 authority／receipt projection、一套 append-only ledger schema；不同 domain 可有多張表或不同 view，但不得各建自己的 state reducer、registry、scheduler、queue、gate、release authority 或第二 DB。任何新增功能先問：它是否只是既有元件的一個 schema 欄位、adapter 或 projection？若是，就不新增服務；若不能回答 owner、reader、negative、oracle 與 exit，就不准入。

## 4. 對 14 域的 minimality 裁決（D-01..D-14）

下表把 Phase 3 的 14 個核心域逐一裁成「保留什麼、外部用什麼、薄接在哪、絕不建什麼、最低怎麼驗」。類別字母沿用 §2：A 直接採用、B 薄 adapter、C 條件試點、D 只參考、E 必須自建／保留。來源 locator 以 Phase 3 總表的 D-01..D-14 為主，並回到 Phase 1／2／3 與原 corpus 的關鍵原文。

| Domain | must_keep／protected | adopt_external（具名） | thin_glue | delete_or_do_not_build | 最小驗收 | 來源 locator |
|---|---|---|---|---|---|---|
| D-01 Product／Identity／Authority／Control Plane | **E** 單一產品主根、OwnerMap、NonGoal、Gate、ActivePointer、ClaimCeiling、route-back；禁止第二 root／owner | A：Git、JSON Schema／Pydantic；B：現有 HGK／Owner workflow、OpenSpec view | TC-01；把 owner／scope／phase／gate／claim ceiling 做一個 reducer，其他都是 projection | 第二產品 root、第二 Owner、第二 governance platform、以 alias／tool name 改寫 mission | POS：合法 owner／scope 可定位且 active pointer 唯一；NEG：第二 root、作者自簽、越 scope → DENY／HOLD；Oracle：owner-map 與 pointer fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L31`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L134-L142`；`R2_DESIGN_INTENT:SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L178-L205` |
| D-02 FSDT Financial Contract Kernel | **E** 唯一金融 Kernel／唯一 canonical financial writer；units、currency、state、clock、error algebra、handoff；vendor schema 不得反寫 | A：Python／Pydantic／JSON Schema／Decimal；D：AQT／TW-ICT／Taleb 只作方法 donor | TC-02；representation 與 domain semantics 分離，`KernelPort` 只帶 typed handoff | 第二金融 Kernel、第二 writer、ORM／broker schema 當 canonical、未約束 float、缺 schema 默認成功 | POS：同版本單位／formula 可 round-trip；NEG：forged owner、currency mismatch、pending action、未知 schema → REJECT／ABSTAIN；Oracle：contract／migration fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L32`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L181-L198`；`R2_DESIGN_INTENT:SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L211-L222` |
| D-03 Time／PIT／FiveClocks／Market／Rights | **E** FiveClocks、PIT、RightsEpoch、Retention、RuleSnapshot、Calendar、ClosedBar、revision lineage；future／revoked／unknown fail closed | A：DuckDB／Parquet／Arrow、SQLite FTS5；B：TWSE／TPEx 官方規則與合法資料 metadata；C：external provider | TC-03；所有 read 經 causal gate，alias 明確版本化，資料庫只保存不解釋 | 單一 timestamp 取代五時鐘、自寫 storage engine、current rule 改過去、日資料冒分鐘／盤中、忽略 rights | POS：合法且 known／available≤decision、closed bar、rules／rights 有效；NEG：future、unclosed、撤權、rule stale、alias 不明 → LOOKAHEAD_REJECT／RIGHTS_DENY；Oracle：calendar／revision／revocation fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L33,L56`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L99-L156`；`R1_SQS_THC:【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L396-L436` |
| D-04 Context／Evidence／Universe／Candidate／ICT-SMC／Scenario | **E** domain method contracts、Setup／Scenario／Invalidation／Expiry、NoTrade／Abstain；ICT canonical、SMC auxiliary | A：NumPy／SciPy／pandas；C／D：R4 TW-ICT、ICT&SMC、AQT 作方法 donor；TA-Lib／Polars 只在量測後試點 | TC-04／TC-07；method output 只進 `ResearchPort` candidate，不可直通 OrderIntent | 第二方法 truth、自動 alpha 工廠、LLM 主觀圖形判斷、虛構第 35 object；把 OHLCV 當 order flow | POS：完整 evidence→universe→setup 產生 candidate 或合法空候選；NEG：無 invalidation／期限、BOS/MSS 混名、pivot repaint、unknown → NO_SETUP／ABSTAIN；Oracle：MethodVariant／PIT／negative fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L34`；`R4_PRO_TECH_DOC:TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-05_2026-07-29_r2.md:L51-L55`；`R4_PRO_TECH_DOC:AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-04_2026-07-24_r1.md:L142-L150` |
| D-05 RBWI／Finance Workflow／HITL／PhaseGraph | **E** 6 WF／18 金融相位、T0／T1、JobCard、HITL、Stop／Incident／Recovery、人類操作責任；不與 PH／WnM 混名 | A：Git／worktree；B：Native Codex／既有 HGK／WorkOrder；C：Hermes optional UI、外部 Kanban 只作視圖 | TC-01／TC-04；把金融 WF 當 domain contract，不把 planner UI 當流程 owner | 第二 scheduler／queue／AgentOS、Kanban 當 control truth、PH 當金融 W0、auto-submit | POS：核准範圍內之 NoTrade／Paper／Replay 可回放且有 stop／resume receipt；NEG：盤中改已核准 Method／Risk／Tool、signal=order、approval=submit、token 重用 → DENY；Oracle：WF／HITL／crash recovery fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L35,L54`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L350-L359`；`R2_DESIGN_INTENT:SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HITL_ACTION_TIER_MATRIX.md:L22-L33` |
| D-06 Independent Validation／Portfolio Risk／Survival | **E** Maker≠Validator≠Risk Owner≠Human Approver≠Survival Veto；R09 hard veto、R00、ruin／unknown／irreversibility、NoTrade | A：NumPy／SciPy 作計算；D：Taleb 六 Hard Gates、AQT 風險分離作 method reference；外部 optimizer 只作 candidate | TC-04／TC-05；風險決策是 typed contract 與 veto reducer，不是第二量化平台 | 第二 Risk Governor、第二 optimizer、AI／swarm majority 覆寫 veto、以平均分或收益補生存否決、unknown 當 0 | POS：合法 limits／budget／veto 與 NoTrade 可記錄；NEG：maker 自簽、缺 live monetary limits、ruin／unknown 被分數抵銷 → FIN_DENY／NO_TRADE；Oracle：hard-gate／stress／ruin fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L36,L59`；`R4_PRO_TECH_DOC:塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-01_2026-07-28_r2.md:L82-L94`；`R4_PRO_TECH_DOC:AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md:L33-L38` |
| D-07 Decision Compiler／Execution／BoR／Reconciliation | **E** DecisionArtifact≠Approval≠OrderIntent、Attempt≠Ack≠Fill、BoR 外部事實、R13、UNKNOWN query-before-retry、FDA／Lease 邊界 | B：XQ／XS read-only、Fabric FDA Router／Lease、授權 Broker API；C：pywinauto／UIA 僅受界 adapter；A：SQLite receipt、Git | TC-04／TC-06；execution 是 event＋receipt＋reconcile reducer，不是 gateway／OMS | 第二 OMS／broker router／Book of Record、GUI ACK／Paper fill 冒充 BrokerFill、UNKNOWN 盲重試 | POS：受權世界 fact 可 reconcile 到 position／cash；NEG：模擬或 UI 假成交、未知效果、缺 reverse／rollback → HOLD／DENY；Oracle：lost ACK／partial write／duplicate／replay fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L37,L60`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md:L65-L72`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1252-L1256` |
| D-08 Research／Backtest／Experiment／Validation／Paper-Shadow | **E** ResearchQuestion→frozen dataset→OOS／walk-forward→cost／capacity／TCA→independent validation→Paper／Shadow／promote／rollback；Paper≠Shadow≠Live | A：pytest／Hypothesis、DuckDB／Parquet、NumPy／SciPy／pandas；C：MLflow／Qlib 條件式；D：skfolio／MAPIE／PyOD／pyextremes 等候選 | TC-05＋ResearchPort；研究平台只送 candidate，TQAEP 與 claim ceiling 留在自有核心 | 第二 Trial SSOT、第二 backtest platform、in-sample／單一 Sharpe／LLM 自評 promotion、Paper 直升 Live | POS：凍結資料與成本／容量齊全，經獨立 validation 才可 Paper／Shadow；NEG：lookahead、漏 trial registry、忽略 cost／capacity、無 negative probe → HOLD／FAIL；Oracle：PIT／OOS／trial registry／cost fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L38,L65`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md:L125-L134`；`R4_PRO_TECH_DOC:AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-12_2026-07-24_r1.md:L549` |
| D-09 Knowledge／RAG／Memory／Replay／AIKD／NRTV | **E** approved prose／versioned contract 是 SSOT；anchor-first、citation、rights／freshness／revocation propagation；RAG／memory／KG 只能 derived projection | A／B：SQLite FTS5／BM25、精確 lexical、CKRS、Git；C／D：QMD optional、Qdrant／Neo4j／GraphRAG 只作 recall Need 試點或 reference | TC-08＋DataKnowledgePort；SourceCapsule／AnchorMap／GroundingBundle 以 locator 和 rights 為先 | 第二 RAG／Graph／Memory SSOT、raw stuffing、citation 無 span、撤權後仍讀、memory 自動成 truth | POS：每個 claim 有可回查 locator／span，retrieval 在 rights 內且可重建；NEG：無來源、broad locator、撤權後命中、KG／memory 未經 promotion → REJECT／HOLD；Oracle：anchor／revocation／replay fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L39,L81`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L78-L80`；`R4_PRO_TECH_DOC:AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-11_2026-07-24_r1.md:L37-L39` |
| D-10 AgentOS／Harness／Roles／Skills／Prompts | **E** Control Truth 與金融 Truth 分離、角色是責任 slot 非 agent 數、WorkOrder／Gate／Receipt、bounded host／worker；單人不等於可兼任保護角色 | A：Native Codex／Git／worktree；B：現有 Hermes／Host／SDK 只作 optional UI／adapter；A：pytest／Hypothesis 作 harness 測試 | TC-01／TC-07；以 `ControlPort` 包住 Host／Worker，所有狀態變更留 receipt | 第二 AgentOS／queue／scheduler、角色扮演假裝組織獨立、以 profile 當 R09、未 probe Host 當已安裝 | POS：受權 bounded worker 可在 scope 內工作並回傳 raw／receipt；NEG：同模型切角色當獨立、越 scope、沒有 host probe、UNKNOWN 盲重試 → DENY／HOLD；Oracle：role／scope／crash／resume fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L40,L54,L63`；`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md:L69-L73`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L381-L407` |
| D-11 CFSES／Tools／Providers／Repository Delivery／Supply | **E** provider admission、license／pin／probe／consumer／ProviderOFF／exit、SBOM 與 repo 邊界、原 PIPD／HGK 權威；外部工具不得改 canonical | A：Python／Pydantic／JSON Schema／uv、pytest／Hypothesis／Ruff、GitHub Actions／lockfiles、SBOM／SLSA／OpenSSF／Sigstore；B：OpenSpec／Spec Kit view；C：Hermes、gstack、Superpowers | TC-07；Provider registry 只做 admission／readback，不自建套件平台或 CI | 第二 package manager／spec compiler／tool platform、把 440／513 當安裝、未 pin／未 license 先用、硬件相依未 probe | POS：具名 provider 的 provenance／probe／consumer／exit 完整且可 ProviderOFF；NEG：未知版本、缺 license、HARD 被私降、工具直接寫 FSDT → NOT_ADMITTED／DENY；Oracle：admission／ProviderOFF／rollback fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L41,L62`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52,L1107,L2573` |
| D-12 Reporting／Operator Surface／UI | **E** 報告／UI／Dashboard 是 derived projection；人類可讀 on-demand；XQ／GUI 僅 read-only observation，非 execution truth；顯示 UNKNOWN／stale | A：Markdown／TSV／JSON；C：Hermes optional UI、Lightweight Charts／Streamlit／Plotly；B：XQ／XS read-only adapter | TC-04／TC-06 projection；所有顯示由 canonical receipt 生成，UI 不持有 write path | 第二 UI framework／cockpit SSOT／dashboard 下單、GUI ACK 當成交、Notebook 自評當驗證、報告存在當 runtime | POS：可由 canonical packet 重建報告／視圖並明示 stale／UNKNOWN／來源；NEG：UI 直接改狀態、缺來源仍顯示 PASS、截圖當 Fill → 不生成／DENY；Oracle：read-only projection／stale／error fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L42,L82`；`R2_DESIGN_INTENT:TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md:L5-L23`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1250-L1258` |
| D-13 Governance／Evidence／Claim Ceiling／Owner Checker | **E** Owner Truth Matrix、四 Truth／Evidence Plane、Maker／Checker／Approver／Veto／Release 分權、claim ceiling、HITL finite token、R16／R18 不被 AES 取代 | B：SQLite receipts、Git、CKRS／AES local manifest 只作研究／工程證據；A：pytest／Hypothesis 作 evidence 產生器 | TC-01／TC-05／TC-08；OwnerMap、claim reducer 與 append-only ledger 是同一治理閉環 | 第二 HGK／Issuer、Maker=Checker、CI／hash／報告自簽、以 local receipt 冒充 owner 或 host attestation、production 宣稱 | POS：權責分離、每個 claim 有 ceiling 與 receipt，release 需外部 gate；NEG：作者自簽、缺 R16／R18、coverage 1.0、hash pass 冒充 semantic PASS → HOLD／FAIL_CLOSED；Oracle：claim ladder／SoD／tamper fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L43,L65`；`R2_DESIGN_INTENT:SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L648-L664`；`R5_LEGACY_ARCHIVE:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31` |
| D-14 External Integration／Method Ecosystem／AES-CKRS | **E** SQS 金融主權與 port 邊界；外部方法、SWOF／FHS、AES／CKRS 只能在 admission／read-only／evidence 角色；三 OFF 下核心仍可用 | B：Native Codex／Git 作工程控制；CKRS 0.7.0／AES 1.0.0 local receipts 只作研究／工程控制；C／D：SWOF SW-01..08、FHS S1–S5、GENIE、AQT／Taleb／TW-ICT 只作 reference 或 optional port | TC-07／TC-08；所有外部整合先過 port／admission，三 OFF 是 baseline；不以外部平台作 runtime 前提 | 第二金融 Writer／Risk Governor／HGK、以 SWOF／FHS 為硬基座、以 AES receipt 當 R16／R18、把外部 method output 直升 Active | POS：`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可 read／draft／合法研究／replay；NEG：缺 ABI／owner／rights、ProviderOFF 使核心失效、外部方法自升 Active → OUT_OF_SCOPE／HOLD；Oracle：三 OFF／八 port／Seam／ProviderOFF fixtures | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L44,L92`；`R5_LEGACY_ARCHIVE:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`；`R0_PHASE2:replacement/sw-of-fhs-to-aes-upgrade-matrix.md:L10-L19,L61-L78` |

**14 域的最小化結論：** D-01、D-02、D-03、D-06、D-13 的核心是 authority／時間／風險／證據，不能為了快而外包；D-04、D-05、D-07、D-08、D-09、D-10、D-11、D-12、D-14 的「功能」大量可由外部成熟能力提供，但每一個都必須經過共同的 authority registry、causal gate、port admission 與 claim reducer。14 域不是 14 個平台，而是同一條金融產品生命線上的 14 組責任；任何一域的「外部採用」都不能提升為對其他域的寫入權。


### 4.1 三個最常見的過度自建反例

**反例一：把方法庫當成第二研究平台。** D-04 的價值是把 Context、EvidenceStack、Universe、ICT／SMC、Scenario、Setup 與 Invalidation 做成可拒絕的 domain contracts；外部 TW-ICT、ICT&SMC、AQT、Taleb 只提供方法詞彙、案例、公式或 oracle 候選。若為了「支援更多方法」而自建方法編譯器、策略市集、因子雲或自動競賽平台，就把 D-04 從研究產品膨脹成另一個研究 OS。最小的做法是讓每個 MethodVariant 只是一個有版本、有 PIT／成本／negative fixture 的 typed package，外部方法經 ResearchPort 進來，失敗時回 ABSTAIN 或 NO_SETUP。

**反例二：把研究驗證流程做成第二回測平台。** D-08 不可外包的是 frozen dataset、TrialRegistry、OOS／walk-forward、cost／capacity／TCA、Paper／Shadow 分離與獨立 validation；不是回測迴圈、資料快取或圖表引擎。DuckDB／Parquet／NumPy／pandas／pytest 已能提供大量商品能力；若自建一套專屬 experiment runner、dashboard 與 model registry，就會與 MLflow／TrialRegistry 及原 ICC 流程重複。最小做法是以 TC-05 的 claim reducer 與 TC-08 的 receipt 為主，外部 runner 只提供 raw 與 candidate。

**反例三：把共享 port 與工具目錄做成第二控制面。** D-11／D-14 的 SWOF SW-01..08、FHS S1–S5、GENIE、440／513 與工具目錄，是需求、參考與 optional read-only port 的來源；不是要建立 8 個新服務或 440 個 adapter。最小的做法是先把 TC-07 的六個 logical ports 與 ProviderOFF 做好，三 OFF 下 SQS 仍可讀、可 draft、可合法 replay；任何新增 port 都必須證明消費者、effect class、rights、exit 與 negative fixture，否則只留 reference。

## 5. Sizing／波次：MVP-first 的先外部、薄接與何時才自建

### 5.1 重排原則

Phase 2 的 U0–U7 與 Phase 3 的 U0–U7 已把 Owner 邊界、crosswalk、TRC、WnM／B、AES 控制與獨立發行分開〔`R0_PHASE2:ckrs/research-report.md:L586-L609`；`R0_PHASE3:ckrs/research-report.md:L517-L528`〕。本 lane 不改這些波的權責，只把它們對 minimal-self-build 重排為 **M0–M6**：先接外部商品能力，再建立最小不可外包核心，最後才在量測缺口出現時補工具或方法；所有波次都只是提案，不是已執行。

| 波次／對映 | 先做什麼（外部優先） | 何時才自建 | 出口 Gate／驗收 | 不可越界 |
|---|---|---|---|---|
| M0／U0（PH00 導航） | 凍結單一產品主根、OwnerMap、14 域、三 OFF baseline、R02／R09／R00／R13／R16／R18 與 claim ceiling；只用現有 HGK／Owner 介面做 read-only 對照 | 只建 TC-01 的 registry schema 與決策清單；不寫新平台 | 每個邊界有 owner／scope／source locator；缺件清單化 HOLD | 不在本研究中自簽 owner、issuer 或 release；不偷降 HARD |
| M1／U1（PH01 BL-01 金融 MVP） | 先採 SQLite WAL／FTS5、DuckDB／Parquet／Arrow、Python／Pydantic／JSON Schema、pytest／Hypothesis；以合法資料與現有 method donor 做封閉研究 | 建 TC-02 FSDT 最小 contract＋TC-03 causal gate＋TC-04 NoTrade／Paper contract＋TC-08 append-only schema；不自建 ETL、DB 或 scheduler | 合法資料→Context→ICT／SMC→Scenario→R09→NoTrade／Paper→可重開報告；future／unclosed／revoked／unknown 均 fail closed；POS／NEG／Oracle 有 fixture | 不把 OHLCV 當 order flow；不把 Paper／Replay 當 Broker；不為 MVP 刪 R09／R00／HITL／rights |
| M2／U2（PH01 工程 slices；驗證面） | 先接 Native Codex／Git worktree、pytest／Hypothesis／Ruff、GitHub Actions／lockfiles；外部 runner 只產生 raw evidence | 建 TC-05 的 TQAEP／claim reducer 與 TC-07 六個 logical ports；若現有 HGK／FDA 已有 read-only 介面，只做 adapter | 每個 claim 有 SourceSHA、POS／NEG／oracle、raw receipt、maker／checker 分離；缺 receipt → HOLD；ProviderOFF 仍可 read／draft | 不以 CI、hash、AES local receipt 或 reviewer 名稱假裝 R16／R18；不建第二 AgentOS |
| M3／U3–U4（PH02–03 相容與三 OFF） | 把 SWOF SW-01..08 與 FHS S1–S5／七根全部降為 optional read-only／reference；先驗三 OFF 下核心仍可用；Hermes 只作真 Host probe 後的 UI candidate | 只為三 OFF 暴露必要端口與 receipt，不重寫 FHS／GENIE／SWOF；不自建跨庫控制面 | 三 OFF smoke／replay；外部 ABI 未綁只影響受影 consumer；SWOF_OFF 不使 FSDT／R09 失效；`all_batches_done` 不等於 W PASS | 不把 SWOF／FHS 當已實作基座；不把五 Seam 當七根；不把 PH00 當第五 Edition；不把 Proposed 當正式 Baseline |
| M4／U5（外部技術 TRC 與條件試點） | 先重用已存在的 SQLite／DuckDB／pytest／Hypothesis／Python／Pydantic／JSON Schema／Git；MLflow／Qlib、QMD／Qdrant／Neo4j、Lightning／Streamlit／Plotly、OTel 等只在 Need 與 FitGap 具名後試點 | 只有當外部工具無法表達不可外包 invariant，或量測顯示 recall／latency／scale 缺口時，才增加最小 adapter 或單一試點服務 | 每項工具：pin／license／Windows／host probe／consumer／ProviderOFF／exit／rollback；無證據維持 NOT_INSTALLED／HOLD | 不為熱門度或 440／513 清單安裝；不把 Graph／vector／MLflow／Qlib 當第二 Truth；不建重型基礎設施 |
| M5／U6（真 Repo／Host／XQ／Broker Reader late binding） | 若有授權，先接真 Repo HEAD／ACL、Windows Host probe、Fabric FDA Router／Lease 與 XQ read-only；Broker 只讀 world fact | 建 TC-06 的 world fact／reconciliation boundary（若前波未建）；ADS／schema 可在外部 broker API 上薄接；仍不自建 gateway | 真 HEAD／ACL／PolicyEpoch；XQ build／SKU／lease 逐槽驗；UNKNOWN query-before-retry；無授權即 OUT_OF_SCOPE | live submit 永遠 DENY；GUI／Paper／模擬不可當 Fill；沒有 world reader 不得盲重試 |
| M6／U7（獨立 R16／R18／Release／production 另案） | 原 Independent Checker／Publisher、外部安全／法務／券商／資料權利審查與真實 rollback 全都不是本 lane 可替代 | 不自建「替代 R16／R18」；只保留 claim reducer 與 release gate 的接口 | 同 candidate／scope／host 的獨立收據、資料 rights、rollback drill、release gate 全部通過；否則保持 AUTHOR_DESIGN_ONLY／TEST_ENV_ONLY | 不以本研究、AES/CKRS local receipt、作者 PASS、CI green 或報告存在宣 production／live／Owner 核准 |

### 5.2 何時才允許把外部工具換成自建

只有同時滿足以下條件，才把一個外部元件列為「值得自建」：第一，外部工具的表達方式無法保留不可外包 invariant（例如無法把 rights、PIT、原 Owner、NEG、Oracle 帶入 typed handoff）；第二，已有可量測的 Need／成本／安全／Windows 相容性缺口，而不是主觀偏好；第三，外部方案的 license、版本、供應鏈、ProviderOFF 與退出路徑不可接受；第四，自建後仍不會形成第二 writer、第二 scheduler、第二 DB 或第二 control plane。若不滿足，正確動作是 adapter、pilot 或 reference，而不是重寫。

### 5.3 最小化不得刪除的清單

**不得以 MVP、速度、外部供應商或 UI 便利為理由刪除：** R09 Independent Risk hard veto；R00 真人交易授權；R13 Broker／World Fact 與 UNKNOWN reconcile；R16 獨立 validation；R18 Release／Publisher；R02 Rule／Data 與 Rights／PIT；FiveClocks／ClosedBar／RuleSnapshot；Human Owner 與 SoD；HITL finite token／scope／expiry／revocation；claim ceiling；OriginalID–Child–NEG–Requiredness–Oracle；ProviderOFF／rollback；三 OFF 仍可 read／draft／合法研究；所有負例與 abstention。這些不是「重量」，而是 SQS-THC 之所以是金融產品的不可壓縮部分。可刪的是重複 registry、重複 gate 名稱、重複控制面、第二套工具表、第二套 UI、第二套 scheduler／DB、第二套金融或風險 Kernel。


### 5.4 MVP 的三個可施工切片與停止條件

**切片 A（最薄可驗金融研究）：** 用一份已取得 rights 的歷史資料，經 TC-03 的 clock／calendar／rights gate，進入 TC-04 的 method context、Universe、Setup 與 Scenario，最後產生 `NO_TRADE`、`ABSTAIN` 或 research candidate；以 Markdown／JSON 報告呈現，不接任何券商、不做即時、不建 UI。此切片的價值是證明「合法資料→可解讀的金融負向決策→可重播證據」；即使完全沒有交易，NoTrade 仍是成功。若 lacks rights、clock alias 未定、RuleSnapshot 未綁或 Scenario 無 invalidation，停止在該 data slice，不修改其他已合法 slice。

**切片 B（Paper／Replay 與獨立 claim）：** 在同一 frozen dataset、同一 MethodVariant、同一 costs／capacity 假設下，加入 Paper／Replay 與 TC-05 的 TQAEP negative fixtures；所有結果標 `paper_only=true`、來源 SHA、decision_as_of、成本與 replay hash。此切片只能證明 Paper／Replay 行為與 claim ceiling，不證明 BrokerFill、Shadow 或 Live。若 replay 無法重現、成本／容量缺件、trial denominator 不完整或 maker 自簽，停止 promotion，保留為 `PAPER_ONLY`／`HOLD`。

**切片 C（工程 Native E2E，不帶金融效果）：** 在真 repo 上以 Native Codex／Git worktree 做小範圍無金融副作用變更，先 read、再 draft、再受權 patch、test、readback、回滾；它只驗證工程控制面與 TC-07 的 port／receipt，不把 dev write 當金融效果或 Production release。若沒有實際 HEAD、ACL、WriteSet、原 Owner 或世界讀回，這個切片只能停在 plan／draft；不許用模擬 repo 或作者檔案假裝 E2E。

**共同停止條件：** 任一 owned invariant 未被表達（例如 FSDT schema 缺單位、RightsEpoch 缺 expiry、R09 沒有 veto receipt、R16 沒有獨立收據、BoR 缺 world reader、OriginalID 有 orphan child、HARD Requiredness 未決）就先停該受影 slice，而不是全局癱瘓或偷降標準；合法 READ／DRAFT／歷史 Replay 仍可繼續。若外部工具或供應商使停止條件更難察覺（例如用 0 補 unknown、把失敗藏進 log），立即降回 reference 或 ProviderOFF。


### 5.5 MVP 的停止擴張規則

MVP 期間，任何外部工具或自建提議都要先通過四個否定問題：它是否改變了不可外包 invariant 的 owner？它是否新增了第二個 world effect 或第二條 broker path？它是否使 claim ceiling、rights 或 negative fixture 更難驗證？它是否帶來不可逆的 lock-in、無法 ProviderOFF 或無法在單機 Windows 上退出？四題中任一為是，就不進 MVP；只有四題皆否，才進入 Need／FitGap 與小規模 pilot。這樣可以避免「一開始只加一個小工具」，最後卻把 repository、runtime、資料庫、UI 與治理流程都綁進來的漸進膨脹。

當 MVP 遇到資料不足、rights 未清、Host 未證或 Host probe 未過時，正確的降級是縮小受影 slice 或維持 read／draft／Paper／Replay，而不是放寬 R09／R00／R16／R18、PIT、Rights 或 claim ceiling。若團隊只能靠刪掉保護條件才能 demo，則該 demo 已不屬於 SQS-THC，而只是一般策略或 UI 原型，不能拿來作為金融產品 MVP 的證據。

## 6. 衝突、反證與保留 HOLD

1. **作者側計畫 vs 實作證明：** Phase 1／2／3 與 R1–R5 都是作者端設計／研究文件；Phase 3 明言本地 receipts 全為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`，AES/CKRS 不能取代 FSDT／HGK／R16／R18〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L66,L91`；`R0_PHASE3:ckrs/research-report.md:L80-L98`〕。本 worktree 讀到的 `src/kernel/fsdt/__init__.py` 也自稱 `PRE-SEEDED skeleton`〔`REPO:src/kernel/fsdt/__init__.py:L1-L5`〕，且其 reference skeleton 以 `float` 表示 price／quantity／contract_multiplier〔`REPO:src/kernel/fsdt/__init__.py:L78-L89`〕，與原 FSDT 的「canonical price/fee 禁止未約束 float」要求有明顯 implementation gap〔`R1_SQS_THC:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L187`〕；這不是已完成的金融 runtime，只是未來必須補的 contract gap。
2. **SWOF／FHS 仍是未證基座：** R3 4stage／方案把 FHS 的 `effect_permission=NONE`、`source_state=PROPOSED_NOT_OWNER_RATIFIED` 與 `W1–W5` 未派發保留；R5 SST 自身標 `HOST_PENDING`、`REPO_UNBOUND`、`original_reader UNBOUND`。因此 M3 只能把它們降為 optional read-only／reference，並保持 `SWOF_OFF／GENIE_OFF／FHS_GENERAL_OFF` 三 OFF baseline；不得把 SWOF／FHS 當硬前置〔`R0_PHASE2:replacement/sw-of-fhs-to-aes-upgrade-matrix.md:L3-L8`；`R5_LEGACY_ARCHIVE:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L32,L68`〕。
3. **R3／R5 對 AES／CKRS／PA-ASES 的 literal 0：** Phase 3 全量統計顯示 R3 65 檔與 R5 82 檔均無 `AES/CKRS/PA-ASES` 字面〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L66`；`R0_PHASE3:ckrs/research-report.md:L455-L458`〕。因此「AES/CKRS 取代 SWOF／FHS 工程需求」是 Phase 2／3 的新研究推論，不是原來源 Owner 決定；只能作工程控制／證據平面提案，不能當金融 Writer、HGK、R16 或 R18。
4. **Requiredness HARD 不可私降：** ECP_TECH43 有 18 列 HARD；MLflow／Qlib 在 ECP TECH-14／TECH-15 被列 HARD，但 DOC17 初選為 RESEARCH_ONLY／EVAL，Phase 2／3 保留 `HARD_SOURCE_FITGAP_HOLD`，不得由作者改為 OPTIONAL 或安裝。其他 HARD（Python、Pydantic、JSON Schema、pytest、Hypothesis、Parquet 等）也必須以 Need／FitGap／Owner CR 處理，不能因「本次最小化」而消失〔`R0_PHASE2:ckrs/research-report.md:L494-L524`；`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1107`〕。
5. **ICT 34／35：** G1／7K 曾出現 35/35，但 R4 主表只有 001–034；R5 保留 34 upstream＋1 Owner pending。`RouteBackRecord` 或任何第 35 object 不得被本研究虛構或自動補齊；沒有原 Owner／Reader 裁決即 `CR_ICT_34_35` HOLD〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L58,L118`；`R0_PHASE3:ckrs/research-report.md:L434-L435`〕。
6. **80／83 B：** R5 L2 自記 24 W 表內有 83 B 種子，前文另見 80 B 字面，存在 `CR-B-80-VS-83_OPEN`；B 是可變 bounded 執行包，不能硬鎖成服務數或把批次數當成果〔`R0_PHASE3:ckrs/research-report.md:L436-L437`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L129`〕。
7. **五 Seam vs 七根：** FHS S1–S5 是 typed seam／介面流程；七根（startup／build／CI／profile／runtime／GENIE／DEV-admission）是工程依賴影響域；兩者正交，沒有同 Scope 映射。S1／S2 也與產品階段 S1–S4 撞名，不可互相證明，亦不可把五 Seam 當七根或反之〔`R0_PHASE3:ckrs/research-report.md:L440-L441`；`R0_PHASE1:ckrs/research-report.md:L667-L681`〕。
8. **FiveClocks alias 漂移：** R3 r4 使用 `event_at／observed_at／available_at／known_at／decision_as_of`〔`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5739`〕；原 FSDT DOC-06 的 canonical logical clocks 是 `event_time／observed_at／technical_ready_at／authorized_available_at／decision_time`，並明示 physical model 分離 technical_ready_at 與 consumer-specific authorized_available_at〔`R1_SQS_THC:【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L396-L436`〕。AES／adapter 不得猜欄位；必須 explicit alias／version mapping，未綁即 HOLD。
9. **R5 SST 11-21 與 r4 的世代／supersession：** R5 SST 日期較晚、目標 Hermes v0.23.2，但自身 `claim_ceiling: AUTHOR_DESIGN_ONLY`、`owner_decisions Q01–Q03 PENDING`、`blocking_hold_ids H01–H12`、`supersession ORIGINAL_CORPUS_SUPERSESSION_PENDING`、`fin_order: DENY`；r4 是 11-15 的 `AUTHOR_DESIGN_ONLY`。R5 不因檔名較新而自動取代 r4，r4 也不覆寫較晚來源；兩者並列 lineage，需原 Reader／Owner CR〔`R5_LEGACY_ARCHIVE:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L30`；`R0_PHASE3:ckrs/research-report.md:L46-L52,L431-L433`〕。
10. **角色命名空間碰撞：** 08-04 SQS DOC-08 的 R09＝Conflict Analyst、R13＝Status／Claim Reducer、R16＝SFKC／Thin-Core Architect、R18＝Canonical Object Architect；08-26 ECP DOC-00 的 R09＝Independent Risk Officer、R13＝Reconciliation Agent、R16＝Independent Checker、R18＝Release／Promotion Owner。本文的 protected core 採 Phase 3 所指的 ECP／風險鏈語義，但必須顯式標 namespace；兩套 Rxx 不可混讀，更不能把同一模型的多個角色當組織獨立〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L54`；`R0_PHASE3:ckrs/research-report.md:L459-L462`〕。
11. **R4 與 SWOF／FHS 無歷史連結：** Phase 3 記錄 R4 全文對 SWOF／FHS／SQS-THC／GENIE／OpenSpec 的命中為 0；AQT／Taleb／TW-ICT／XQ&XS 只能作為方法與專業參考，不可推論它們已與 SWOF／FHS／SQS 有歷史相容、已核准或可直通 runtime〔`R0_PHASE3:ckrs/research-report.md:L450-L451`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L90`〕。
12. **日期污染與分母不可相加：** 14 檔 R3／R5 因內文引用日被判 G0，校正後 G0 533、G1 124、G2 23；680 檔中 unique SHA 635、重複群 41。199、231、101、42、440、513、54、378、18、34、20、21、12、24 等是不同 namespace 的登錄分母，禁止相加或當服務／安裝數；54 Golden 全部 `EXPECTED_NOT_OBSERVED`〔`R0_PHASE3:ckrs/research-report.md:L20-L24,L59-L70,L450-L469`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L8-L12,L112-L132`〕。
13. **Legacy 抱負不是現行授權：** R2 舊 TISAQ 討論中，使用者曾希望初版禁止真實下單、Paper／dry-run 與真實下單可「一鍵切換」、並以日／週／月獲利為長期樣本〔`R2_DESIGN_INTENT:SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md:L9-L17`〕。後期 G0 的 `RADAR_ONLY`、broker write false、HITL mandatory、Live blocked 與此不矛盾但位階更高：抱負屬 product aspiration／migration history，不是可繞過 gate 的授權；任何 mode 切換都必須有新的權限、evidence 與 rollback，不是 UI 開關。
14. **外部清單／搜尋與安裝分離：** 440／513 是技術身份與 route 分母，不是安裝清單；Phase 3 web 只見到 OpenSpec v2.4.2、DuckDB／SQLite／pytest／Hypothesis 官方文件存在，不證明本機已安裝、license 已清或 Host 已合格。本 lane 沒有進行新的 web probe，也沒有執行任何安裝、Host probe、broker call 或 runtime test〔`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L149-L152`；`R0_PHASE3:ckrs/research-report.md:L543-L560`〕。
15. **五 Kernel／五窄腰 vs 199／440 不是服務拓撲：** R3 明定五 Kernel 與五語義窄腰是邏輯／契約責任，不是五個微服務、不是一對一 enum；199 是 7 Primary Kinds 的投影分母，不可拆成 199 microservices 或新 Product roots〔`R3_UPGRADE_PLAN:【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L436-L442`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L51-L52,L116,L128`〕。因此 §3 的 8 個 thin components 是 schema／reducer 集合，不建立 8 個新服務。


16. **AES／CKRS 的 local receipt 與 API loop audit：** Phase 1／2／3 的 AES 1.0.0 與 CKRS 0.7.0 是本輪研究／工程控制與證據工具；AES 的 packaged loop audit 曾保留 `FAIL_CLOSED`（缺 TRC probe／consumer、JIT decisions、EDL report 與 FSOC evidence），Phase 1 明言不補造、不冒充 host attestation。AES 的 Goal／Plan／LaneMatrix／Grant／Lease／EffectAttempt 可以幫助本 lane 的 boundary 落地，但不能成為 FSDT/HGK/R16/R18 或 production 的替代；CKRS 的 `report-audit` 也只是覆蓋 heuristic，不是 semantic truth〔`R0_PHASE1:ckrs/research-report.md:L652-L658`；`R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md:L66,L91`〕。
17. **外部成熟度 ≠ 可作為核心：** 即使某個函式庫、資料庫、RAG、MLflow 或雲端平台在一般軟體工程中成熟，只要它要求 SQS 把 canonical schema、權限判斷、狀態機或 release 判定交給它，就不符合 protected core；若它只接受 typed input、在自己的隔離 process 內做計算、回傳可驗 candidate，則可作為 supplier。這個判斷必須寫進每個 port 的 payload／effect class，而不是靠口頭約定。
18. **待 Owner／Reader 裁決項目：** 本 lane 不代替 Owner 決定： (a) HGK 是否正式採納 AES/CKRS 為研究／工程控制面； (b) R3 r4 與 R5 SST 11-21 的跨 corpus supersession 範圍； (c) ICT 第 35 object 與 34 upstream 的差額； (d) MLflow／Qlib 與其他 HARD／DOC17 衝突的 Requiredness； (e) FiveClocks canonical 欄位與 alias； (f) SWOF／FHS 是否正式退出 critical path，僅留 optional read-only port； (g) 任何真 Repo／Host／Broker／R16／R18 late binding。以上全部維持 `HOLD／OPEN`，不是本報告的沉默同意。

## 7. 限制、自檢與後續 handoff

### 7.1 限制

- 本 lane 直接抽讀 Phase 1／2／3 baseline、Phase 3 四份 registry／master table、Phase 3 l2-original-design lane report、R1 SQS 五冊、R2 P0-CIP／最終收斂／輕治理／TISAQ legacy／RBWI Final PACK、R3 能力鑑定／技術選型／r4／方案、R4 Taleb／AQT／TW-ICT／XQ&XS 關鍵段，並以 inventory 導航；未逐行語義審計全部 680 檔，也未在 R4 大型技術卷逐冊深讀。所有超出直接閱讀 Range 的內容，只作里程／導航而不作細節保證。
- 本 lane 沒有 Owner 互動、沒有法務／license 審查、沒有真 Windows Host probe、沒有 Hermes／Codex runtime 執行、沒有 XQ／XS build／SKU／lease 驗證、沒有 broker／BoR 連線、沒有 Paper／Shadow／NRTV 執行、沒有 production 或 live 測試。因此任何「可採用」都只是 engineering adoption boundary，不是已准入、已安裝、已驗證或已核准。
- 本 lane 的 claims.json 只做本地引文／行號／短引連續性檢查；引用基線的 claim 只表示 Phase 1／2／3 文件如此記錄，不把 Phase 3 的研究推論自動升成來源原文。對 R0 以外的研究頁，generation 標 `PHASE1_BASELINE`／`PHASE2_BASELINE`／`PHASE3_BASELINE`；對 worktree code 標 `WORKTREE_8c8c448`，並明確是 implementation gap 而非 runtime 證明。
- 外部工具版本、價格、license、CVE、Windows 相容性、維持狀態與官方 API 可能隨時間 drift；本報告不把 Phase 3 的 quick web 命中當成本輪新觀測，也不把工具名稱當成安裝證據。任何 further adoption 仍需依 Phase 2／3 的 TRC／SBB 與原 Owner／Reader 程序。

### 7.2 自檢清單

- [x] 回答「最少、最簡、最薄、最快」：以 8 個 thin components、6 logical ports、A–E 分類、MVP-first M0–M6、三 OFF baseline 給出可施工邊界。
- [x] 逐項列出 protected core：P-01..P-11 覆蓋 FSDT、R02／R09／R00／R13／R16／R18、Human Owner／SoD、FiveClocks／PIT／Rights／RuleSnapshot／ClosedBar、domain contracts／OriginalID–Child–NEG／Requiredness／Oracle、TQAEP／claim ceiling、Broker BoR／UNKNOWN、HGK 與 minimal anti-corruption ports。
- [x] 逐域裁決 D-01..D-14 與 17 技術區塊：§2.2 及 §4，含「不要自建什麼」與具名外部替代。
- [x] 保留所有必要 HOLD：SWOF／FHS 未證、R3／R5 AES literal 0、HARD 不私降、34／35、80／83、五 Seam vs 七根、FiveClocks alias、日期污染、角色 namespace、R4 無歷史連結、AES／CKRS local receipts 與 claim ceiling。
- [x] 區分 FACT／INFERENCE／GAP；claims.json 至少 30 筆，短引連續，locator 可回查。
- [x] 未修改 main、其他 worktree 或來源檔；未 push；未宣稱 Owner 核准、runtime、production 或已安裝。


### 7.3 與 Phase 3 F01–F16、39 Capability 的壓縮映射

本 lane 沒有刪掉 Phase 3 的 16 個功能，而是把它們收斂到同一組 thin surfaces。F01 安全起點與 F02 Rights／F03 FiveClocks／F04 市場規則，落在 TC-01、TC-03 與 TC-08；F05 Evidence／Universe、F06 ICT-SMC、F07 Scenario／Setup、F08 R09 NoTrade，落在 TC-04 與 TC-07／TC-05；F09 Paper／Replay、F10 可重開報告、F13 MS-CEP／情境，落在 TC-05、TC-08 與 ResearchPort；F11 真 Repo E2E、F12 Shared ABI、F14 長任務／Provider-off，落在 TC-07 與外部 Native Codex／Git，而非自建平台；F15 XQ／XS／Broker world facts、F16 SRE／Release／Exit，落在 TC-06、TC-08 與原 HGK／R16／R18／Publisher 邊界。CAPA-001～039 的責任仍存在，但不需要 39 個服務；它們是對應到同一個 authority／causal／risk／evidence／world-fact 邏輯面的不同 requiredness 與 consumer 視角〔`R0_PHASE3:deliverables/product_feature_registry_16.tsv:L2-L17`；`R0_PHASE3:deliverables/capability_registry_39.tsv:L2-L40`〕。

因此，Main 若要把本報告轉成施工工作包，應先建立「功能／CAPA → TC 元件 → port → fixture → evidence」的單一 crosswalk，再依 M0–M6 切片執行；不可把 16 或 39 直接複製成 16／39 個 repo 模組，也不可把 199／440 當成要一次完成的服務拓撲。這份 crosswalk 才是 minimal-self-build 的施工入口，而不是另一份新平台規格。

### 7.4 交給 Main 的最小施工入口

Main 若要把本 lane 變成實作 backlog，優先順序應是：**(1) 先完成 TC-01／TC-02／TC-03 的 schema、negative fixtures 與 claim ceiling，讓任何下游工具都只能送 typed candidate； (2) 以 SQLite／DuckDB／pytest／Hypothesis 等既有外部能力完成 BL-01 研究 MVP； (3) 再加入 TC-05／TC-07 的獨立 validator／port admission； (4) 最後才按 Need 試點 RAG／vector／MLflow／Qlib／重型基礎設施與任何 optional UI。** 任何反序——先選工具、先畫 UI、先建方法／研究平台、先接 broker 或先談自動化——都會把最小自建重新膨脹為第二平台，並繞過 SQS-THC 原有的金融主權、風險否決、Right／PIT 與證據上限。



### 7.5 最小自建驗收口訣

驗收任何新方案時，依序問五句話：第一，它有沒有新增第二個金融 writer 或第二個 Owner？第二，它有沒有讓一個未知、未來、未收盤、未授權或未對帳的狀態被當成成功？第三，它的每個結論能不能回到來源、OriginalID、Child、NEG、Requiredness 與 Oracle？第四，它能不能在沒有外部平台、沒有網路、沒有該工具時，仍保留合法 read／draft／replay，並安全 ProviderOFF？第五，若把它移除，是否只是少了一項 commodity capability，而不會失去金融真相或證據？若答案顯示它只是 commodity，就採用、薄接或只讀參考；只有當它同時承擔不可外包的 authority／effect／evidence，才略過「外部優先」而放入 TC-01 至 TC-08。這五問比任何工具排名、版本清單或治理表更能防止 SQS-THC 在最小化名義下再次膨脹，也防止在外部導入名義下把金融主權交出去。

## 附錄 A：八個最小驗收腳本（POS／NEG／Oracle）

1. **FSDT 語義防護：** 外部 vendor schema 想把 broker response 的 `qty`、`price` 直接寫成 canonical position／order；POS 是經 TC-02 `KernelPort` 轉成有 schema、currency、unit、clock 的 envelope；NEG 是缺 schema／currency mismatch／反向 writer／未約束 float 直接被 `REJECT` 或 `HOLD`。Oracle 是固定契約 fixtures 與 round-trip，不是 UI 顯示。
2. **因果與 rights 防護：** 供應商提供完整歷史 Parquet，但其中一列 `known_at` 晚於 `decision_as_of`、或 rights 已撤銷、或 bar 未收盤；POS 只能使用決策時已知且已收盤的資料；NEG 必須 `LOOKAHEAD_REJECT`／`RIGHTS_DENY`；Oracle 是五時鐘與 rights expiry／revocation fixtures。若 alias 未綁，不以猜欄位代替，直接 HOLD。
3. **Setup 不得偷渡為訂單：** Method output 產生一個漂亮 setup 與高分 hypothesis，但沒有 R09 RiskAuthorization、沒有 R00 HumanApproval、沒有 invalidation 或 expiry；POS 是 `NO_TRADE`／`HOLD`，NEG 是任何直接產生 `OrderIntent`、修改 risk limits 或把 approval 當 submit 的路徑被 `DENY`。Oracle 是 signal≠order、approval≠submit 的 typed fixtures。
4. **Paper／UI 不得冒充世界事實：** XQ 畫面顯示成功、Paper simulator 產生 fill、或 log 有 ACK，但 broker／BoR 沒有對應事實；POS 只承認 `PAPER_ONLY`／`SCREEN_OBSERVED`；NEG 是這些輸入被寫成 `BrokerFill` 或 `PositionDelta` 時 `REJECT`；Oracle 是 Paper／GUI／broker 三分類 fixture。
5. **UNKNOWN 不得盲重試：** SubmitAttempt 發出後 timeout／ACK lost／partial write；POS 是 `UNKNOWN → HOLD → query external world reader → APPLIED／NOT_APPLIED`；NEG 是同一 operation_id 自動重送、沒有 world reader 就猜成功或猜失敗；Oracle 是 lost ACK、duplicate、crash recovery 與 idempotency fixtures。
6. **工具准入與 ProviderOFF：** 團隊想用一個熱門 framework，但沒有 license、版本 pin、Windows／Host probe、consumer ACK、exit；POS 是 `NOT_ADMITTED` 或 `REFERENCE_ONLY`，核心仍可用其他 supplier；NEG 是「先裝再補」、以工具名替代 capability、把 HARD Requiredness 改 OPTIONAL、或讓 ProviderOFF 使 FSDT 無法讀取；Oracle 是 admission card 與 ProviderOFF smoke。
7. **知識撤回與引用：** RAG／memory／KG 回傳一段沒有 span 的摘要，或來源已撤回但索引仍命中；POS 是只有 approved prose／contract 且 anchor、rights、freshness 完整的 claim 才可保留；NEG 是 raw stuffing、broad locator、撤回後仍讀、memory 自動升格 truth → `REJECT`／`QUARANTINE`；Oracle 是 anchor、withdrawal propagation 與 replay fixtures。
8. **作者 PASS 不得升格：** 報告、manifest、hash、CI、coverage 1.0 與 LLM reviewer 都說 PASS，但沒有原 R16 checker receipt、沒有 R18 release、沒有真 Host／Broker 讀回；POS 只到 `DESIGN_ONLY`／`TEST_ENV_ONLY`／`AUTHOR_DESIGN_ONLY`；NEG 是任何標 `PRODUCTION_PASS`／`LIVE_READY`／`HOST_PASS` 的推論被 claim ceiling reducer 降級；Oracle 是 claim ladder 與缺失 receipt fixtures。

## 附錄 B：Main 可直接轉成施工包的八個最小 artifact

1. `Authority & SoD Registry`：單一產品根、OwnerMap、R00–R19 命名空間、Gate／Phase、HITL token schema 與 decision log。
2. `FSDT Minimal Contract Pack`：Instrument、FinancialContract、PriceQuantityValue、ClockVector、ErrorAlgebra、KernelPort、schema version、migration／LossReport。
3. `Causal Gate Pack`：FiveClocks alias、RightsEpoch、RuleSnapshot、CalendarSnapshot、ClosedBar、InvalidationGraph、DataUseDecision 與 fixtures。
4. `Decision Waist Pack`：Method／Setup／Scenario／RiskDecision／NoTrade／OrderIntent／EvidenceEnvelope 的 typed schema，以及 signal≠order、approval≠submit negative fixtures。
5. `TQAEP / Claim Ceiling Pack`：case、expected／observed、checker receipt、claim ladder、OriginalID trace 與 missing／tamper fixtures。
6. `World Fact / Reconciliation Pack`：ExecutionAttempt、BrokerFact、Fill、Position／Cash projection、UNKNOWN 狀態機與 lost ACK／partial write fixtures。
7. `Six-Port Admission Pack`：Kernel／Control／DataKnowledge／Research／ExecutionFact／ProviderAdmission 六個 logical ports 與 envelope、ProviderOFF、rollback、exit。
8. `Append-only Ledger Pack`：EventEnvelope、Receipt、ReplayCursor、RevocationEvent、SQLite WAL schema 與 deterministic replay／tamper fixtures。

這八個 artifact 是最小自建面的交付單位，不是八個新 repo，也不是八個服務；Main 可把它們放在既有 repo 的 contracts／kernel／tests 目錄，並以 M0–M6 逐切片驗收。任何新增檔案若不能回指到這八項或一個外部 provider binding，就不應進 critical path。
