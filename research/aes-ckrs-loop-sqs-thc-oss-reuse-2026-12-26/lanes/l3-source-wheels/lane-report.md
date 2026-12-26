# Phase 4 `l3-source-wheels`：SQS-THC 外部輪子、最小自建與來源證據地圖

> Lane：`l3-source-wheels`；worktree：`wt-p4-u3`；branch：`phase4/l3-source-wheels`；起點 HEAD `8c8c448`。  
> 研究截止：承接 2026-12-26 Phase 3 成果；本輪不再外網擴大研究。  
> 唯一可寫交付：本報告與同目錄 `claims.json`。  
> 宣稱天花板：`SOURCE_GROUNDED_DESIGN_EVIDENCE_ONLY`。本報告是對原始 corpus 與 Phase 1–3 的來源盤點，不是安裝、Runtime、Production、Owner 核准、Release 或實盤授權。

## 0. 執行摘要

1. **來源確實存在強烈的「最大化重用、反重造、反過度工程」意圖，但要分說話者。** R3 四個討論檔的 `## Prompt:` 是使用者原文，直接要求「不需要我們自己設計、製造、寫代碼、接線」、「不自己重複造外部現有可用輪子」、「避免過度工程化」、「不重覆自造輪子」。R5 設計升級原意／基座與 PLP r2 則是作者設計正文，不能冒充用戶聊天原話；它們把意圖制度化為 `EXISTING_OCCUPANT → REUSE → THIN_ADAPTER → BUY/NEED_EVAL → BUILD_LAST`、`NO_INSTALL_UNTIL_NAMED_NEED` 與「只有真 Scope／負載／可靠性反證才新增服務」。
2. **17 技術區塊是分類軸，不是 17 個服務。** R3 11-06 藍圖與 R5 17 區表都先重用原 SQS／Fabric／Hermes／SBL／HGK 及本地資料與測試輪子；外部套件多為條件式 adapter、方法來源、研究工作台或明確拒收項目。真正必須自守的是金融 Truth、Five Clocks／PIT／Rights、R00／R02／R09／R13／R16／R18、金融方法 Oracle 與原 Writer／Issuer 邊界。
3. **440 是五 namespace 的混型來源帳，不是 440 個安裝包。** 精確組成為 `ECP_TECH43=43`、`NOBJ24=24`、`DCCF62=62`、`GLOBAL_TECH257=257`、`TOOL_R2_TECH54=54`。逐列 Requiredness 共 36 類，只有 18 列 `HARD`，且全在 `ECP_TECH43`；action 總計 237 列 `NO_INSTALL_UNTIL_NAMED_NEED`、142 列 `EVAL_ONLY_PENDING_ECP_NEED`、40 列 `REUSE_EXISTING_FIRST__PROBE`、18 列 HARD 保留、3 列 `BASE_REQUIRED__PROBE`。所有列都仍是設計決策，不能寫「已安裝」。
4. **513／54／378 必須分帳。** `513=440 工具准入列 + 73 上游 Workflow 路由`；`54` 是 `TOOL_R2_TECH54`／DOC17 Golden fixture 的原工具槽；`378=54×7 PrimaryKinds` 是適用性矩陣，含 conditional、N/A、read-only 與 blocked effect，不是 378 個已執行單元；`BASE18×TOOL54=972` 也只是候選配對。
5. **來源自己保留了關鍵 HARD／EVAL 衝突。** `ECP_TECH43::TECH-14 MLflow`、`TECH-15 Qlib` 是 `HARD_SOURCE_OBLIGATION`，同檔 `TOOL54::TECH-027 MLflow`、`TECH-035 Qlib` 卻是 `EVAL_ONLY_WHEN_GAP／EVAL_ONLY_COMPARATOR` 加 `RESEARCH_ONLY`。OpenTelemetry、GitHub Actions 等也有同型張力。正確結論是 `HARD_SOURCE_FITGAP_HOLD` 交原 ECP/Requiredness Owner 裁決，不是作者擇輕，也不是先安裝。
6. **重型編排與儲存不是預設。** Temporal、Restate、LangGraph、CrewAI、AutoGen、Kafka、Redis、Kubernetes、Neo4j、PostgreSQL／TimescaleDB、Qdrant、GraphRAG 等，來源明列條件式、候選、defer 或明確反例；單機 Windows MVP 不得用「技術很熱門」反推需求。OpenTelemetry／Prometheus／Grafana 也不是 MVP 預裝，先 local file/event logs 加原 Journal。
7. **R4 是專業方法與工具限制語料，不是 SQS 的歷史基座。** 塔勒布文檔是 survival-first、切尾風險、可逆性與責任觀；AQT v3.0 是 2026-07-24 的作者研究平台／工具 disposition；TW-ICT、ICT&SMC、XQ&XS 是台股、方法、官方資料與 XQ 平台邊界。R4 全 117 檔 `SWOF`／`FHS`／`SQS-THC`／`GENIE` 字面均 0；不能捏造 lineage。R4 的 `AES` 命中是台股新聞中的公司名 `AES-KY`，與本研究的 AES 控制面無關。
8. **版本是文件觀測，不是安裝。** Hermes 文內由 `v0.22.5 → v0.23.1 → v0.23.2`；OpenSpec `v2.0.0 → v2.1.1(author candidate) → fresh web v2.4.2(public release)`；Spec Kit 到 `v1.4.3(candidate)`；Superpowers `v7.0.2`；gstack `v1.99.2.0 → v1.99.5.0 → v1.102.1.0`。全部 `NOT_INSTALLED／UNVERIFIED`，需 exact tag、binary SHA、license、Host probe、First API／Stop raw 才可談 qualification。
9. **Owner 未簽、來源未採納 AES/CKRS、無 runtime 實證。** 獨立關鍵詞盤點 R3 65 檔與 R5 82 檔，`AES`、`CKRS`、`PA-ASES` 皆為 0；Phase 1–3 的 AES-first／AES 全棧是後續研究映射。R5 PLP r2 自標 `AUTHOR_DESIGN_ONLY`、`original_reader: UNBOUND`、`hermes_target: v0.23.1 (HOST_PENDING)`、`owner_Q01_Q10: OWNER_DECISION_PENDING`、`finance_order: DENY`；R5 SST r2 亦 `AUTHOR_DESIGN_ONLY`、`SUPERSESSION_PENDING`。任何「來源已採用 AES／CKRS」、「已安裝」、「已 production」都是越界說法。
10. **對 Phase 4 的總建議。** 第一波先重用且只做薄讀口的是：原金融／時間／知識／harness kernel、資料平面 DuckDB／Parquet／Arrow（依原義務與 probe）、SQLite FTS5／WAL、pytest／unittest／Hypothesis（依 Need）、Git／GitHub Actions 與原 FDA/XQ 邊界。OpenSpec／Spec Kit 只可 optional lossless author view；MLflow／Qlib／OTel 因 HARD 衝突只能受影 FitGap／研究 adapter；重型服務與 live order 一律 EVAL／DEFER／DENY。下一節逐塊與逐 ID 交代來源。

## 1. 方法、縮寫與證據邊界

### 1.1 來源定位縮寫

為避免 17 區表過寬，以下短碼均解析為完整原始定位；`claims.json` 則保存完整 `R#_ROOT:<rel>:Lx`：

| 短碼 | 完整原始檔 | 用途 |
|---|---|---|
| `B` | `R3_ROOT:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` | 17 區、440 表、513、54／378 與 Requiredness 衝突 |
| `P` | `R5_ROOT:SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md` | 11-17 PLP r2 的 17 區、版本與保留紅線 |
| `D` | `R5_ROOT:SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md` | 設計／升級原意、local-first、partition 的 Hard/Not-Everything-Always |
| `Q` | `R5_ROOT:SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md` | 技術基座、取捨順序、版本與 18 BASE／440 數字 |
| `S` | `R5_ROOT:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 11-21 SST r2：宣稱上限、26 個 NeedSlot、工具候選、FDA 七槽、保留條件 |
| `R1-Dxx` | `R1_ROOT:【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-xx_2026-08-04_r2.md` | 早期 local-first、Knowledge SSOT、XQ 薄 adapter 與原金融邊界 |
| `R4-*` | `R4_ROOT:<子目錄>/<檔名>` | 專業文獻；只作方法／工具限制與領域邊界，非 SQS 系譜 |

### 1.2 證據判讀規則

- **`USER_PROMPT`**：只取 R3 匯出討論檔中 `## Prompt:` 至下一個 `## Response:` 之間，或 R2 對應討論檔中直接標示的用戶訊息。本文凡稱「用戶要求／用戶追問」均屬此類。
- **`AUTHOR_DESIGN_NORM`**：R1/R2 工程／收斂藍圖、R3 技術選型藍圖、R5 原意／基座／PLP r2／SST r2。它們表達來源作者對使用者意圖的規範化承接，**不是聊天原話**，更不是原金融 Owner 或 R17 採納。
- **`SOURCE_SUPPORT`**：R4 專業文獻與 AQT/Taleb/TW-ICT/XQ 的工具表、觀測日期與限制。R4 的作者日期為 2026-07-24～29，版本欄只屬當期快照；`DRIFTABLE_SUPPORT_ONLY`／`NOT_RUN` 不可被當今機狀態。
- **`PHASE3_META`**：Phase 3 的 registry 匯總、integration、lane 報告與 fresh web 觀測。Phase 3 fresh web 只支持「公開文件／release 存在」，不提供安裝、license 或 Host 證據。
- **可引用能力 vs 可運行狀態**：本文的「可採用」只指「可作為 Phase 4 的受測導入候選」；「重用」只指來源要求在符合 Need／Owner 時先查既有基座。它不表示已 `SELECTED → INSTALLED → BOUND → INVOKED → VERIFIED`，更不表示 runtime、production 或 Owner approved。

## 2. 來源直接短引：最大化重用、避免重造與反過度工程

下表前 12 條均為**使用者原始 Prompt 的連續短引**；後 8 條是 R1／R5 作者設計規範句，特意標明不是聊天原話，避免把 AI 建議冒充用戶。

| # | 類別與出處 | 直接短引（連續原文） | 解讀 |
|---:|---|---|---|
| 1 | `USER_PROMPT`；R3 `SQS_PLP_MVP_討論.md:L1880` | 「有許多功能、基礎設施、項目，並不需要我們自己「設計、製造、寫代碼、接線」，其實可以最大化的運用外界現有輪子/開源/工具/方案/平台/基座/方法論」 | 用戶把「能否不自造」提升為 MVP／完整版的策略問題，不只找參考。 |
| 2 | `USER_PROMPT`；同檔 `:L1882` | 「不過度治理、不過度工程化」 | 與單人 OWNER、非工程／非金融用戶、快速迭代同句；是目標約束。 |
| 3 | `USER_PROMPT`；同檔 `:L489` | 「不自己重複造外部現有可用輪子、整合導入近3個月討論熱度高的開源工具/方法」 | 重用與成熟度並列，但同句仍要求為 MVP／完整版合理劃分，不是盲目追新。 |
| 4 | `USER_PROMPT`；R3 `SQS_PLP_技術選型／外部輪子_討論.md:L503` | 「可大幅整合導入使用「HERMES / CODEX 、外部開源/插件/工具/套件、外部實際整合方案應用」的原生能力，避免自造輪子和重工?」 | 主動把 Hermes／Codex 及外部實際整合方案列入候選，而非純自研。 |
| 5 | `USER_PROMPT`；同檔 `:L506` | 「是否有原本要自己「設計、建立、接線、整合」的項目，已經可以直接大幅整合使用現有最新"輪子/開源/技術選型/工具/套件/插件/方法論/方案"，減少重工/重設計，可縮短整個開發實作的時間?」 | 特別要求盤點「原本準備自造」的接線工作；但仍要求版本差異核對。 |
| 6 | `USER_PROMPT`；同檔 `:L1362` | 「不過度治理、可加快迭代速度、可加快整體MVP開發效率/速度、適合 單人/單機/單OWNER/非工程/非金融用戶、適合Native E2E 自主執行閉環、 適合無人值守高自動化執行(僅分析部分)、不重覆自造輪子」 | 說明限制：無人值守僅分析部分，不能推成 Live Trading。 |
| 7 | `USER_PROMPT`；同檔 `:L1936` | 「目前用戶是使用Hermes `v0.22.`5，你必須以此版本為主」 | 用戶實況版本；後續 v0.23.1／v0.23.2 只能是作者目標候選。 |
| 8 | `USER_PROMPT`；R3 `SWOF-SQS-THC_微重構升級_討論.md:L14` | 「不適合全自動化執行、無法Native E2E 自主執行閉環、過度工程、不支援全系統為唯一單人單機OWNER / issuer」 | 使用者把過度工程與不可自主執行並列為要先修的系統病徵。 |
| 9 | `USER_PROMPT`；R3 `SWOF_SQS-THC_PLP_微重構升級_討論.md:L18` | 「也可以避免「過度治理、過度工程」化的風險」 | 具體落在 W 波次與 B 批次的彈性切分，反過度工程是操作原則。 |
| 10 | `USER_PROMPT`；R2 `SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md:L8` | 「是否有「自己造輪子，重複自造現有外部工具現成可用的"功能、架構/框架、工作流、流水線、角色、SKILLS、RUNTIME、治理....等等實作內容項目」的潛在風險?」 | 覆蓋功能、框架、流程、角色、Skill、Runtime、治理；是 risk audit 問題。 |
| 11 | `USER_PROMPT`；R2 `SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi…md:L8` | 「不自己造輪子、導入現有最新熱門方法論」 | 要求查詢外部成熟方法，但同句仍保留專業 SoD 與避免過度工程化。 |
| 12 | `USER_PROMPT`；R2 `SQS-THC Agent Engineering 三方案整合收斂鑑定.md:L10` | 「以「不自己造輪子、加速SQS-THC落地可用，整合使用外部工具現成架構&功能，提升SQS-THC的功能表現，低磨合、功能導向優先、高效輕便治理、符合SQS-THC的設計原意」為方向」 | 反覆要求「收斂」、避免治理過重或冗餘。 |
| 13 | `AUTHOR_DESIGN_NORM`；`R1-D01:L166` | 「重造資料庫、Git、CI、RAG、agent framework、paper engine 增加維護；直接綁 donor 則產生第二 truth 與 lock-in。」 | 不只反重造，也反「直接綁 donor」造成第二真相與鎖定；採用必須經 Port／Adapter／exit。 |
| 14 | `AUTHOR_DESIGN_NORM`；`R1-D01:L544` | 「CH03 必須同時阻止重造與第二真相。」 | 來源的模組化不是把所有事抽象成插件，而是分開不可轉讓 Owner Truth 與可替換能力。 |
| 15 | `AUTHOR_DESIGN_NORM`；`R1-D03:L625` | 「首發採Windows-first、single-workstation、local-first；服務化是有benchmark/restore/operational owner後的選項，不是預設成熟度。」 | 直接否證「單機 MVP 先上微服務／分散式平台」的預設。 |
| 16 | `AUTHOR_DESIGN_NORM`；`R1-D04:L78` | 「Knowledge SSOT 是 approved prose、versioned contract 與 canonical source；ChunkAnchor、FTS/vector index、graph、summary、memory、cache、checkpoint、UI、telemetry與模型輸出均為可撤回 projection。」 | RAG／記憶／索引／圖資料庫只能 projection；不能升格真相。 |
| 17 | `AUTHOR_DESIGN_NORM`；`R1-D10:L708` | 「XQ 已提供台股在地資料、圖表與 Radar，不應重造；但 closed workstation 的 module、account、field、session、rights、encoding、UI 與 runtime 都會漂移。Thin adapter 允許重用成熟 surface，同時讓 FSDT/AgentOS 保持語義與權限 authority。」 | 對 XQ／XS 的來源立場：用成熟 surface、加薄 adapter、保留權利與語義主權。 |
| 18 | `AUTHOR_DESIGN_NORM`；`D:L282` | 「首選 `Modular Monolith + typed ports + thin adapters + local SQLite/FTS5/DuckDB/Parquet`，只有真 Scope、負載/可靠性反證才考慮新增獨立服務」 | R5 的直接架構候選；列的是本地技術棧，非 17 個服務。 |
| 19 | `AUTHOR_DESIGN_NORM`；`D:L326` | 「特別注意 DOC17 若對 MLflow/Qlib/OTel 等標 HARD，**只是分期按適用 Need 裁剪安裝時間，不得擅改其原法位**；衝突由 R17/Original Owner 決定。」 | 來源自己承認 HARD 衝突並禁止作者降級或急裝。 |
| 20 | `AUTHOR_DESIGN_NORM`；`Q:L33` | 「反例：先架 Kubernetes／Kafka／Redis／Temporal／Restate／Neo4j／新 Graph AgentOS，再替它們找需求，是本專案明確拒收的反向設計。」 | 單機 MVP 的負面清單；任何重型元件需先有可觀測 Need 與 Owner 證據。 |

**對引言的結論。** 「最大化重用」在來源不是「把全部 440 安裝」，而是三層收斂：①先重用原金融／資料／方法／Host 及成熟通用能力；②能以 Port／Profile／Adapter／薄契約接的，不自建第二平台；③只有不可外包的權威、權限、HumanGate、Receipt／Reconciliation、風險否決與金融 Truth 邊界才自建。這與多數「新工具越多越好」的直覺相反。

### 2.1 意圖證據的邊界與誤讀防線

上述引言最重要的不是語氣，而是它把三個問題分開。第一，**有哪些外部能力已存在而且足夠成熟**：這涉及具體工具、SDK、宿主、平台或資料來源，只能由實際來源紀錄、版本、權限與測試支持；不能由模型記憶補齊。第二，**原本打算自建的哪些部分只是通用接線**：例如佇列、暫存、檢索索引、SDK 包裝、CI 管線、CLI 認證、UI 樣板，這些若成熟輪子已有且不侵害 Domain Truth，就應優先薄接，而不是花工夫重作。第三，**哪些自建其實是不可外包的權威**：金融 Truth、Rights/PIT、獨立風控、人工核決、Broker 事實、原 Writer 與獨立 Checker，這些不能因「避免重造輪子」而把責任外包。來源中的使用者要求與作者規範都在這三層之間拉扯；若只截取「最大化重用」六字，會錯誤導向「全部安裝」；若只截取「不可外包權威」，又會錯誤導向「全部自研」。

因此，本報告對任何工具的判斷都同時保留四個欄位：**原 Need、來源 Requiredness、目前證據層級、可否在不侵害權威下薄接**。只要少任何一欄，就不能進入 Phase 4 工程。尤其「用戶曾經問某工具」不等於「用戶選定某工具」；「文件列候選」不等於「文件要求安裝」；「作者端標成 REUSE_SELECTED」不等於「原 Owner 核准」。這些誤讀防線會在後續 registry、R4 工具與衝突章節重複出現，因為它們是整體判讀的核心，而非單一附註。

另一個容易忽略的點是：用戶在二〇二六年十一月提及的實際 Hermes 版本是 v0.22.5，但隨後作者文檔先改成 v0.23.1，再改成 v0.23.2。這些日期與版本差異不能解釋成用戶已升級，也不能解釋成已安裝哪一版；它們只反映作者文件持續修補與公開 Release 觀測。Phase 4 若需要定版，應把「當時用戶實況」、「設計目標版本」、「現機已安裝版本」分三欄，並以真 Windows binary、Profile、Gateway、First API 與 StopObserved 的讀回為準。否則會把版本字串當作能力證據，進而錯誤略過本機相容性、權限與回退測試。

## 3. 17 技術區塊 × 現成輪子／版本／Requiredness／Phase 3 類別

本節以 `B:L57–L73`（11-06 原始 17 列）、`P:L374–L390`（11-17 17 區）、`Q:L64–L80`（基座逐漸收斂）與 `S:L426–L451／L503–L520`（11-21 NeedSlot 與候选版本）交叉。下表「Requiredness」保留原表來源：`HARD` 是原 ECP 義務，不等於安裝；`SOFT/CONDITIONAL`、`EVAL_ONLY`、`REFERENCE_ONLY`、`DEFER_*` 均是作者端設計狀態。Phase 3 類別以 `X-01..X-22` 標主／副類。

| # | 技術區塊 | 來源候選、版本／pin 與 Requiredness（來源使用方式） | Phase 3 類別 | 直接導入／薄 adapter／不可做 | 主要負例 |
|---:|---|---|---|---|---|
| 01 | Native Agent Host | Hermes v0.22.5（`B:L7,L57,L74`，原始 host 指定）；R5 Q／P 改 target `v0.23.1`（`Q:L64;P:L374`）；SST 再改 target `v0.23.2`（`S:L426,L503`）。三者皆 `HOST_PENDING／NOT_INSTALLED`；原機未證 binary、Profile、gateway、First API、Stop。 | `X-01`（副 `X-20` 研究控制） | 可作 optional UX／chat host 候選，必須先真 Windows Host probe 與 ProviderOFF；不可做唯一 priority／control／scheduler。若沒證，回落 Direct／READ／DRAFT。 | 第二 AgentOS／Queue／Gateway DB；把 tag 當 installed；以 v0.23.2 宣稱 v0.23.1 已跑；忽略 R09／HGK。 |
| 02 | Coding Executor | Codex CLI／SDK（分離 runtime）＋Git worktree；`B:L58;P:L375`；版本未 pin，來源只說 `REUSE_EXISTING_FIRST`；需 HGKG WorkOrder／Grant／Repo HEAD／ACL／WriteSet。 | `X-02`（副 `X-20`） | 保留為 bounded DEV executor；用薄 adapter 接 Grant、WriteSet、diff／readback／undo。不是模型名稱可替代 Codex CLI。 | 把 Hermes 模型 provider 當 Codex executor；越 WriteSet 寫入；無 Grant 自掃 repo；未證真 Repo 即宣已編碼。 |
| 03 | Spec/PI/PD/Blueprint | 原 SBL `integrations/pipd/` Writer／Reader與 `sbl-tpm-sp` planning view（`B:L59;P:L376`）；OpenSpec v2.0.0→SST v2.1.1 author candidate→Phase 3 fresh web v2.4.2（`P:L398;S:L504`；`P3_ROOT:tools/external-tool-evidence-phase3.md:L15`）；GitHub Spec Kit v1.4.3 candidate（`S:L505`）。OpenSpec／SpecKit `EVAL_ONLY／OPTIONAL`。 | `X-03`（副 `X-21`,`X-22`） | 原 PIPD Writer 保留；OpenSpec／SpecKit 僅 lossless proposal／delta／author view 的薄 view adapter；AES Blueprint Compiler 也只可「Phase 2/3 工程控制研究映射」，不是來源既有 Writer。 | 第二 PI/PD Canonical Writer；把工具更新當覆寫 PIPD ledger；Lost NEG／OriginalID／SHA／Owner；把 OpenSpec `REUSE_SELECTED` 當官方 canonical。 |
| 04 | Test/Skills/TDD | 原 Python `unittest`（R1 工程／現行 repo）、ECP `pytest` HARD（`B:L1116`）、`Hypothesis` HARD（`B:L1117`）；Superpowers v7.0.2、GSD Core v1.22.0、mattpocock skills、gstack v1.102.1.0 皆候選／research（`Q:L175–L176;S:L436–L439,L506–L508`）。SST 先 stdlib unittest；缺 property gap 才 EVAL pytest／Hypothesis（`S:L431,L514`）。 | `X-04`（副 `X-20`） | pytest／Hypothesis 可作 contract／negative／property fixtures（先 probe、pin、license）；Superpowers 等方法只可 reviewer／TDD 方法；不可取代獨立 R16。 | Maker 自我驗收當 R16；同 Bot 換角色自簽；綠燈取代 domain Oracle；把方法 skill 當 runtime 或第二 QA 團隊。 |
| 05 | Language/Schema/Deps | Python 3.11（R1 現行 repo 與 `S:L431`）、Pydantic、JSON Schema 2020-12 為 ECP HARD（`B:L1113–L1115`）；uv／lockfile 只在 Windows ABI 與原 XQ 相容時探測；R4 AQT 也把 Pydantic／JSON Schema 作驗證 adapter（`R4_ROOT:AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md:L1120`）。 | `X-05`（副 `X-07`） | Python／Pydantic／JSON Schema 可重用於 strict contract／schema，但仍要 pin 與原 Repo probe；uv 只作 lock 候選；不可改原 XQ／Legacy ABI。 | 為新版而全域升 Python／pydantic major；默認 coerce 或未知欄位放行；假稱 schema 通過即金融語義正確。 |
| 06 | Local State | 原 SQLite／FTS5／WAL（`B:L62;Q:L69;P:L379`）；`TOOL54::TECH-020 SQLite/file-first` 為 `REUSE_NATIVE_FIRST`；Hermes Kanban SQLite 為既有 Host 狀態。R4 TW-ICT 也以 SQLite FTS5 lexical/BM25 為 baseline（`R4_ROOT:TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md:L295`）。 | `X-06`（副 `X-10`） | 可先重用現有 SQLite／FTS5／WAL；只補缺失薄讀口、backup／migration／rights revocation。沒有 FTS 時可用 stdlib file／grep fallback。 | 第二 Canonical task queue／PolicyDB；把 SQLite task `COMPLETE` 當 Domain WorldRaw；撤權後索引還可查；把 WAL 當分散式 HA。 |
| 07 | PIT Analytics/Columnar | Parquet、DuckDB 為 ECP HARD（`B:L1120–L1121`）；Arrow 為 `SOFT/CONDITIONAL`（`B:L1119`）；R4 AQT DuckDB 1.5.5 觀測、角色限 in-process 分析、不是多用戶 SoR（`R4_ROOT:…AQT_v3.0_專業技術文檔_DOC-02_2026-07-24_r1.md:L2278`）；R5 SST DuckDB 未 pin，DuckDB 2.0 只 shadow／dual-reader，不可直改 active pointer（`S:L430`；`Q:L70`）。 | `X-07`（副 `X-15`） | 可重用既有 DuckDB／Parquet／Arrow reader，但先做 Rights／FiveClocks／known_at／closed_bar／PIT parity；格式與 schema 版本須 pin；必要時 dual-reader。 | 以 current rule 或 file mtime 改 known_at；DuckDB 2.0 新格式令舊 reader 讀失敗；工具查詢結果覆蓋 PIT; 把 analytical engine 當 financial truth。 |
| 08 | Numeric/ETL | NumPy／SciPy（R1／Q:L71；R5 可重用研究數值）；pandas／Polars 條件；TA-Lib 為 `EVAL_ONLY_RESEARCH`（`B:L1557`）；Polars 在 ECP 為 `SOFT/CONDITIONAL`（`B:L1118`）且在 R4 AQT 為 `ADOPT_WITH_CONSTRAINTS`（`AQT…DOC-02:L2228`）；R4 ICT&SMC 把 Polars 1.22.0 列 first-class 但僅限定域（`R4_ROOT:…ICT&SMC_DOC-03_r2.md:L7984`）。 | `X-08`（副 `X-07`） | NumPy／SciPy 可重用；Polars／pandas／TA-Lib 只在量測到資料量／方法缺口才試；經 typed DataValidation adapter，不得自升方法 Oracle。 | TA-Lib 或測試腳本輸出＝ICT Canonical；Polars 與 pandas 雙 DataFrame SSOT；未比對 timezone／tie／null 即升版；把 R4 文獻選型當原 SQS 已採納。 |
| 09 | Quant/Experiment/Research | FAR／AMSE／TrialRegistry 為原概念（`B:L1540`）；MLflow、Qlib 在 ECP HARD（`B:L1126–L1127`），同 R3 的 TOOL54 MLflow `EVAL_ONLY_WHEN_GAP`、Qlib `EVAL_ONLY_COMPARATOR`（`B:L1541,L1549`），`doc17_initial_selection=RESEARCH_ONLY`（Phase 3 registry）；DVC `EVAL_ONLY_ALTERNATIVE`、vectorbt `EVAL_ONLY_COMPARATOR`、NautilusTrader `EVAL_ONLY_COMPARATOR`（`B:L1542,L1550,L1551`）；R4 AQT Qlib 為 RESEARCH_ONLY（`AQT…DOC-07:L593`），Taleb 對 MLflow 要隔離與權限（`R4_ROOT:…Taleb_DOC-05:L1218`）。 | `X-09`（副 `X-19`,`X-20`） | **不可直接安裝或降 Optional**；只能保留原 HARD 義務與 Owner FitGap。若原 Owner 證真研究 need，才試薄 MLflow／Qlib／DVC tracker adapter；AES/CKRS 或其他自治證據平面只是 Phase 1–3 候選，不是來源已採納。 | 第二 TrialRegistry／Promotion Owner；MLflow metric 自動升策略；Qlib 回測穿 OOS／future leak；DVC hash 當權利；把 paper 回測當實單。 |
| 10 | Knowledge/Retrieval/RAG | SWNDF／原 Knowledge Kernel（`B:L66;Q:L73`；R1 Knowledge SSOT 概念）；SQLite FTS5／BM25 為本地 baseline；向量／GraphRAG／pgvector／Neo4j 只在 gold query 證明 recall／rights 缺口才試（`R4_ROOT:TW-ICT v3.0 DOC-01:L295`；`Q:L73`；`B:L1536`）。TOOL54 TECH-022 為 EVAL_ONLY_OPTIONAL／RESEARCH_ONLY。 | `X-10`（副 `X-06`） | 先原 SWNDF／Knowledge Kernel 與 lexical FTS5／BM25；只做薄 retrieval adapter、citation、TTL／revocation cascade；向量與 graph 是 EVAL。 | 把 RAG 推論當金融 Truth；撤權後 cache／索引仍可讀；未證 recall 缺口就建 GraphDB／Neo4j；第二 Canonical KnowledgeWriter。 |
| 11 | Chart/UX/WorkSurface | Hermes Desktop／Chat／Plugin SDK 為 Host 候選（`B:L67;Q:L74`）；原 SQS 12 WorkSurfaces；必要時 Lightweight Charts／Streamlit（`B:L67`，皆非已安裝）；XQ 只讀 Observation／Chart；R5 S 12 Surface 與 Plugin 需真 Host。 | `X-11`（副 `X-14`,`X-19`） | 只先在原 Hermes 或薄唯讀 adapter 呈現 4 個切片；完整 12 Surface 按缺口；不得重造 Trading Terminal；UI 只 read／draft／report。 | 第二套 Trading Terminal／dashboard 當 live fact；Plugin 已載入＝已核定 UX；UI ACK＝Broker Fill；為了示範重建 XQ 引擎。 |
| 12 | Repo/CI | GitHub 原 Repo、GitHub Actions、Actions Lockfiles；ECP TECH-24 Actions HARD、TECH-25 CODEOWNERS HARD、TECH-26–30 SBOM／Attestation／SLSA／Sigstore／OpenSSF HARD（`B:L1136–L1142`）；只用 full SHA pin／least privilege，CI green 非 R16／R18（`B:L68;Q:L75;S:L513`）。 | `X-12`（副 `X-17`） | 有原 repo CI 才沿用，薄 adapter 只把 raw test／log／artifact 回讀給原 Checker；不是第二測試或 release authority。 | 浮動 tag／未 pin；CI green 當獨立 Checker；Actions 自己取得 Release／Publish 權；無 env／rights 證據的 cache 重用。 |
| 13 | Agentic CI | GitHub `gh-aw` 只讀 issue／PR triage、diff 摘要為 optional 候選（`B:L69;Q:L76;P:L386`）；`S`/Phase 3 列 optional／EVAL；不能 merge／release／擴權。 | `X-13`（副 `X-12`） | 先不做 S1 硬依賴；若有具體 CI 理解 need，只做可逆、read-only、最小權限 pilot，保留 raw 與 exit。 | Agentic Workflow 自動 merge／發版／issue Grant；把 PR 摘要當 Human review 或 R16；未驗 prompt injection／token handling。 |
| 14 | XQ/XS Desktop/FDA | 原 Fabric FDA Router／Lease／Capability Matrix＋XQ／XScript／XS；ECP TECH-42 XQ／XS HARD（`B:L1154`）；七效果槽：`watch_ui`、`radar_signal`、`xs_compile`、`xs_backtest`、`at_simulated_order`、`broker_external_event_read`、`broker_live_submit`（`S:L576–L588`）；前六槽有各自 Readback／Build／SKU／Lease／Raw；`pywinauto／UIA` 只 backend 候選（`Q:L77`）。 | `X-14`（副 `X-18`,`X-19`） | 只能先重用原 FDA/XQ Reader，逐槽 thin adapter；必須 exact Build/SKU/OS/Session/WindowLease/OriginalRaw；無 host probe 保持 `XQ_SLOT_HOLD／FDA_WINDOW_HOLD`。 | 第二桌面控制器；CUA／截圖／GUI ACK 冒 BrokerFill；old build／foreign window；`broker_live_submit` 任何 Token／Connector；忽略「零允許正例」。 |
| 15 | Risk/Finance/Market Truth | 原 `src/kernel/fsdt`、`src/kernel/temporal`、R00／R02／R09／R13／R16／R18，TWSE／TPEx 官方 RuleSnapshot（`Q:L78;S:L427–L428`；R4 TW-ICT TWSE/TPEx 為官方資料但只讀且來源版本未指定，`m...DOC-05:L6129–L6141`）。 | `X-15`（副 `X-18)` | **MUST_SELF_KEEP**；外部金融工具、AQT、Taleb、ICT/SMC、XQ 只 donor／觀察／研究 adapter；原 Owner、券商 Reader、NoTrade 不可由 ETF/LLM 取代。 | LLM／Swarm 表決過 R09；無 R09/R00 升權；Paper／GUI／Backtest 當 BrokerFact；無人值守被擴大至實單；為省工程量刪 PIT／Rights。 |
| 16 | Observability/SRE | 原 Journal／trace／Incident／LastGood；OpenTelemetry ECP TECH-19 HARD（`B:L1131`），但同表 TOOL54 TECH-045 為 `EVAL_ONLY_ADAPTER`（`B:L1559`）；SST 先 local file/event logs + Hermes checkpoint，OTel／Prometheus／Grafana 有跨 consumer 需求才 `OPTIONAL_EVAL`（`S:L447–L448`；`Q:L79`）。 | `X-16`（副 `X-01`,`X-20`） | 先重用原 Journal 與本地 logs／receipt；若真受影響可觀測才薄 OTel／Metrics adapter；不建立第二 Ops SSOT。 | 為 MVP 裝整座 Prometheus／Grafana；monitoring down 令金融 core 不能動；盲 retry；git revert 當 OPS 世界回復；span success 當成交。 |
| 17 | Supply/Scale/Infra | 原 GitHub／OS lock，SBOM／Attestation／SLSA／Sigstore／OpenSSF 為 ECP HARD（`B:L1138–L1142`）；Syft／SPDX／CycloneDX 等只 `EVAL_ONLY`；Docker／OCI `DEFER_UNTIL_REPO`、Kubernetes `DEFER_BY_DEFAULT`（`B:L1567–L1568`）；Temporal／Restate／Kafka／Redis／Neo4j／K8s 非單機預設（`D:L326;Q:L33`）。 | `X-17`（副 `X-12`） | 單機 MVP 保持 Modular Monolith；Release 適用時才加 SBOM／provenance／license review；重型服務只有 named Need、量測瓶頸、成本／風險／Owner 證據才試點。 | 先架 K8s／Kafka／Redis／Temporal／Restate／Neo4j；以 star 數當資安或節省證據；SBOM 當 R18 Publisher；容器／簽章當商業正確。 |

### 3.1 17 區的統一判讀

**（一）直接可重用的「原輪子」是責任與資料邊界，不是自動取得安裝狀態。** R1／R5 都說先重用原 SQS Kernel、原資料 plane、SQLite／FTS5、DuckDB／Parquet、Git、Python／unittest 與既有 FDA/XQ surface；但同一批文件也說需 fresh Repo HEAD、ACL、Windows build、License、SourceSHA 與 OriginalReader。故 Phase 4 只能寫「重用候選，待環境 probe」，不能寫「已導入」。

**（二）需要薄 adapter／view 的，是會碰第二真相或平台漂移的接面。** Codex 與 Git／WorkSet（X-02）、OpenSpec／SpecKit author view（X-03）、pytest／Hypothesis contract tests（X-04）、RAG／索引 projection（X-10）、XQ/XS／FDA 讀取器（X-14）、OTel carrier（X-16）與 CI/Trace raw 回讀（X-12）皆屬此類。薄 adapter 必須有 typed input/output、exact version／build、source rights、ProviderOFF、失敗與 rollback。

**（三）只能 EVAL／DEFER／DENY 的，不是「不好用」，而是來源未支持成為 MVP 或金融核心前置。** Temporal／Restate／LangGraph／Kafka／Redis／Kubernetes／Neo4j／PostgreSQL/TimescaleDB／向量 DB／第二 AgentOS、MLflow／Qlib（HARD 衝突未解）、GraphRAG、Agentic CI 高權限動作、任何 `broker_live_submit` 均屬此。這些需 named Need、Owner／原 Reader 裁決、量測瓶頸與可逆試點，不能只因版本存在或 GitHub 熱門。

**（四）金融與風險不可外包。** `X-15` 不是「也可替換的外部技術」。R4 的 Taleb、AQT、TW-ICT、XQ 即使概念相近，也不能取得 SQS 的 Financial Truth、RiskAuthorization、BrokerFact 或 Release Authority。R5 設計原意與 SST r2 都把 R09、R00、R13、R16、R18 列為原 Owner 邊界；本研究的任何建議僅在工程／研究控制層。

### 3.2 17 區的意圖、重造風險與 Phase 4 裁決細節

**第一組是宿主、編碼與規格邊界（第 01～03 區）。** 這三區的共同模式是「成熟通用介面優先、但所有權不交出去」。Hermes 的 Chat、Profiles、Kanban、Delegation、Cron 與 Plugin SDK 可以減少自造 UI 與調度；Codex CLI／SDK 與 Git worktree 可以減少自造編碼代理與差異讀回；OpenSpec／SpecKit 可以減少自造草稿檢視與 Delta 呈現。但這三者恰好是最容易越權的地方：Hermes 若被當唯一控制真相，便會與 HGK 及原金融 Owner 衝突；Codex 若沒有 Grant／WriteSet 邊界，可以把模型猜測寫進真 Repo；OpenSpec 若被當第二 Canonical Writer，會把原 PIPD 的 RequirementAtom、Negative、Owner 與 SHA 壓平。因此這三區不是「直接用套件」或「完全自建」的二選一，而是 **現成宿主能力＋極薄授權與轉譯介面**。Phase 4 若找不到真實 Host binary 或真實原 PIPD Reader，就只能保留設計介面，不能宣稱接線成功。

**第二組是 schema、測試、狀態與分析（第 04～10 區）。** 這組多數已有原 SQS 基礎或本機常見元件：Python、JSON Schema、Pydantic、SQLite、FTS5、DuckDB、Parquet、NumPy、SciPy、pytest 與 unittest。來源支持的不是全部換新，而是先確認原資料版本、PIT 時鐘、欄位語義、RightsEpoch 與回退後，才把外部套件放入 adapter。尤其 DuckDB 與 Parquet 是 ECP HARD，但仍是「資料引擎／格式」層面的義務，不會因此取代 Five Clocks、known_at、closed bar 或金融資料權利；SQLite 可以是 metadata/receipt/catalog 的 reusable store，但不會是金融 Truth；FTS5 可以是 lexical baseline，但不會是 RAG Truth。MLflow／Qlib 與 GraphRAG 則是這組的三個「懸崖」：MLflow／Qlib 有 HARD 與 EVAL 的直接衝突，DVC／vectorbt／NautilusTrader 多是 comparator，GraphRAG 要有 recall/rights 缺口證明，三者都不能因為看起來先進就進了 MVP 核心。

**第三組是呈現、桌面與外部效果（第 11～14 區）。** 來源反覆強調 UI 可以重用、桌面效果不能重造控制器。Hermes 的既有 Chat／Desktop／Plugin SDK 與十二個 WorkSurfaces 是呈現候選；Fabric FDA 的 Router、Lease、Capability Matrix 才是受控桌面效果唯一接線；XQ／XScript 是外部工作站能力，不是 SQS 自建語言，也不是可任意驅動的後端。XQ／XS 的七個效果槽裡，前六個各自被 Build、SKU、Session、WindowLease、OriginalRaw 與 Rights 邊界限制，最後一個 `broker_live_submit` 更是零允許正例。這表示 Phase 4 即使要做「像交易終端」的 UX，也不能偷用瀏覽器自動化、截圖辨識、鍵盤滑鼠模擬或模型視覺去取代原 FDA 與券商 Reader；否則就把觀察當成了成交，違反來源最基本的金融分型。

**第四組是 CI、Agentic CI、SRE 與供應鏈（第 12、13、16、17 區）。** 這組的正確方向是「重用既有 CI 與原 Journal，按 Release 適用範圍加證據」，而不是另建一個工程治理平台。GitHub Actions、Lockfiles、CODEOWNERS、SBOM、Attestation、SLSA、Sigstore 與 OpenSSF 被列為 ECP HARD；但文件同時明說 CI green 不等於獨立 Checker、SBOM 不等於 Publisher、OpenTelemetry span 不等於成交、Agentic Workflow 不能自行 merge 或發版。這些限制不是對工具的貶低，而是所有權邊界：外部工具可以產生 raw、hash、log、trace、meter、manifest 與 unsigned 或 signed 證據，但不能取得原 HGK／R16／R18 的簽核身分。Phase 4 因此可先用現成 GitHub／local logs，再依真實 Release 範圍補供應鏈證據；不應先用 Prometheus、Grafana、整套 SRE 平台或 Kubernetes 為未來規模鋪路。

**第五組是金融、風控與不確定性（第 15 區與 R4 方法）。** 這是唯一不能以「外部已有成熟輪子」為主詞的區域。原 `fsdt`、`temporal`、Five Clocks、R02、R09、R00、R13、R16、R18、券商 BoR 與 NoTrade 是產品核心；AQT、Taleb、ICT/SMC、TW-ICT／當沖、XQ 與各種量化函式庫只能提供方法、比較、研究證據、觀察與 adapter。來源支持「把 Forex／美股／加密貨的規則直接套台股」是 ADAPTER_INCOMPATIBLE，也支持「回測成功不是 queue/fill/impact 驗證」、「風險與授權不能由 LLM 或研究工具取代」。因此 Phase 4 的最大節省不是把金融核心外包，而是把周邊的 UI、測試、索引、格式、排程、資料處理與證據讀回外包，讓團隊把稀缺工程量集中在不可外包的風險與真相邊界。

## 4. 440 registry、513／54／378 的來源意義與 Phase 3 核對

### 4.1 namespace 計數與 Requiredness／action

Phase 3 `external_technology_registry_440.tsv` 共 441 行（1 header + 440 data），逐欄解析的 namespace 如下，與 summary JSON 完全一致：

| Namespace | 列數 | 主要 Requiredness（列數） | 主要 action（列數） | doc17_initial_selection（列數） |
|---|---:|---|---|---|
| `ECP_TECH43` | 43 | `SOFT/CONDITIONAL` 25；`HARD` 18 | `NO_INSTALL_UNTIL_NAMED_NEED` 21；`HARD_SOURCE_OBLIGATION__FITGAP_OR_OWNER_CR` 18；`REUSE_EXISTING_FIRST__PROBE` 4 | `REUSE_SELECTED` 20；`DEFER_WITH_TRIGGER` 11；`RESEARCH_ONLY` 7；`ADAPT_WHEEL` 5 |
| `NOBJ24` | 24 | `SOFT` 16；`CONDITIONAL` 8 | `EVAL_ONLY_PENDING_ECP_NEED` 12；`NO_INSTALL_UNTIL_NAMED_NEED` 12 | `REUSE_SELECTED` 19；`DEFER_WITH_TRIGGER` 4；`ADAPT_WHEEL` 1 |
| `DCCF62` | 62 | `CONDITIONAL` 37；`OPTIONAL` 16；`N_A` 9 | `EVAL_ONLY_PENDING_ECP_NEED` 46；`NO_INSTALL_UNTIL_NAMED_NEED` 16 | `DEFER_WITH_TRIGGER` 24；`REUSE_SELECTED` 19；`RESEARCH_ONLY` 15；`ADAPT_WHEEL` 4 |
| `GLOBAL_TECH257` | 257 | `OPTIONAL` 193；`CONDITIONAL` 64 | `NO_INSTALL_UNTIL_NAMED_NEED` 182；`EVAL_ONLY_PENDING_ECP_NEED` 52；`REUSE_EXISTING_FIRST__PROBE` 23 | `REUSE_SELECTED` 129；`DEFER_WITH_TRIGGER` 82；`ADAPT_WHEEL` 27；`RESEARCH_ONLY` 19 |
| `TOOL_R2_TECH54` | 54 | `EVAL_ONLY` 17；`REFERENCE/EVAL_ONLY` 3；`EVAL_ONLY_COMPARATOR` 3；其餘分散於 33 個單值／小類 | `EVAL_ONLY_PENDING_ECP_NEED` 32；`REUSE_EXISTING_FIRST__PROBE` 13；`NO_INSTALL_UNTIL_NAMED_NEED` 6；`BASE_REQUIRED__PROBE` 3 | `REUSE_SELECTED` 22；`RESEARCH_ONLY` 21；`ADAPT_WHEEL` 6；`DEFER_WITH_TRIGGER` 5 |
| **合計** | **440** | 全表 36 類；前 6 為 `OPTIONAL` 209、`CONDITIONAL` 109、`SOFT/CONDITIONAL` 25、`HARD` 18、`EVAL_ONLY` 17、`SOFT` 16；另有 30 個尾部小類合計 | 5 類：`NO_INSTALL_UNTIL_NAMED_NEED` 237、`EVAL_ONLY_PENDING_ECP_NEED` 142、`REUSE_EXISTING_FIRST__PROBE` 40、`HARD_SOURCE_OBLIGATION__FITGAP_OR_OWNER_CR` 18、`BASE_REQUIRED__PROBE` 3 | 4 類：`REUSE_SELECTED` 209、`DEFER_WITH_TRIGGER` 126、`RESEARCH_ONLY` 62、`ADAPT_WHEEL` 43 |

**Phase 3 summary 與原表排查。** `external_technology_registry_summary.json` 的 namespace counts 與 `total_rows=440` 與原表一致；`action_top` 5 類加總 440，亦一致。`requiredness_top` 只列出 15 個類別、合計 419 列，**省略了 21 個各 1 列的尾部 Requiredness 類型**（共 440）；這不是數值錯誤，但若讀者把 `requiredness_top` 當完整分佈，會漏掉 21 列的異質狀態。summary 的 `warnings=[]` 不會提醒這個截斷；本報告已於表中補足「全表 36 類、前 6 與 30 個尾部小類」。另 `source` 僅指向 R3 技術選型藍圖，所有 source_locator 亦落於該檔的不同行；這證明 Phase 3 是對 R3 設計表的重投影，不是獨立實測 registry。

**r2_decision 欄的實際狀態。** 最常見為 `DESIGN_DECISION_NOT_INSTALLED; NEED_UNBOUND` 131、`REUSE_DESIGN_NOT_INSTALLED` 111、`DESIGN_DECISION_NOT_INSTALLED` 93、`REUSE_DESIGN_NOT_INSTALLED; NEED_UNBOUND` 87；另有 `HARD_PRESERVED` 等 17 列。**440 列沒有任何一列可讀成已安裝、已 Qualified、已 Bound 或已 Runtime。** `REUSE_SELECTED` 也只能還原來源初選，不能還原成「現在裝」。

### 4.2 18 個 HARD 名單（僅列來源義務，不是安裝清單）

`ECP_TECH43` 18 列，依原行序：

1. `TECH-01 Python`；2. `TECH-02 Pydantic`；3. `TECH-03 JSON Schema 2020-12`；4. `TECH-04 pytest`；5. `TECH-05 Hypothesis`；6. `TECH-08 Parquet`；7. `TECH-09 DuckDB`；8. `TECH-14 MLflow`；9. `TECH-15 Qlib`；10. `TECH-19 OpenTelemetry`；11. `TECH-24 GitHub Actions`；12. `TECH-25 CODEOWNERS`；13. `TECH-26 SBOM`；14. `TECH-27 Artifact Attestations`；15. `TECH-28 SLSA`；16. `TECH-29 Sigstore`；17. `TECH-30 OpenSSF`；18. `TECH-42 XQ/XS`。

**來源意義。** 這 18 個的 Requiredness 是 `HARD_SOURCE_OBLIGATION__FITGAP_OR_OWNER_CR`，意即原 ECP 表示必要；但 action 同時要求 FitGap 或 Owner CR，不是自動 Provision。尤其：

- MLflow、Qlib、OpenTelemetry、GitHub Actions、XQ/XS 在後續 SST/R3 另一表又以 `EVAL_ONLY`、`OPTIONAL_EVAL`、`CONDITIONAL` 或 `NOT_INSTALLED` 呈現；屬 **HARD vs conditional 的原位衝突**，只能保留 obligation 並請原 Owner／Reader 判 Scope／Need。
- Python、Pydantic、JSON Schema、pytest、Hypothesis、Parquet、DuckDB 可視為最接近「本地既有或可先重用」，但仍須 exact interpreter／version／Repo／Host probe；`HARD` 沒有告訴我們目前 Windows 上已安裝哪一版。
- CODEOWNERS、SBOM、Attestation、SLSA、Sigstore、OpenSSF 應於 Release 適用 Scope 逐版本檢視；不能因 MVP 尚未 Release 就假裝沒有義務，也不能反過來在 MVP 全上企業供應鏈平台。

### 4.3 54 TOOL 代表與分群

`TOOL_R2_TECH54` 是 54 個原工具槽，不是 54 個服務或 54 個已核准工具。以下以原簡稱保留全部 54 個 ID 的可見度，括號為 Requiredness；閱讀時仍須回 Phase 3 registry／原 `B:L1515–L1568`：

- **Spec／Skill（001–008）**：001 OpenSpec（EVAL_ONLY）、002 GitHub Spec Kit（EVAL_ONLY）、003 Superpowers（EVAL_ONLY）、004 gstack（REFERENCE/EVAL_ONLY）、005 mattpocock-skills（REFERENCE_ONLY）、006 AGENTS.md（BASE_REQUIRED_AS_ADAPTER）、007 SKILL.md/RoleCapsule（BASE_REQUIRED_AS_ADAPTER）、008 Spartoi/MARCA/WorkOrder（REUSE_INTERNAL_FIRST）。這組是方法／view／skills adapter，不取得第二 Writer。
- **Orchestration／Interop（009–014）**：009 LangGraph（EVAL_ONLY）、010 Temporal（EVAL_ONLY）、011 OpenAI Agents SDK（EVAL_ONLY）、012 LiteLLM（EVAL_ONLY）、013 MCP official SDK（EVAL_ONLY_FOR_PROVIDER）、014 A2A（REFERENCE/EVAL_ONLY）。來源不把它們列作單機預設 scheduler；MCP 只在有真 consumer Need 時薄 adapt，A2A 只研究。
- **Data／State／Knowledge（015–023）**：015 SWNDF/FiveClocks（BASE_REQUIRED）、016 Arrow/Parquet（EVAL_ONLY_AS_FORMAT）、017 DuckDB（EVAL_ONLY）、018 Polars（EVAL_ONLY）、019 PostgreSQL（EVAL_ONLY_WHEN_NEED）、020 SQLite/file-first（REUSE_NATIVE_FIRST）、021 Redis/cache（DEFER_UNTIL_GAP）、022 BM25/embeddings/GraphRAG（EVAL_ONLY_OPTIONAL）、023 CodeGraph AST/indexer（BLOCKED_REPO）。源已明示 SQLite/file-first 為原生重用候選；其他多屬研究、條件或 defer。
- **Experiment／Research（024–037）**：024 DCCF 8 slots／62 ledger（BASE_REQUIRED_LOGICAL）、025 SWN/MS-CEP（BASE_REQUIRED_AS_STUDY_SURFACE）、026 FAR/AMSE/TrialRegistry（REUSE_INTERNAL_FIRST）、027 MLflow（EVAL_ONLY_WHEN_GAP）、028 DVC（EVAL_ONLY_ALTERNATIVE）、029 NumPy/SciPy（REUSE_NATIVE_FIRST）、030 scikit-learn（EVAL_ONLY_AFTER_BASELINE）、031 skfolio、032 MAPIE、033 PyOD、034 pyextremes（皆 EVAL_ONLY）、035 Qlib（EVAL_ONLY_COMPARATOR）、036 vectorbt（EVAL_ONLY_COMPARATOR）、037 NautilusTrader（EVAL_ONLY_COMPARATOR）。實驗平台是研究 comparator，不是 Risk/Promotion Authority。
- **Market／Platform（038–044）**：038 TWSE/TPEx official（BASE_REQUIRED_AUTHORITY）、039 FinMind（REFERENCE/EVAL_ONLY）、040 XQ/XS＋FDA（REUSE_EXISTING_PROVIDER_FIRST / FDA_FOR_PAPER_ONLY）、041 Shioaji（EVAL_ONLY_CONDITIONAL）、042 smartmoneyconcepts（EVAL_ONLY_RESEARCH）、043 TA-Lib（EVAL_ONLY_RESEARCH）、044 Fabric FDA（REUSE_INTERNAL_FIRST / GOVERNED_PAPER_SHADOW_ONLY，文中強調現時 repo/session 綁定未驗）。官方規則與 broker/平台資料權利分開，工具不等於下單權。
- **Telemetry／CI／Release（045–054）**：045 OpenTelemetry（EVAL_ONLY_ADAPTER）、046 Prometheus/Grafana（EVAL_ONLY）、047 GitHub Actions（EVAL_ONLY_UNTIL_REPO）、048 Dependabot（EVAL_ONLY）、049 SLSA/OpenSSF OSPS（REFERENCE_STANDARD）、050 Syft/SPDX/CycloneDX（EVAL_ONLY）、051 Sigstore/Cosign（EVAL_ONLY）、052 pytest/property fixtures（REUSE_STD_TEST_FIRST）、053 Docker/OCI（DEFER_UNTIL_REPO）、054 Kubernetes（DEFER_BY_DEFAULT）。這組支持 Release 適用時供應鏈證據與既有 CI，不是 MVP 強制平台。

**哪些是來源明確重用／既有、哪些 EVAL／RESEARCH／REFERENCE、哪些不可預設安裝：**

1. **原基座／既有能力優先**：SWNDF／FiveClocks 概念、SQLite/file-first、NumPy/SciPy、FAR/AMSE/TrialRegistry 原概念、TWSE/TPEx 官方規則、XQ/XS＋Fabric FDA 原 Reader、AGENTS.md／AGENTS 介面、原 CI（GitHub Actions 若存在）與 pytest stdlib 路徑。它們的狀態仍是「先查真 Repo／Host」，不是已就緒。
2. **EVAL／RESEARCH／REFERENCE**：OpenSpec、SpecKit、Superpowers、gstack、mattpocock、LangGraph、Temporal、OpenAI Agents SDK、LiteLLM、MCP、A2A、PostgreSQL、Redis、GraphRAG、CodeGraph、MLflow、DVC、scikit-learn、skfolio、MAPIE、PyOD、pyextremes、Qlib、vectorbt、NautilusTrader、FinMind、Shioaji、smartmoneyconcepts、TA-Lib、OpenTelemetry、Prometheus/Grafana、Dependabot、SLSA/OpenSSF、Syft/SPDX/CycloneDX、Sigstore/Cosign 等。此處「EVAL」不是可以使用，是「待 named Need、license、版本、Host、正負測、退出」；許多更是 `RESEARCH_ONLY`。
3. **不可預設安裝／只能條件試點**：Kubernetes、Docker/OCI（DEFER）、Redis/cache（DEFER）、Temporal/Restate/Kafka/LangGraph/CrewAI/AutoGen 作為全域 orchestration、Neo4j/GraphRAG 作為預設索引、第二 AgentOS/Queue/PolicyDB、任何 `broker_live_submit`。MLflow/Qlib 雖列 HARD，因 Requiredness 衝突只能 `HOLD`，也不能偷渡成直接安裝。

### 4.4 513／54 Golden／378／972

- `513`：`440`（ECP43／NOBJ24／DCCF62／GLOBAL257／TOOL54）加 `73` 個 `SWOF_WORKFLOW73_ROUTES`。73 是上游 Workflow 路由（`ROUTE_ONLY／WF293_CHILD_ID_UNBOUND／NO_FIN_EFFECT`），不是 73 個安裝包或金融效果。`B:L1570–L1572`、`L1975–L2050`。
- `54 Golden`：每個 TOOL54 工具各有一列 POS/NEG/EDGE/SEC 預期測試向量，`DESIGN_ONLY / NOT_QUALIFIED; EXPECTED_NOT_OBSERVED`（`B:L2110–L2116`）；不是已跑過的 54 個合格工具。
- `378 Tool×Kind`：`54×7 PrimaryKinds`（PRODUCT、CAPABILITY、ARTIFACT、COMPOSITION、LIFECYCLE、PLATFORM、RUNTIME_UNIT）；Phase 3 原表含 `DESIGN_APPLICABLE=181`、`CONDITIONAL=94`、`NOT_APPLICABLE_UNTIL_PD=50`、`INDIRECT_ONLY=35` 等，不是 378 個 Runtime Unit（`B:L2167–L2170,L2544–L2547`；Phase 3 l2）。
- `BASE18×TOOL54=972`：只有候選配對；18 個基座也不是 18 個外部 vendor，且其 repo/blob 多為 `UNVERIFIED`。不得建 972 個檔或 972 個服務（`B:L2548–L2550`；`Q:L86`）。

### 4.5 Registry 的解讀規則：三種重用、三種禁止與兩層待決

對 Phase 4 最有用的是把 440 列分成「來源已有明確重用語氣」、「來源允許研究或條件比較」、「來源禁止或預設不應安裝」三類，並在每類前面加回原 Requiredness 約束。第一類可先查的不是新套件，而是原 SQS/Fabric/HGK/SBL/Hermes/BDL 相關基座與已存在本地庫；原表把 SQLite/file-first、NumPy/SciPy、SWNDF 概念、TWSE/TPEx、XQ/XS/FDA、AGENTS/Skill 等列在優先重用、內用優先或 provider 優先的位置。這些列的共同特徵不是「列在 registry」而是「原有責任邊界優先」，因此 Phase 4 要先盤點 repo 是否真的已有，不可因表上有名就當已安裝。第二類是 EVAL／RESEARCH／REFERENCE：LangGraph、Temporal、OpenAI Agents SDK、LiteLLM、MCP、A2A、PostgreSQL、Redis、GraphRAG、CodeGraph、MLflow、DVC、scikit-learn、skfolio、MAPIE、PyOD、pyextremes、Qlib、vectorbt、NautilusTrader、FinMind、Shioaji、smartmoneyconcepts、TA-Lib、OTel、Prometheus/Grafana、Dependabot、SLSA／Syft／Sigstore 等。這些可能對某個精確 Need 有價值，但沒有安裝前必須完成 Need、Owner、License、SourceSHA、Host、POS/NEG、ProviderOFF、Exit；它們既不是垃圾，也不是 MVP 預設。第三類不可預設安裝的是重型 orchestration／storage、第二 AgentOS／Queue／State DB、預設外部控制面與任何 live submit；此類即使列在表上，也必須被理解為「只有在本地路線被證明 NoFit 後才考慮的隔離試點」。

另外要區分「Requiredness 欄」與「r2 action 欄」：原表有些列 Requiredness 是 `OPTIONAL` 或 `CONDITIONAL`，但 doc17_initial_selection 是 `REUSE_SELECTED`；這只表示原 DOC17 初選在該來源欄位中重用，不表示已 Qualified。相反，有些列在 doc17_initial_selection 是 `RESEARCH_ONLY`，但 Requiredness 是 `BASE_REQUIRED` 或 `HARD`；這不是「降級」，而是原表與作者端不同責任欄位並列，需由原 Owner 做 FitGap 裁決。例如 ECP_TECH43 與 TOOL54 對 MLflow／Qlib 的差異已在同一藍圖中並存；若 Phase 4 只讀 summary JSON 的 `requiredness_top`，會漏掉這個衝突。正確的 registry 使用方式是：看到 HARD 先保留義務，看到 EVAL／RESEARCH 先保留研究，看到 `NO_INSTALL_UNTIL_NAMED_NEED` 先問 Need，而不是先下載；看到 `NEED_UNBOUND` 則回原 Need／Owner 釐清，不自行填需求。

## 5. R4 專業文獻：工具、平台、資料財與真正限制

### 5.1 Taleb（生存、不確定性、尾部與責任）

R4 塔勒布文件確有工具選型章節，但定位是**方法與風險世界觀**，不是 SQS 的產品文獻：

- 核心不是「預測更準」而是「先不被毀滅」：DOC-00:L53 的「生存優先的非對稱暴露工程」；並以 exposure、有限 downside、bounded trial、可逆性、責任對齊與時間篩選審查。
- 具名工具：JSON Schema、Pydantic、Zotero、OpenRefine、Git、Mermaid、PlantUML、NetworkX（DOC-00:L976–L985）；DVC、MLflow、Jupyter、Pydantic、Zotero、OpenRefine、Mermaid（DOC-05:L1216–L1224）；JupyterLab 4.6.2、pandas 3.0.5、Polars 1.43.0、NumPy 2.5.1（DOC-01:L1868–L1935 附近）；QuantLib／OpenGamma Strata、Riskfolio-Lib、vectorbt 1.1.0、pandas profile、DVC、MLflow（DOC-08:L1168–L1186,L1611–L1620）。
- 限制：所有這些多在 `CONDITIONAL_OSS`、`ADOPT_CONSTRAINTS` 或 `DRIFTABLE_SUPPORT_ONLY`；MLflow 不可單一 metric 自動 scale 或未核權限共享，DVC 不可外送未知 remote 或以 hash 證明語義，vectorbt 授權含 Commons Clause／fair-code 須專門審查。Taleb 文檔無 Qlib、XQ／XS、TWSE／TPEx、FinMind、Shioaji 或 NautilusTrader 的正面 runtime 依據；其角色是反脆弱／尾部／責任的 source donor，不是 SQS 既採納平台。

### 5.2 AQT v3.0：研究方法、MLOps、工具約束

AQT v3.0 22 檔（DOC-00～21，2026-07-24）是專業研究方法與工具治理語料。來源確實有提及的模式，與實際記載如下：

| 工具／模式 | 來源確實記載 | 採用限制（來源原意） |
|---|---|---|
| pytest | DOC-02:L2066 `SEL-065 pytest ADOPTED_PRIMARY`；官方頁觀測 9.1.1（2026-06-19）、MIT（L2080） | 作 contract／negative／regression harness；工具 pass 不證明資料語義，要求 version pin、rollback、license 與 Host 真跑；本文不主張現機已裝。 |
| Polars／Arrow／DuckDB | DOC-02:L2228 Polars `ADOPT_WITH_CONSTRAINTS`；L2246 Arrow `ADOPT_WITH_CONSTRAINTS`；L2278 DuckDB 1.5.5（2026-07-22）、MIT，且「not multi-user canonical system of record」 | 必須經 Dataset／Schema／QueryContract，與 pandas／Arrow／SQL fixtures 比對；只是本地分析／interchange／adapter，不能取代 canonical schema、PIT 或 Rights；AQT 的 `SOURCE_NOT_SPECIFIED` 也提醒本地未綁定。 |
| MLflow／Qlib／vectorbt | DOC-07:L593–L595：Qlib `ADOPT_RESEARCH_ONLY`，MLflow `ADOPT_CONDITIONAL`（3.14.0 observed），vectorbt `ADOPT_RESEARCH_ONLY`；DOC-08:L3366 又把 MLflow 列 first-class adapter，但 non-role 明說不把 registry 狀態當獨立驗證 | Research/experiment lineage 或方法比較；不得替代 Decision／EvidenceEnvelope／ValidationResult，不得把 vectorbt 回測當 queue/fill/impact，也不得把 Qlib 平台當 canonical policy。 |
| DVC／lakeFS／Airflow／Dagster／OpenLineage／OpenTelemetry | DOC-15:L4808–L4817；DVC／lakeFS CONDITIONAL（PIT/rights 仍由 AQT）、OpenTelemetry 只 instrumentation、不取代 canonical evidence；DOC-14／DOC-15 談 orchestration 但列 conditional | 資料版本與 lineage 須權限／remote／PIT 可閉合；大平台不是 MVP 的預設；AQT DOC-18:L42 自承未接外部 CI／Cloud／Kubernetes／券商／Production。 |

**重要缺口（不可填空）**：對 AQT 與全 R4 117 檔做字面搜尋，`NautilusTrader`／`Nautilus` 命中 0；AQT 的 `Hypothesis` 絕大多數是金融研究物件 `Hypothesis`（DOC-00 定義），不是 Python property-based 測試套件；AQT 只寫 `property-based tests` 作方法，並未明列 Hypothesis 套件。真正明列 Hypothesis 套件版本與限制的是 R4 TW-ICT（6.161.x reference、MPL-2.0、lockfile＋seed）與 ICT&SMC（6.127.0、seed/strategy）。因此不能在報告寫「AQT 已收錄 NautilusTrader／Hypothesis library」；那是把 R3／TW-ICT 或本研究推論倒灌進 AQT。

### 5.3 TW-ICT／ICT&SMC／XQ&XS：官方資料、平台與語言邊界

- **官方資料與規則**：TW-ICT v3.0 DOC-05:L6127–L6149 將 TWSE Adapter、TPEx Adapter 列 `REQUIRED_SELECTED_FIRST_CLASS`（官方資料；上市／上櫃 InstrumentMaster、制度與交易狀態；輸出只可 `RuleSnapshot/Universe`），MOPS Adapter 列 `INTERFACE_SELECTED`（公司事件、PIT evidence；輸出只可 `EvidenceItem`），版本多為 `SOURCE_NOT_SPECIFIED / PIN_AT_IMPLEMENTATION`、licenses `official terms`、read-only、fallback manual official download。TWSE/TPEx 官方規則並非等於行情／即時資料授權；來源明列 field/endpoint drift、遲到或修訂公告等限制。
- **本地資料／測試工具**：TW-ICT DOC-00:L5889 Hypothesis 6.161.x（MPL-2.0）用 `pytest -q tests/property/`，要求 seed／lockfile pin，counterexample 是 property-based；DOC-01:L295 的 RAG baseline 是 SQLite FTS5 lexical/BM25＋exact stable-ID／alias，dense／GraphRAG／RAPTOR／CRAG 只有在 gold query 證明 baseline 失敗且 rights/privacy 可閉合才談。DOC-01:L1588–L1592 另列 SQLite 3.46.1、FTS5 3.46.1、pytest 9.0.2／9.0.3 等參考快照；這些仍是歷史 reference，並非今日 Windows Host 已安裝。
- **Pine／TradingView 邊界**：TW-ICT DOC-03:L5934–L5942 `TOOL-D03-20 TradingView／Pine` 為 commercial platform/language，purpose `visual reference and alert prototyping only`、disposition `REFERENCE_ONLY`、`NOT_CONNECTED_NOT_TESTED`；測試要求 repaint/session/feed parity，fallback Python reference。ICT&SMC DOC-02:L111 也明講 TradingView／Pine、Thinkorswim／thinkScript 只可視覺化 packet，canonical `ContextPacket` 必須能從原始資料重算。不得把 Pine 當通用標準或把畫面等同 true feed。
- **XQ／XScript**：XQ&XS DOC-00:L50,L63 自承唯一 P0 分母為 vol-01～10、211 Source Units，runtime/production/live `NOT_RUN／NOT_ACTIVATED／OFF`、human approval `PENDING`；DOC-05:L1408–L1424 的 TradingView／Pine→XQ Neutral Formula Adapter 自標 `PSEUDOCODE_NOT_OFFICIAL_XSCRIPT`，要求 pin source version、formula/data/seed/alignment/warmup、雙平台序列、numeric diff／visual diff 與 incompatible path；TT-D05-RUNTIME（L3241）等仍阻擋 runtime claim。TW-ICT DOC-05:L6119–L6125 也把 XQ/XS 列 `CONDITIONAL_SELECTED_WITH_GATE`，官方能力／版本／資料權利在 corpus 未完整閉合；DOC-10:L240–L241 則有 `PineParityHarness` 與 `TaiwanPlatformAdapter`，封裝 XQ/XS/XScript 欄位、時段與限制。

### 5.4 R4 與 SWOF／FHS／SQS-THC 無 lineage

Phase 3 專業域 lane 對 R4 117 檔全文搜尋得到 `SWOF=0、FHS=0、SQS-THC=0、GENIE=0、OpenSpec=0、Aqua=0、AQTDT=0`（`P3_ROOT:lanes/l1-professional-domain/lane-report.md:L219`）。本輪另掃 `AES` 命中 29 次，全部落在「新盛力.AES-KY」等股票新聞標題與其投影路徑，與 AES 控制面無關；`CKRS`／`PA-ASES` 為 0。故 R4 可作 **方法／限制／平台邊界 donor**，不可寫「R4 已採納 SWOF/FHS、已對齊 SQS-THC 或屬於其 lineage」。任何 R4→SQS 的映射都只能標 INFERENCE／待驗 hypothesis。

### 5.5 R4 的使用方法：方法 donor、工具限制與不可嫁接的邊界

R4 的價值不是提供 SQS 的已核准清單，而是提供三種專業校驗。第一種是世界觀與優先序：Taleb 的 survival-first、ruin budget、尾部與不確定性、可選性與責任，提醒 Phase 4 不要把「更複雜的模型或更多工具」等同於更安全；任何研究工具若放大尾部、不可逆或 proxy 衝突，反而不應納入。第二種是研究平台的工具處理模式：AQT v3.0 把 pytest、Polars、Arrow、DuckDB、MLflow、Qlib、DVC 等放在 selection card、integration contract、adoption status、fallback 與 TT 的結構裡；這與 R5 的 Port／Adapter／FitGap／ProviderOFF 是概念相似但不同來源，不能說兩者互相引用或一方已採納另一方。第三種是平台與資料邊界：TW-ICT／ICT&SMC／XQ&XS 將官方資料、XQ/XScript、Pine/TradingView、策略腳本與外部效果分離，並要求實際 build、資料權利、PIT、session、warmup 與 platform parity 證據；這正是 SQS-XQ 對接時最需要保留的負面條件。

R4 不能嫁接的地方同樣重要。第一，R4 沒有 SQS-THC、SWOF、FHS、GENIE 字面連結，因此不能說 R4「支持 SQS 的 17 區」、「要求採用 SWOF shared ports」或「設計了 SQS 的七效果槽」。第二，R4 的 AQT 或 TW-ICT 工具表即使寫 `ADOPT`、`SELECTED_FIRST_CLASS`、`CONDITIONAL`，那是 R4 自身作者文件的立場，不是 SQS 或 HGK 的 Requiredness；Phase 4 最多把它們當外部方法與限制來源。第三，R4 的 XQ&XS 文件大多自標 `NOT_RUN`、`PENDING`、`TEMP_CLOSED_WITH_TT`，不能拿來說 XQ 平台已在 SQS 環境可用；第四，R4 的工具快照多在二〇二六年七月底，任何「最新版本」都需在真正導入前重驗；第五，R4 的兩處 AES 字面命中是股票名稱，不是控制面。把這些限制寫清楚，才能把 R4 當成高價值的專業方法庫，而不是不存在的架構 lineage。

## 6. 外部「實際整合方案」來源素材：三層分類

此表依來源強度分三層：`A=來源已具名且有設計接線`（仍非已實作）；`B=Phase 2/3 或本研究推論／AES 映射`；`C=未查核／純概念或只作受限方法`。不同層不得混寫成「來源採用」。

| 方案／堆疊 | 來源具名內容與接線 | 分層與成熟度 | 主要邊界與 locator |
|---|---|---|---|
| Local-first Modular Monolith：SQLite/FTS5/WAL＋DuckDB/Parquet/Arrow | R1 工程文檔把 Windows-first、single-workstation、local-first 列首發；SQLite 作 metadata/catalog，DuckDB 作分析/parity，不持 active pointer，Parquet immutable；R5 延續，SST 先本地檔／logs；R4 TW-ICT 也把 FTS5 作 baseline。 | **A**（來源具名）／`DESIGN_CANDIDATE / NOT_INSTALLED` | SQLite 只為 metadata/ACK、不是金融真相；DuckDB 不持有 active pointer；Arrow 條件；Rights/PIT/version probe 不可省。`R1-D03:L625,L705,L709–L712`；`D:L282`；`S:L429,L447`；`R4 TW-ICT DOC-01:L295`。 |
| Hermes Native Host＋Codex bounded DEV | R3 架構圖：Hermes Desktop/Profiles/Kanban → SBL/PIPD/HGK → Codex CLI/SDK → tests → R16；R5 Q／P／S 重述，版本漂移；Codex 由 AES Grant/WriteSet 約束只是後期 Phase 映射。 | **A**（架構具名）／Host `HOST_PENDING`；AES 約束部分為 **B** | 第二 AgentOS／scheduler 禁止；模型名稱≠executor；任一 Host 須 exact binary SHA、First API、Stop、Profile；`B:L39–L58`；`Q:L29–L33,L64–L65`；`S:L426,L459,L503`；AES 部分為 Phase 1/2 映射。 |
| OpenSpec／Spec Kit 作 lossless author/spec view | R5 P 把 OpenSpec/SpecKit 限 proposal／Delta／review view；R5 Q 記 OpenSpec v2.0.0；SST target v2.1.1／Spec Kit 1.4.3 candidate；原 SBL `integrations/pipd/` 仍是 Writer。 | **A**（來源具名 view adapter）／OPTIONAL_EVAL；AES Blueprint Compiler 取代是 **B** | 不得第二 requirements SSOT；須 roundtrip OriginalID/SHA/NEG/Owner；`P:L376,L398`；`S:L434–L435,L504–L505`；`B:L59`。 |
| Fabric FDA Router／Lease／Capability Matrix＋XQ/XS 七效果槽 | R5 D 明列 FDA/XQ 七槽；SST L574–L590 給每槽 reads/writes 與 zero-mouse、Build/SKU、Lease、OriginalRaw；XQ/SH 為原 Reader，pywinauto/UIA 只 backend。 | **A**（來源具名整合邊界）／`CONDITIONAL_XQ_SLOT`、`HOST_PENDING` | 第二 CUA／GUI controller 禁止；GUI ACK 不等 Fill；`broker_live_submit` 零正例；`D:L297–L309`；`S:L576–L590`；`Q:L77`。 |
| Thin Adapter／MCP official SDK | R3 的原則是 Port/Profile/Adapter/Packet/Receipt；SST CAP-INTEROP 用 Official MCP SDK＋typed local Adapter，但僅真 Need 才 THIN_ADAPT，allowlist/schema/timeouts/ProviderOFF、不得無界 discovery。 | **A**（來源具名條件 adapter）／`EVAL或THIN_ADAPT`；把 MCP 當通用工具匯流排是 **C** | MCP ToolFound 不取得 Grant；R17 要求 handshake schema hash、audience／TTL；`B:L52`；`S:L440`；`S:L1572` 對 TECH-013 的 interop seam 條款。 |
| GitHub Actions／Lockfiles＋讀寫分離 CI，gh-aw optional 只讀 triage | R3/LP r4 把 Actions lockfiles 與 gh-aw 列 optional 方法；R5 P 列 CI 不做 R16；SST 只在既有 repo 的 EVAL_ONLY_UNTIL_REPO。 | **A**（來源具名）／有 repo 才重用；gh-aw 只評估 | CI green≠R16/Issuer；禁用浮動 tag；不得 auto merge/release；`B:L68–L69,L74`；`P:L385–L386`；`S:L513`。 |
| Local logs／Journal＋OTel（必要時）／Prometheus-Grafana conditional | R5 SST 先 local file/event logs＋Hermes checkpoint；OTel／Prometheus／Grafana 只有跨 consumer 可觀測 need 才 OPTIONAL_EVAL；原 Journal/LastGood 是 SRE 邊界。 | **A**（來源具名順序）／`OPTIONAL_EVAL` | 不為 MVP 裝整座 Prometheus/Grafana；`monitoring down` 不得讓金融 core 不能動；OTel span 不當成交；`S:L447–L448`；`Q:L79`；`B:L1559`。 |
| MLflow／Qlib／DVC／vectorbt conditional research adapter | R3 工具表與 R5 基座限制 MLflow/Qlib；R4 AQT/Taleb 也把它們限研究／tracking；SST 將 MLflow／Qlib 保 ECP HARD；DVC、vectorbt 多 EVAL comparator。 | **A**（來源具名候選）／**HOLD**：HARD vs EVAL 未解 | 第二 TrialRegistry／Promotion／Risk Authorization 禁止；OOS/成本/IC/Owner 不可由 metric 取代；`B:L1126–L1127,L1541,L1542,L1549–L1551`；`P:L382,L400`；`Q:L72,L84,L88`；`R4 AQT DOC-07:L593–L595`。 |
| R4 研究方法／測試工具鏈（Taleb＋AQT＋TW-ICT） | R4 互不相關的專業文獻，各自列 Pydantic／JSON Schema／SQLite FTS5／pytest／Hypothesis／Polars／DuckDB／MLflow／Qlib 等工具，但沒有 SQS／SWOF 接線。 | **C**（對 SQS 整合是概念／待驗） | 只能作方法限制、fixture 與 comparison；不可宣「R4 已為 SQS 設計」；`R4-*` 見 §5；R4 無 SWOF/FHS/SQS-THC 字面。 |
| AES 1.0.0／CKRS 0.7.0 thin control plane＋FDE/JIT/Blueprint Compiler 映射 | Phase 1／2／3 將 FHS 七根、SWOF 八 ports、R3 17 區轉為 AES 控制面／CKRS 證據平面／read-only projection；R3/R5 字面 AES／CKRS／PA-ASES 皆 0。 | **B**（Phase 2/3 的研究推論／新映射）／`TEST_ENV_ONLY`、`loop audit FAIL_CLOSED` | 只能作工程／研究控制建議，需 Owner 正式變更；不得取代 HGK／金融 Owner；不能寫來源已採納；`P3_ROOT:lanes/l3-upgrade-evolution/lane-report.md:L440`；Phase 1／2／3 報告。 |

## 7. 衝突、缺口與不可越界清單

| ID | 衝突／缺口 | 來源證據 | 本 lane 裁決與 Phase 4 禁令 |
|---|---|---|---|
| C-01 | MLflow／Qlib：ECP HARD vs DOC17／TOOL54 RESEARCH_ONLY／EVAL | `B:L1126–L1127` 與 `B:L1541,L1549`；`D:L326`；`P:L382,L400`；`Q:L72,L84,L88` | 列 `HARD_SOURCE_FITGAP_HOLD`。不自行降 Optional、不自行安裝；交原 ECP Requiredness Owner 書面 FitGap／CR。 |
| C-02 | OpenTelemetry／GitHub Actions／SBOM 等亦有 HARD vs conditional 張力 | `B:L1131–L1142,L1559–L1568`；`S:L447–L449,L513–L515` | 保留原 HARD 義務、依受影 Scope 與 Need 分期；不能因 R5 SST 寫 `OPTIONAL_EVAL` 就把原義務抹掉。 |
| C-03 | Temporal／Restate／Kafka／Redis／K8s／Neo4j 等重型服務不是預設 | `D:L326`；`Q:L33`；`S:L450,L516`；`B:L1128–L1130,L1560–L1568` | `DEFER_NOFIT／DEFER_BY_DEFAULT`；無 named Need、量測瓶頸、Owner 與 rollback 不得預設。 |
| C-04 | OpenSpec 版本鏈 | `P:L398`（v2.0.0）；`S:L504`（v2.1.1 candidate）；`P3_ROOT:tools/external-tool-evidence-phase3.md:L15`（fresh web v2.4.2 2026-12-21） | 版本只是公開 release／文件觀測，未安裝、未 pin、未 license/probe；OpenSpec 仍不得當第二 Canonical。 |
| C-05 | Hermes 版本鏈 | `B:L7–L9,L74`（v0.22.5 は host 指定）；`P:L374`／`Q:L64`（v0.23.1 target）；`S:L426,L503`（v0.23.2 target）；`S:L37,L62`（作者級 only）；Phase 3 又列 HOST_PENDING | 不得把 target 當 installed；v0.22.5／0.23.1／0.23.2 各有 author 日期，需原 Host Owner + 真 Windows binary／SHA／first API／Stop 才可升格。 |
| C-06 | R3／R5 literal AES／CKRS／PA-ASES = 0 | 本輪直接掃 R3 65 檔、R5 82 檔，及 `P3_ROOT:...l3...:L440` | AES-first 是後續研究／工程映射，不是來源採納；不得寫「來源已採用 AES／CKRS」。 |
| C-07 | R4 無 SWOF／FHS／SQS-THC／GENIE lineage | `P3_ROOT:...l1...:L219`；本輪 R4 117 檔字面核對；R4 `AES` 29 次全為 `AES-KY` 個股新聞 | R4 只能作方法、工具限制與平台邊界 donor；不可捏造 lineage 或對齊聲明。 |
| C-08 | 重複與日期污染 | Phase 3 l3 `L427,L439`；本輪 hash 驗證 R3 12 重複群、26 路徑、14 冗餘；R5 82 檔 82 個不同 SHA、0 完全同檔 | 重複副本不能當獨立證據；14 檔 inventory 曾被誤列 G0，世代與效力一律以正文版本、作者日期、來源位階校正，不以檔名或 head date 代替。 |
| C-09 | Owner 未簽／原 Reader 未綁／runtime 未證 | `S:L37,L45–L62,L546`；`P:L20–L25`；`Q:L25,L37–L43` | 保持 `OWNER_DECISION_PENDING`、`ORIGINAL_READER_UNBOUND`、`HOST_PENDING`、`REPO_UNBOUND`；不可宣 Owner approved、Original Checker、Release 或 production。 |
| C-10 | 101 ICT 的 34 vs 35、80 vs 83 B、Source 快照分母不同 | Phase 3 l3 `L433–L441`；`Q:L86`；R4 各卷自述分母不同 | 保留原 ID 差額與 OPEN／TT，不虛構第 35 個已核准 object，不把 24/80/83/92/81 當統一服務數；未查核的「40?」不填。 |
| C-11 | R4 工具誤植風險：NautilusTrader 不在 R4；AQT Hypothesis 是研究物件 | 本輪 R4 117 檔字面搜尋：Nautilus 0；AQT Hypothesis 為 OBJ-05；TW-ICT/ICT&SMC 才有 Hypothesis 套件版本 | 只列來源確實記載者與限制；不得把 AQT 的 Hypothesis 物件說成 Python 套件，也不得把 R3 的 NautilusTrader 倒灌成 AQT／Taleb 記載。 |
| C-12 | Fresh web 與 Phase 3 summary 的覆蓋邊界 | `P3_ROOT:tools/external-tool-evidence-phase3.md:L10–L19`；Phase 3 registry summary 只列 15 個 Requiredness 類別（419），原表 36 類（440） | fresh web 只支持公開存在，不證明 license/runtime；summary 須回原表補 21 個單列尾部類別；不把 partial 當完整分佈。 |

### 7.1 衝突處理原則：保留雙欄，不急著裁決

本 lane 對衝突採取三個原則。第一，**來源義務與作者候選分欄保留**。MLflow、Qlib、OpenTelemetry、GitHub Actions 等在原 ECP 是 HARD，在同一藍圖的另一表或 R5 SST 可能是 EVAL、OPTIONAL 或 CONDITIONAL；正確寫法是同時列出原 ID、Requiredness、action、Need 狀態與衝突，不是挑對自己方便的一欄。第二，**未決不靠安裝或版本頁面關閉**。任何 GitHub Release、公開文件、官網摘要、作者文件或本報告都不能替代原 Owner／Reader 的 Scope 裁決；若無原 Scope／SourceSHA／License／Binary／POS-NEG，狀態只能保持 HOLD。第三，**安全類禁令優先於效率敘事**。即使某工具可加速開發，只要它會取得第二金融 Writer、繞過 R09／R00／R13／R16、將 GUI ACK 當 Fill、或進行未經授權 live submit，就先 DENY；這不是對創新的悲觀，而是來源對金融產品的硬邊界。

對 Phase 4 的實務動作，衝突不是要「一次全部解掉」，而是建立 Conflict Ledger：每一列記錄衝突 ID、兩個來源定位、牽涉 OriginalID、目前 can't-claim、需要的 Owner／Reader 決定、最小可逆試驗與 no-go 條件。當 Owner 未回覆時，合法的工作不是降低要求，而是先做不依賴該衝突的局部（例如先重用 SQLite／FTS5、既有測試、唯讀資料探測、文件來源校驗）；當 Owner 回覆後，再更新 Scope 與 receipt。這種「可前行的部分先走、受影響的義務停住」正是來源的 fail-closed 而不是停滯：既不缺證據硬跑，也不刪掉產品需求。

## 8. 對 Phase 4 的導入建議（研究裁決，不是核准）

### 8.1 依 domain 的可大幅 external adopt／adapter／MUST_SELF_KEEP／EVAL-DEFER

| Domain／能力 | Phase 4 建議 | 可引用的外部輪子（來源支持） | 不可外移／停止條件 |
|---|---|---|---|
| Local state／search／analytics | **可大幅重用＋薄 adapter** | SQLite WAL/FTS5、DuckDB、Parquet、Arrow、Python stdlib file／grep fallback；R1 local-first、R4 TW-ICT FTS5 baseline | 不建第二 Canonical State／PolicyDB／RAG Truth；DuckDB/Parquet/Arrow 版本先 probe；無 rights/retention/TTL 不索引。 |
| Testing／property／CI | **可條件 adopt** | Python unittest、pytest、Hypothesis、GitHub Actions／lockfile／secure-use；R4 TW-ICT/ICT&SMC 對 Hypothesis 有版本與 seed 限制 | Maker test 不等 R16；CI green 不等 Checker／Release；Hypothesis 測試若真需要才加，不強加第二 runner。 |
| Schema／deps | **可重用原棧＋薄 probe** | Python、Pydantic、JSON Schema 2020-12、lockfile／uv（若真需）；R4 AQT/Taleb 亦用 Pydantic／Schema 作 validation | 不私改 Windows/XQ ABI；不默認補值／coerce；schema 通過不等金融語義正確。 |
| Spec author view | **只可 optional thin view** | OpenSpec、GitHub Spec Kit；原 SBL/PIPD 仍是 Writer；AES Blueprint Compiler／CKRS 只是 Phase 2/3 B 映射 | 無 roundtrip 測試、無 OriginalID／SHA／Owner 保全、無 Owner 核可前不寫入 canonical；不得稱第二 PI/PD SSOT。 |
| Native UI／Agent Host／Executor | **optional thin adapter** | Hermes Desktop／Profiles／Kanban／Delegation（版本待 probe）、Codex CLI／SDK＋Git worktree（原 SQS 經驗） | Host 無 binary SHA／First API／Stop 不跑；不建第二 AgentOS／queue／scheduler；不以模型名取代 executor；Live ORDER DENY。 |
| XQ/XS/FDA/市場規則 | **薄 adapter＋唯讀** | Fabric FDA Router/Lease/Matrix、XQ/XS Read-watch、TWSE/TPEx official RuleSnapshot；R4 XQ&XS 亦要求 XQ Build/SKU/Session、Pine reference only | 沒有 exact Build/SKU/Lease／OriginalRaw 即 HOLD；不重造 desktop controller；GUI ACK 非 Fill；broker_live_submit 零正例；官方規則與即時資料權利分開。 |
| 研究／MLOps／quant platform | **條件式評估／薄 comparator** | MLflow、Qlib、DVC、vectorbt、NautilusTrader（皆候選，MLflow/Qlib 有 HARD 衝突）；R4 AQT/Taleb 只作 research/conditional；未來可試 skfolio/MAPIE 等 EVAL 方法 | 不可謂已選；不建第二 TrialRegistry；不自動 Promotion／RiskAuthorization；HARD 未由原 Owner 解決前不得安裝，DVC 不外送 remote。 |
| 金融 Truth／Risk／PIT／BoR | **MUST_SELF_KEEP（不可外包）** | 原 `fsdt`／`temporal`／Five Clocks／Rights／R00／R02／R09／R13／R16／R18；原經紀商／交易所 Reader；AES/CKRS 只可證據投影 | 任何外工具（AQT、Taleb、XQ、MLflow、Qlib、vectorbt、LLM）不得寫 RiskAuthorization／NoTrade／OrderIntent／BrokerFact；Paper／SimFill／UI 不得升真；live 保持 DENY。 |
| Knowledge／GraphRAG／Memory | **先 lexical，後 EVAL** | SQLite FTS5/BM25、原 SWNDF／Knowledge Kernel；vector／GraphRAG／Neo4j／pgvector 列 EVAL，未證 recall 缺口不採 | 撤權後索引不能續讀；graph／embedding／summary 只 projection；不得用 agent memory 替代 rights/PIT。 |
| SRE／Observability／CI supply-chain | **本地 baseline＋條件 OTel／Release 工具** | 原 Journal／LastGood／local logs；OpenTelemetry optional carrier；SBOM／Attestation／SLSA／Sigstore／OpenSSF 依 Release 適用範圍；gh-aw 只讀 triage | 不建第二 SRE／Ops SSOT；不為 MVP 裝 Prometheus/Grafana；CI／SBOM／簽章都不能單獨構成 R16／R18 或 Release；未知 effect 不盲重試。 |
| Heavy orchestration／scale／graph DB | **EVAL／DEFER／DENY** | Temporal／Restate／Kafka／Redis／K8s／Neo4j／PostgreSQL／Qdrant 等僅條件式被提名；R5 D/Q/L33 明確列為反例 | 沒有 named Need、量測瓶頸、Owner、成本／安全／退出證據不得預設；不得把單機 MVP 改成微服務或第二 runtime。 |

### 8.2 建議的 Phase 4 准入順序（全部為研究／設計 gate）

1. **G0 原機與原 Repo 盤點**：對每個重用候選填 `Need`、`OriginalID`、`SourceRequiredness`、`Owner/Writer`、`OriginalReader`、`existing occupant`、exact tag／commit／binary／Python ABI、Windows/OS、License、Rights、Cost、ProviderOFF、Rollback、NEG。未綁定即 `HOLD`，不以文件標題補零。
2. **G1 薄 adapter／probe**：先對本地資料與測試（SQLite／FTS5／DuckDB／Parquet／Arrow／unittest／pytest／Hypothesis）、Repo/CI、OpenSpec/SpecKit view、MCP/CLI 薄邊界做 isolated trial；每個 trial 一個 Need、一份 POS/NEG／EDGE／SEC fixture、一份 consumer ACK，不一次安裝 440。
3. **G2 受影 HARD 衝突裁決**：要求原 ECP Requiredness Owner 對 MLflow／Qlib／OTel 等發出 Scope／FitGap／CR，必要時把原設計 HARD 保留、適用範圍與時間切分清楚；未解前不宣選型，更不宣 qualified。
4. **G3 條件式研究與平台 adapter**：只有明確研究 Need 才做 MLflow/Qlib/DVC/vectorbt 等 comparator；只在 Recall 缺口量測成立才試 embedding／GraphRAG；只有 Host 真 probe 才碰 XQ/FDA／Hermes。
5. **G4 重件與 live 的最終紅線**：Kubernetes／Kafka／Redis／Temporal／Restate／Neo4j／第二 AgentOS 仍不納入 MVP；所有金融 effects 仍需 R09/R00/R13/R16/R18；`broker_live_submit` DENY；任何 AES 映射只作工程控制研究，source 未採納、Owner 未簽。

### 8.3 最終判決

本 lane 對 Phase 4 的建議是：**在保留 SQS 原金融／資料／方法／UI／編譯器責任與原 Owner 權位下，最大化重用既有本地棧、SQLite/FTS5、DuckDB/Parquet/Arrow、Python 測試與 CI、OpenSpec/SpecKit 的 lossless view、Hermes/Codex 的 bounded adapter、Fabric FDA 的受控 XQ/XS 讀口；對 MLflow/Qlib/OTel 保 HOLD 並請原 Owner 裁決；對 Temporal/Restate/Kafka/Redis/K8s/Neo4j 等重件維持 DEFER；對金融 Truth、R09/R00/R13/R16/R18 與 live order 維持 MUST_SELF_KEEP／DENY。** 這是由來源的意圖、17 區、440 混型 registry、R4 工具限制與 Phase 1–3 控制面推論出的**研究建議**，不是所有工具已安裝、不是任一工具已 runtime／production、不是來源已採用 AES/CKRS、不是 Owner 已批准，也不是 Release／實盤准許。

### 8.4 建議的 Phase 4 證據包與拒絕條件

為避免 Phase 4 又變成另一份「工具清單」，建議每個導入候選都只成立一張薄薄的可拒收卡，至少包含：原需求與 OriginalID、對應 17 區與 Phase 3 類別、來源定位與 Requiredness、既有占用與 gap、候選工具／版本／tag／binary SHA、License 與 OS／Windows 相容性、資料 Rights 與 retention、最小 POS／NEG／EDGE／SEC fixture、Host／Repo 真探測、ProviderOFF 與 rollback、Consumer ACK／原 Owner 待決狀態。沒有卡或卡上缺欄，不以「已有文件」或「社群很熱門」補空白。對研究或 ML 類工具，卡片還需另一欄明列「不取得 Promotion／RiskAuthorization／BrokerFact／Release Authority」；對 XQ／FDA 類工具，卡片必須明列 exact Build／SKU／Session／WindowLease 與七槽各自效果；對 CI／SBOM 類工具，卡片必須明列「不會自動 merge／發版／取代 Checker」。

建議接受標準也要從「裝得起來」改為「不裝錯、不越權、可回退」。第一層是 **來源一致性**：能否回到原 ID、原文與 Requiredness，且沒有把 AI 建議冒充用戶、沒有把 R4 冒充 lineage。第二層是 **邊界安全**：是否保持單一 Financial Truth、單一 Writer、NoTrade、R09/R00/R13/R16/R18、GUI 非 Fill、Live DENY。第三層是 **可逆與可觀測**：是否 pin、是否有 exact version／hash、是否有 POS/NEG 證據、是否有 ProviderOFF、是否可回到 LastGood、是否不會在未知 effect 盲重試。第四層才是 **效率增益**：是否真的縮短工時或降低成本，且未用新治理成本抵銷。未達前三層，效率論述不接受；這也是本報告把「先重用」放在「最新版本」之前的原因。

最後，本 lane 的交付本身只應作為 Phase 4 的來源證據地圖與裁決輸入，不是工程施工許可。任何 Phase 4 主報告若引用本報告，應同步保留三句：來源沒有採納 AES／CKRS；沒有任何工具因文件或 registry 而成為已安裝；沒有 Owner 核准、Runtime、Production、Release 或實盤授權。只有原 Owner／Reader 在真實 Scope 中作出有期限的決定，且真 Host／Repo／Windows 證據與獨立驗收齊備，才能把任何列從 HOLD 升格。否則本報告最大價值，正是幫團隊避免在錯的地方節省、在不可外包的地方重造，以及在不可承受的尾部上過度工程。

### 8.5 十七區逐區 Phase 4 預檢問題

01 **Native Host**：原機是否已有可讀回的 Hermes binary、Profile、Gateway、首個合法 API 呼叫與 StopObserved？若沒有，是否能在不影響研究與工程控制的前提下回退 Direct／READ／DRAFT？是否避免把新版 Release 當本機能力？
02 **Coding Executor**：Codex CLI／SDK 是否有獨立版本 pin、Repo HEAD、ACL、WriteSet、preimage／postimage、diff、test raw 與 Undo？若沒有 Grant／Lease，是否能只輸出 PatchPlan 而不寫檔？
03 **Spec/PIPD**：原 SBL／PIPD Writer 是否仍是唯一 Canonical？OpenSpec／SpecKit 的 view 能否一鍵 roundtrip OriginalID、SHA、Owner、NEG、Requiredness，且不會被下游誤用為 Writer？若不能，是否只保留離線草稿實驗？
04 **Test／Skills**：現有 unittest／pytest／Hypothesis 的邊界是否可分開 Maker 與 Checker？property tests 是否有 seed／strategy 與 contract fixture？Superpowers、gstack、GSD、mattpocock 等方法是否只作方法清單，而不被包成新的 Agent 團隊或 Runtime？
05 **Language／Schema**：Python、Pydantic、JSON Schema 版本是否與原 Windows／XQ／Legacy ABI 相容？升級是否有一個以上的 rollback fixture 與 strict validation？uv 或新 lockfile 是否只是候選而非全域替換？
06 **Local State**：SQLite／FTS5／WAL 是否為真既有、是否有單寫者、busy timeout、checkpoint、migration、備份與撤權演練？Hermes Kanban SQLite 與 SQS Journal 是否分帳？是否會誤把 task 完成當金融狀態完成？
07 **PIT Analytics**：DuckDB／Parquet／Arrow 的實際讀寫版本、schema、timezone、partition、null、decimal 是否已 pin？DuckDB 2.0 是否只用 shadow／dual-reader？查詢是否有 known_at、closed bar 與 Rights 過濾？
08 **Numeric／ETL**：NumPy／SciPy 是否為既有；Polars、pandas、TA-Lib 是否真有量測缺口？是否有兩套 DataFrame 語義造成的 SSOT 風險？第三方指標是否被誤當 ICT Canonical Oracle？
09 **Experiment**：MLflow／Qlib 的 ECP HARD 與 TOOL54 EVAL／RESEARCH 是否已有原 Owner 裁決？若沒有，是否維持 HOLD？若要做研究 comparator，是否有 TrialRegistry／OOS／Cost／PIT 與不可 Promotion 的專用負例？
10 **Knowledge／RAG**：原 SWNDF／Knowledge Kernel 是否有可讀回介面？SQLite FTS5／BM25 是否可作為 lexical baseline？向量與 GraphRAG 是否只在 gold query 證明 recall／rights 缺口後試點？撤權是否可追到 cache 與索引？
11 **Chart／UX**：V02／V05／V06／V08 或其他 WorkSurface 是否為真 users 的 vertical slice？Hermes Plugin 是否經真 Host Loaded 與 ESM／SDK ABI 驗證？是否避免自建完整交易終端與把 UI 當成交真相？
12 **Repo／CI**：原 GitHub Actions／CODEOWNERS 是否已存在？是否使用 full commit SHA 或 lockfile？CI 是否只產生 raw evidence、不簽 R16／R18？是否有 least privilege、artifact 保存與退出？
13 **Agentic CI**：是否真有只讀 triage／review 的 Need？`gh-aw` 是否可設為完全不寫、不 merge、不發版、不取得 secrets？若只是好奇，是否維持 EVAL 而不加入 S1？
14 **XQ／XS／FDA**：七槽各自的原 Reader、Build、SKU、Session、WindowLease、zero-mouse、OriginalRaw 是否都可由原 FDA 取得？若沒有，是否保持 HOLD？是否禁止第二控制器、滑鼠鍵盤注入與任何 live submit Token？
15 **Risk／Finance**：R09／R00／R13／R16／R18 與原金融 Writer 是否有明列不可外包？外部方法（Taleb、AQT、ICT/SMC、XQ）是否只作方法或觀察？NoTrade、Paper、SimFill、GUI ACK、BrokerFact、Book of Record 是否分型？是否仍有無權限升格路徑？
16 **Observability／SRE**：原 Journal、Incident、LastGood 與本地 logs 是否足以處理 UNKNOWN effect 與停止？跨多 consumer 的可觀測需求是否真實存在？若不存在，是否 NOFIT 而不用 PROMETHEUS／Grafana 全套？OTel 是否只作 carrier、不取代 canonical evidence？
17 **Supply／Scale**：Release 的適用 Scope 是否真的需要 SBOM／SLSA／Sigstore／OpenSSF？這些證據是否由原 Publisher／R18 接收？是否禁止星數、簽章或 SBOM 單獨宣告安全？K8s／Kafka／Redis／Temporal／Restate／Neo4j 等是否完全沒有 named Need 與量測瓶頸，因此維持 DEFER？

### 8.6 不應以「省工時」名義做的事

第一，不得把 registry 的 440 列、513 准入或 54／378 直接換算成導入包數。這些是來源身份與適用性分母；把它們當安裝清單，短期看似「一次規劃完整」，長期會造成大量死依賴、權限膨脹、維護債與測試空洞。第二，不得把「可重用」寫成「已重用」。沒有真 repo probe、版本 pin、原 Reader 與證據，就只是策略；策略不是環境事實。第三，不得為避免自造就重造一個「整合框架」：如果為接 10 個輪子而自建一個新 scheduler、新 registry、新 MCP broker、新 UI 框架，實際只是把多個 wheel 變成一個更大的自製輪子。第四，不得把外部工具升格成治理權威：工具只可產生證據、投影、候選與 adapter receipt，不能簽原 Owner、R09、R16、R18 或 Publisher。第五，不得用 AI 生成的引用或摘要補足未讀原文；所有長表格、版本、引文都應有可重開的原文與行號。第六，不得把延後當失敗：把重型服務、MLflow／Qlib 衝突與 XQ 平台探測保持 HOLD，是為了保住 S1 合法研究與工程 FUE；在無真 Need 前不裝，正是來源反過度工程原則的一部分。

### 8.7 最終可交接的三層結論

**可安全交接的 FACT**：來源存在最大化重用與反過度工程的用戶要求；17 區與 440/513/54/378 有明確原 ID 邊界；R3/R5 字面沒有 AES/CKRS/PA-ASES；R4 沒有 SWOF/FHS/SQS-THC/GENIE 連結；R4 工具表對各工具有限制與日期；OpenSpec／Hermes 等版本鏈只是觀測；有重複檔、日期污染與 Requiredness 衝突；本報告所有短引均可回原行。**可安全交接的 INFERENCE**：Phase 4 的第一波應以本地資料／搜尋／測試／薄 view／FDA 唯讀 adapter 為主，先重用原 core 與已存在基礎；對 MLflow／Qlib／OTel 等 HARD 衝突保持 HOLD；AES-first／CKRS 只是 Phase 1–3 的新映射，不能冒充來源歷史。**必須保留的 GAP**：Owner 未簽、原 Reader 未綁、真 Windows Host／Repo／Binary／First API／Stop 未證、Notebook/Gateway/FDA/XQ 真 Build 未證、MLflow/Qlib 等 Requiredness 未裁、資料 rights 與 R4 當期版本未重驗。任何後續工作若把這三層混成一種口吻，就會超過本報告的 claim ceiling；反之，只要三層分開，本報告即可作為 Phase 4 的直接來源證據地圖與拒收測試清單。

### 8.8 交付前的來源品質與交接限制

本報告所稱「來源已具名」，只表示原始文件在特定行號確實寫出該工具、平台、方法或架構，不表示該文件已取得原 Owner 的正式批准，也不表示該工具現在仍維持相同版本、相同授權或相同能力。尤其許多文件是作者端設計稿、審計修補稿或討論稿，並非原 Domain Writer 的核定正文；它們可以作為需求、設計理由、負面案例與版本線索，但不能直接作為工程許可。若後續報告需要把某項建議升級成施工項目，仍必須回到真正的原 Reader、原 Issuer 與原資料權利人，取得可撤回的決定與可回讀的證據。這種分層並不會削弱原文件價值，反而讓原文件在產品方向、風險邊界與工程取捨上更可信。

第二個品質限制是時間。R3 與 R5 的版本常見同一個月內多次變動，Hermes、OpenSpec、gstack 等名稱後面的數字只是作者查閱公開頁面後的候選記錄；同一個名稱在不同文件可能代表不同目標或不同觀測日期。若把較晚日期自動當成正式取代較早版本，會跳過原文件自己保留的 SUPERSESSION_PENDING、OWNER_DECISION_PENDING 與 HOST_PENDING。因此，正確做法不是急著選一個日期，而是把使用者實況、作者設計、公開 Release 觀測、真機安裝與正式採納五個層次並列，任一層缺證據就明示缺口。這樣讀者才能分清「文件很新」與「產品狀態已改變」是兩件不同的事。

第三個品質限制是引用邊界。本報告明白保留 R4 與 SQS 歷史設計沒有字面關聯的事實，也保留 R3／R5 沒有 AES／CKRS 字面的事實。這些否定證據同樣重要：它們阻止團隊把後來的整合方案說成傳統，把研究者的映射說成前人共識，或把今日的技術選擇誤寫成舊文件的既定要求。未來若要做更強的語義相關性分析，應另立研究問題，並說明採用的概念映射與反例，而不能只靠名稱相似就宣稱 lineage。尤其工具名稱相同時，背後仍可能是不同版本、不同託管方式、不同授權或不同領域語義，必須以原 ID 與原型別分開。

第四個品質限制是責任邊界。所有外部套件、專業文獻、研究方法與平台文件，都只能對其被定義的任務負責；它們不能因為文件寫得完整，就取得金融產品責任、風險承擔或最終核准權。單人使用者與 AI 的分工仍要回到原設計：AI 可以協助探索、提出候選、撰寫草稿、執行受界測試與整理證據，但不可自行成為資金所有權人、券商授權者、法遵核准者或獨立檢查者。這個限制在任何「自動化」「無人值守」或「全 AI 自主」的口號下都不會消失；無人值守只適用於被明確定義的研究或分析部分，不能外推成實盤交易或可逆責任的替代。

第五個品質限制是正反證對稱。本報告之所以同時保留 HARD 名單與大量負面案例，是因為來源的價值不僅在告訴團隊可用什麼，更在告訴團隊何時應停止、退回或拒收。例如工具版本不明時應停止、授權未核時應禁用、資料權利不足時不得索引、未知副作用時不得盲重試、GUI 畫面不得當成券商事實、外部模型不得越過風險否決。這些停止條件應被當成工程契約的一部分，而不是寫在附錄裡的提醒。只要 Phase 4 能把「可做」與「不可做」同時納入驗收，就能在不膨脹平台的前提下，保留下一步真正需要的彈性與證據。

### 8.9 供 Main 合併的簡明裁決句

供主報告採用的第一句應是：**來源顯示使用者明確要求最大化重用現成輪子、避免自造與過度工程，但來源同時要求保留原金融、資料、方法與治理邊界；因此 Phase 4 的正確方向是薄介面重用而非整套平台移植。** 這句話同時保留意圖與限制，不會被讀成「全部安裝」，也不會被讀成「甚麼都不能用」。第二句應是：**十七技術區與四百四十列是設計分類與來源身份台帳，不是服務數或採購清單；每個候選都必須回到原始需求、必要程度、現有佔用、權限、版本與退出條件。** 這句話保護後續讀者不把表格規模誤認成工程範圍。

第三句應是：**在必要程度衝突尚未由原所有者裁決之前，資訊追蹤、追蹤伺服器與高效能研究框架等條目只能維持受影響保留，不能由作者自行降級或升級。** 這句話直接反映機器學習與量化研究工具在原文件中的雙重表述，並避免把研究平台當成金融決策平台。第四句應是：**專業技術文獻只能作為方法來源、工具限制與平台邊界的證據，不能被寫成舊有產品設計的歷史依據，也不能被寫成已經與原產品完成整合。** 這句話守住文獻與產品之間應有的距離。

第五句應是：**任何版本字串、公開發行頁、作者草案或網路摘要都不等於本機已安裝、已驗證或已核准；沒有真實主機、真實倉庫、真實建置、權限、授權與回讀，就只能停在設計與評估。** 第六句應是：**所有後續工作仍以金融真相、獨立風險、人工最後授權、外部世界事實與獨立審查作為不可外包的邊界；外部工具可以減少周邊工程量，但不能取得這些權威。** 把這六句放在主報告開頭，足以后續章節反覆引用，而不需要每次重述全部背景。

最後，若主報告需要一句最短結論，可用：**先重用本地既有能力與薄協定，按需求逐項評估外部工具，守住金融與權限邊界，把重型平台與未決衝突留在保留區。** 這不是保守拒絕創新，而是把工程量集中在真正不可替代的金融語義、風險控制與證據品質，並把已被歷史證明成熟的能力交給外部輪子。只有在這個次序下，「最大化重用」才不會變成「最大化依賴」或「最大化治理」。

### 8.10 交接使用說明

本報告可被當作三種用途使用。第一，作為 Phase 4 導入裁決的來源索引：每個建議都連回原始行號，讀者可以重新打開原文核對語氣、必要程度、限制與是否只是作者建議。第二，作為拒絕過度擴張的清單：當有人提出想先安裝大型平台、建立第二套代理作業系統、新增分散式佇列或直接開啟實盤接線時，本報告的十七區表與衝突章節可用來要求他先證明需求、權限、成本、資料權利與退出方案。第三，作為後續研究缺口清單：原所有者尚未裁決的必要程度衝突、真實主機與倉庫尚未探測、專業文獻版本已過觀測日期、平台建置與帳號權限未核，都應轉成待決追蹤項，而不是被併入模糊的完成聲明。

使用時也請保留本報告的三個消極條件。第一，不可把任何表格列舉當成安裝要求；第二，不可把任何外部工具或專業文獻當成金融權威或所有者批准；第三，不可把作者端版本、網路發行摘要或本報告推論當成實際執行結果。只要這三個條件仍在，團隊就可以安全地先做低風險重用與薄接線，同時把重型元件、未決衝突與高權限效果留在隔離與待決區。這種克制不是降低野心，而是避免把實作精力浪費在可替換的周邊，同時守住真正不可替代的風險、真相與責任。

### 8.11 最小充分落點補充

若後續只能先做一件事，建議先做「既有本地能力與需求對照」：把真實倉庫已有的搜尋、狀態、資料、測試、文件與介面讀出來，逐項標明是否已存在、版本為何、由誰維護、是否有權讀取、能否在無外部帳號時工作。這一步不需要新增平台，也不需要先說服任何人接受新工具，卻能立刻把大量重造項目排除。第二步才是對真正缺口做薄接線與同版正反例，第三步才評估研究平台與專業工具，最後才討論任何重型服務、跨機器部署或金融外部效果。依此順序，最大重用才會落在真實工程量上，而不是落在另一套抽象治理與工具清單上。

### 8.12 最終界線提醒

本報告對於任何工具的描述，均以「來源是否記載、角色是什麼、限制是什麼、是否需要薄接線」為準，不將文件中的設計語氣轉寫成現實狀態。讀者若要把某列升格為施工或採購，必須另開受影響範圍的變更審查，並附上原始需求、版本與授權、主機與倉庫讀回、正反例與退出方案。語言模型可以協助整理與交叉比對，但不能替代原所有者、原讀者、獨立檢查者或真實世界資料。這項提醒適用於所有外部輪子，也適用於本報告自身的研究建議。

## 9. 交付自檢

- 原始來源可讀且未改寫：R1 102 檔、R2 314 檔、R3 65 檔、R4 117 檔、R5 82 檔，合計 680 檔，唯讀引用；本輪只寫本 lane 目錄兩檔。
- 本報告的用戶意圖短引（§2 #1–#12）只取 Prompt／討論原文；R1／R3 藍圖与 R5 原意／基座／PLP r2 的句段明確標為 `AUTHOR_DESIGN_NORM`，不冒充用戶原話。
- R4 工具限制與 AQT/Taleb/TW-ICT/XQ 的限制均保留 `DRIFTABLE_SUPPORT_ONLY／CONDITIONAL／NOT_RUN`；不宣任何 R4 來源已採納 SWOF/FHS 或 SQS-THC。
- 440、513、54、378、972 五層已分帳；18 個 HARD 已列，但不等於安裝清單；Phase 3 summary 只列 top 15 個 Requiredness 類別，原表實為 36 類，已補差額。
- 所有 `claims.json` 條目均以指定行號的連續原文短引驗證；claims 是 FACT／GAP 標記，其推論僅在報告正文的建議與三層分類中表達。
- 所有實際狀態保持：`NOT_INSTALLED／HOST_PENDING／OWNER_DECISION_PENDING／ORIGINAL_READER_UNBOUND／TEST_ENV_ONLY／FIN_ORDER=DENY`。本報告不主張任何安裝、Runtime、Production、Release、實盤或 Owner approval。
