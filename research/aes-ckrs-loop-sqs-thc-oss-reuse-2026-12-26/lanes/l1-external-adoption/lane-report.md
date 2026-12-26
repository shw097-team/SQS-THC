# Phase 4 `l1-external-adoption` lane report：外部成熟能力最大化導入與最薄自建 adoption survey

> **Lane**：`l1-external-adoption`｜**Worktree**：`research/_worktrees/wt-p4-u1`｜**Branch**：`phase4/l1-external-adoption`（base `8c8c448`）
>
> **研究基準日**：2026-12-26（Asia/Taipei）
>
> **Claim ceiling**：`SOURCE_BASED_DESIGN_ANALYSIS_ONLY_AND_LOCAL_STRUCTURAL_RECEIPTS`。本報告是研究／工程導入建議，不是 Owner 決策、Original Reader ACK、R16/R18、Host 實測、License clearance、Windows compatibility、Production 或 Live 授權。
>
> **金融／安全不變量**：`FIN_ORDER=DENY`；NoTrade、ABSTAIN、NoCandidate 是合法終態；Paper／GUI ACK／Backtest PnL 不是 Broker Fill；CI green、SBOM、簽章、覆蓋率、研究回測或本報告表列都不等於 R16/R18 或 Active 策略。
>
> **重要否定**：R3/R5 原文沒有 `AES`、`CKRS`、`PA-ASES` 字面；AES/CKRS 取代 SWOF/FHS 是 Phase 2/3 研究推論，不是原 Owner 歷史採納。SWOF/FHS 仍是未證、未實作基座，只能保留三 OFF（`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF`）仍可運作的核心邊界。

## 0. 執行摘要：關鍵 10 發現

1. **「外部最大化」不是 440 安裝，也不是 513 服務。** 來源的正確順序是 `原 Owner/BASE → Native → Qualified OSS → thin adapter → 有 Need/FitGap 的新套件 → 有量測證據才加服務`；440 表是設計施工矩陣，不能變成採購／下載清單【U1-C05、C06、C18、C20、C63】。
2. **最優先控面是 AES 1.0.0 + Native Codex，但只能作研究／工程控制與證據平面。** AES 的 GoalCard、PlanRevision、LaneMatrix、Grant、Lease、EffectAttempt、TRC、acceptance 與 CKRS 的 O0–O8、locator、evidence、challenge、report-audit 可大幅省去自造控制骨架；本地 receipts 全部 `TEST_ENV_ONLY`，loop audit 仍 `FAIL_CLOSED`，不是 R16/R18、HGK Issuer 或金融 Writer【U1-C07–C09】。
3. **通用工程層可直接吃成熟標準與工具。** Python 3.11、Git、JSON Schema 2020-12 可作 native baseline；Pydantic、pytest、Hypothesis、uv、OpenSpec、GitHub Spec Kit、GitHub Actions/lockfiles 只作 typed validation、test、dependency、spec view 或 CI evidence，不得取代原 PIPD Writer、Tester/Checker 或金融 Oracle。
4. **Spec 工具只值得 thin adapter，不值得移轉 SSOT。** OpenSpec 在 Phase 3 的 2026-12-26 fresh web 封存中已見 v2.4.2 public release；Spec Kit 在 R5 SST 作者候選為 v1.4.3。兩者最多承接 lossless draft／delta／template view；沒有 SourceSHA、OriginalID、Owner、NEG、Reader round-trip 就不合格，更不能建立第二 canonical PI/PD【U1-C11、C31、C32、C35、C50、C51、C56、C57】。
5. **本地資料層應重用 SQLite WAL/FTS5/BM25 與 DuckDB/Parquet/Arrow，但不外包 Rights/PIT 與資料正典。** FTS5 是首選精確檢索，向量／Graph 只在 Recall Need 單獨試點；DuckDB 的 daily OHLCV 不得冒充合法 intraday，格式升級要有 shadow dual-reader；SQLite/FTS5/financial SSOT 不可混為一談【U1-C12、C21–C23、C36、C48】。
6. **研究／實驗工具是最大誤升格風險。** MLflow、Qlib 同時有 ECP HARD 與 DOC17 `RESEARCH_ONLY` 衝突，維持 `HARD_SOURCE_FITGAP_HOLD`；DVC、vectorbt、NautilusTrader、skfolio、MAPIE、PyOD、pyextremes 只能作 reference/comparator；研究輸出只能是 Candidate，不可直接成 Active 策略、RiskAuthorization 或 Live 效果【U1-C15、C19、C28、C29、C67–C71】。
7. **Runtime／Scale 幾乎都不應進入單機預設。** Temporal、Restate 僅在量測瓶頸且原 Owner Need 成立時互斥試點；Kafka、Redis、Kubernetes 列 `DO_NOT_BUILD`（預設不建、不裝）；Docker/OCI 只作條件式封裝；不得建立第二 scheduler/queue/telemetry canonical【U1-C25、C29、C39、C40、C54】。
8. **供應鏈可借格式與證據，不可借發行權。** GitHub Actions lockfiles、Syft SBOM/SPDX、Sigstore/Cosign、SLSA/Artifact Attestations、Dependabot 作 release evidence chain；SBOM、簽章、CI green 不是 R18 Publisher、不是 Owner 核准、不是 runtime qualification；gh-aw 只允許 read-only triage，禁止 merge/release/擴權【U1-C46、C53、C58、C64】。
9. **Desktop／XQ 是嚴格邊界 adapter，而非新桌面主權。** Fabric FDA Router/Lease/7 slots 必須保留；`broker_live_submit` 永久 DENY；pywinauto/Windows UIA 只可在 FDA message-level 內條件式 backend；Hermes v0.23.1/v0.23.2 是 `HOST_PENDING` 的 optional UI adapter，不是已安裝控制面；Microsoft AutoGenesis 只列研究候選【U1-C24、C27、C44、C45、C47、C55、C59、C65、C66】。
10. **資料供應商必須先權利後能力。** TWSE/TPEx 可作官方規則／日曆來源，但仍要 immutable RuleSnapshot、as-of 與 rights scope；FinMind 僅歷史 PIT 候選；Shioaji 僅在獨立讀取合約、憑證／費用／權利與 ProviderOFF 都成立後作 read-only 資料候選，永不接下單路徑【U1-C60–C62】。

---

## 1. 範圍、方法、證據等級與 Web 查核

### 1.1 來源與使用方式

| 來源類別 | 實際引用 | 用途 | 不可用於 |
|---|---|---|---|
| Phase 3 全域 baseline | `R0_PHASE3:deliverables/GLOBAL_MASTER_TABLE.md`、`R0_PHASE3:ckrs/research-report.md`、`external_technology_integration.tsv`、`external_technology_registry_440.tsv`、`tools/external-tool-evidence-phase3.md` | 14 域／17 區／22 整合類別、claim ceiling、版本衝突與 fresh web 封存 | Owner 核准、已安裝、Host 合格、License 合格 |
| Phase 2／1 baseline | `R0_PHASE2:ckrs/research-report.md`、`tools/external-tool-evidence.md`、`replacement/sw-of-fhs-to-aes-upgrade-matrix.md`；Phase 1 報告 | AES/Native-Codex-first、FHS/SWOF 取代推論、fresh 與 R3-secondary 分離 | R3/R5 原文已採納 AES；第二金融 Writer |
| R3 原 corpus | `R3_ROOT:【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` | 17 區 wheel 優先序、440/513 設計施工矩陣、各工具 Requiredness／NEG／退出 | 440 安裝清單、技術合格證 |
| R5 原 corpus | `R5_ROOT:SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md`、`R5_ROOT:SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`、P0 設計升級原意需求 | 最新作者版本、HOST_PENDING、7 slots、三 OFF、Pin/License/Windows/ProviderOFF 規範 | 原 Reader 簽核、Host 已驗、production |
| 本研究 lane | 72 筆 claims，逐筆以檔案絕對路徑與原行號比對短引 | 可追溯採用建議與反證 | 新增 runtime 或法遵結論 |

### 1.2 候選狀態圖例

- `NI` = `NOT_INSTALLED`；`HOST_PENDING` = 無真 Windows Host binary／first API／Stop 證據；`L/H/P 未證` = license 原文／Host／Windows probe 未有本機 receipt（個別來源記 MIT 者只代表文件記載，不代表已通過來源權利或版本核對）。
- **所有 63 個候選一律預設未安裝、未 pin、未合格。** 即使表格寫 `DIRECT_ADOPT_NATIVE`，也只是建議的架構採用模式；未經原始 Owner/Consumer 命名 Need、版本／Tag／Commit／Binary SHA pin、License/ToS/Rights、Windows/Host probe、POS+NEG fixture、AES TRC/SBB FitGap、ProviderOFF 與 rollback 演練，不得升格 `installed/bound/verified/qualified`。
- `KIND`：`fresh_web` 僅指 2026-12-26 Phase 3 已封存的平台 `web_search` 結果；`source_doc` 表示官方專案／文件 URL 已由 R3/R5 或 Phase 2 evidence 具名；`phase_baseline` 表示由 Phase 1–3 選型／registry 推得，URL 為公開官方站但本輪未 fresh 抓取。

### 1.3 實際 Web 查核紀錄（不捏造回傳）

| 日期 | 呼叫者 | 查詢字串 | 平台回傳 | 本報告處理 |
|---|---|---|---|---|
| 2026-12-26 | 本 lane | `official GitHub releases OpenSpec Fission-AI v2.4.2 release date 2026`；`official GitHub releases NousResearch hermes-agent v0.23.2 license 2026`；`official GitHub releases github spec-kit v1.4.3 license` | 工具回傳無可讀摘要（replayed transcript 顯示 `result text ... is not available`），未取得可列示主題 | 列 `NOT_RETURNED_IN_REPLAY`；不新增本 lane fresh 宣稱，不把它寫成查到版本／License |
| 2026-12-26（封存） | Phase 3 `web_search` | Phase 3 的五查詢（OpenSpec；DuckDB/Parquet/SQLite WAL/FTS5；pytest/Hypothesis；MLflow；Temporal）只回前三組 | `W3-01` OpenSpec v2.4.2 released 2026-12-21；`W3-02` DuckDB 官方 Parquet、SQLite 官方 WAL/FTS5 文件；`W3-03` pytest/Hypothesis 官方文件；`W3-04/05` 未回傳 | 以 `R0_PHASE3:tools/external-tool-evidence-phase3.md:L15-L19` 封存；只支持公開文件／版本主題【U1-C10–C13】 |
| 2026-12-25（封存） | Phase 2 `web_search` | OpenSpec、Temporal、MLflow（三主題） | OpenSpec AI-native spec-driven tooling；Temporal durable workflow docs；MLflow experiment tracking/model registry docs | 以 `R0_PHASE2:tools/external-tool-evidence.md:L23-L25` 封存；不是本輪 fresh【U1-C67–C69】 |

**Web 覆蓋缺口**：Phase 3 自認 440 技術未逐項 web 查核【U1-C72】，本 lane 的平台重呼亦無可讀摘要；候選表所有非 fresh 的 URL／版本／License 都必須在下游 Tool Owner TRC 重新抓取、存 SHA 與原文片段，不得引用本表當 clearance。

### 1.4 決策判準：什麼叫「可大幅採用」，什麼只能「薄接」

本報告不按工具知名度排序，而是以六個問題決定採用深度。第一，**外部能力是否已成熟到可直接承接工作量**：例如 SQLite WAL 的交易與恢復、FTS5 的全文索引、JSON Schema 的結構驗證、Git 的版本與 worktree，這些能力若自造，通常只是在複製通用工程輪子。第二，**它離金融主權有多遠**：愈接近 FSDT、FiveClocks／PIT、Rights、R09／R00／R13／R16／R18，就愈只能作唯讀 adapter，不能讓工具反過來定義 truth。第三，**是否能 lossless 回退**：若移除工具後，原 Markdown／JSON／CSV／stdlib 路徑仍可完成合法 READ、DRAFT、Replay 或 NoTrade，才值得放入可選堆疊；若一移除就令核心失效，就是被工具綁架。第四，**介面是否薄且可驗**：最佳整合是只加一層 schema／receipt adapter，而不是新增 daemon、queue、資料庫或常駐服務。第五，**權利與證據是否可機器拒絕**：RightsEpoch、known_at、closed_bar、ProviderOFF、POS/NEG fixture 必須能形成明確 deny reason，不能靠人工記憶。第六，**是否真正節省自建與維護成本**：若外部套件帶來的依賴、授權、Windows ABI、安全面或升級風險大於其替代的自建程式，就應列 `REFERENCE_ONLY` 或 `DO_NOT_BUILD`，而不是為了「有採用 OSS」而裝。

依此判準，可大幅借用的主要是**通用且邊界遠**的 commodity：版本控制、schema 驗證、本地儲存／搜尋、列式分析、測試 runner、property testing、CI 證據、SBOM／簽章格式與 provenance 模型。只可薄接的是**會碰 canonical 文件、Owner 權限、研究流程或桌面效果**的工具：OpenSpec、Spec Kit、MLflow／Qlib、MCP、Hermes、XQ／FDA、資料供應商。不可外包的是**金融語義與治理權威**：FSDT、時間／PIT／市場規則、R09／R00／R13／R16／R18、HGK Issuer、Owner／Reader 核准與 Broker 世界事實。這個三分法會貫穿後面的 63 項候選、10 個整合藍圖與 14 個 domain 的最小自建表。

---

## 2. 候選外部方案清單（63 項）

> 讀表方式：每列都有（1）official name／version 或 unknown、（2）official source URL 與 KIND、（3）adoption mode、（4）可借用的 native capability／evidence／architecture、（5）剩下最薄 glue 與不可外包 boundary、（6）狀態／未證處。`URL` 是官方入口，不代表官方站內容已在本機讀取；沒有 URL 者明寫 `UNVERIFIED`，不臆造。

### 2.1 Control／Engineering（13 項）

這一區是本研究最值得「先吃 native、再談自造」的部分，但要分開兩層：AES/CKRS 與 Native Codex 是**研究／工程控制面**，不是金融產品核心；Git、Python、JSON Schema、pytest、Hypothesis 才是貼近通用工具鏈的 commodity。AES 1.0.0 的價值在於它已把 Goal／Plan／Lane／Grant／Lease／Effect／TRC 及研究 JIT 流程做成可重用的 receipt 語言，讓我方不必重新發明工作包、指派、權限、效果與驗收記錄；但正因為其 local receipts 只到 `TEST_ENV_ONLY`，整合時要把「AES 有 receipt」與「原 Owner／Checker 已接收」嚴格分帳。Codex 的價值是 bounded repo 工作，而不是模型自我授權；因此應由 AES Grant、WriteSet、worktree 與 repo readback 包住，而不是把 Codex 當第二個控制平面。OpenSpec 與 Spec Kit 的價值是需求視圖與模板，不是 PIPD Writer；pytest／Hypothesis 的價值是 POS/NEG 與 property 反例，不是獨立 R16。這一區採用得好的關鍵，是把它們當「可替換的執行與證據零件」，保留原治理權位。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-01 AES 1.0.0 + CKRS 0.7.0（AMBP 2026.12.23-r14；local study control） | 本地 `control/receipts`（無公開 OSS URL）／phase_baseline | `DIRECT_ADOPT_NATIVE`（僅研究／工程控制面） | GoalCard、PlanRevision、LaneMatrix、HostReceipt、ExecutionGrant、LaneLease、EffectAttempt、TRC、acceptance；CKRS brief/O0–O8/locator/evidence-verify/challenge/report-audit | 映射 OriginalID／WorkOrder／worktree／scope 到 receipt；補 local receipt adapter、stop/resume、fail-closed gate；不外推金融 Writer、HGK、R16/R18 | NI；local `TEST_ENV_ONLY`；loop audit `FAIL_CLOSED`；host 未證；待 Owner CR【U1-C07–C09】 |
| U1-02 Native Codex CLI/SDK（version unknown） | https://github.com/openai/codex ／phase_baseline | `ADOPT_THIN_ADAPTER` | 有界 repo 搜尋、最小 patch、測試、resume、diff | 以 AES Grant/LaneMatrix/WriteSet/worktree 包住 CLI/SDK；保存 preimage/postimage/test raw；無授權不得寫 repo | NI；L/H/P 未證；模型 provider≠executor；不宣 Host 已驗 |
| U1-03 Git（version unknown） | https://git-scm.com/ ／phase_baseline | `DIRECT_ADOPT_NATIVE` | Commit SHA、worktree、diff、branch、還原 | 每個 lane 用 disjoint worktree；讀回 HEAD/preimage/postimage；不得 push 未授權 ref | NI；L/H/P 未證；Git hash 不是 Owner／release 證明 |
| U1-04 GitHub（SaaS／version unknown） | https://github.com/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | PR review、CODEOWNERS、issue／commit readback、保護分支 | Least-privilege token、唯讀 readback receipts；作者／review bot 不得自行 merge 或擴權 | NI；L/H/P 未證；PR approval／CI 不是 R16/R18 |
| U1-05 GitHub Actions + Actions Lockfiles（GA 2026-10-28；source_doc） | https://docs.github.com/en/actions ／phase_baseline | `ADOPT_THIN_ADAPTER` | Deterministic CI、action SHA pin、依賴遞歸鎖定、artifact digest | 只作 CI evidence；local runner／network 限制、least privilege、TRC 對照 | NI；L/H/P 未證；CI green≠R16/R18；不容浮動 `checkout@v4` |
| U1-06 OpenSpec v2.4.2（fresh web；R3/R5 曾列 v2.0/v2.1.1） | https://github.com/Fission-AI/OpenSpec ／fresh_web（R0_PHASE3 W3-01） | `ADOPT_THIN_ADAPTER` | AI-native spec delta／skills／proposal view；可讀 changelog 與 release | 做 lossless draft／delta view；OriginalID、SourceSHA、Owner、NEG、Reader round-trip；ProviderOFF 回原 PIPD | NI；SST 源記 MIT，未核原文；Node/Host/P 未證；不是第二 canonical writer【U1-C11、C50、C56】 |
| U1-07 GitHub Spec Kit v1.4.3（R5 SST 作者候選） | https://github.com/github/spec-kit ／source_doc（SST L461） | `ADOPT_THIN_ADAPTER` | Spec／plan／task 設計模板、小需求拆解方法 | 只借模板與工作分解；不建第二 requirements DB／PIPD Writer；ProviderOFF 回原 PH Spec | NI；SST 記 MIT，未核原文；CLI/Host/P 未證【U1-C32、C51、C57】 |
| U1-08 pytest（version unknown） | https://docs.pytest.org/ ／fresh_web（W3-03） | `ADOPT_THIN_ADAPTER` | Fixture、參數化、測試發現、失敗分組 | 把 POS/NEG/EDGE/SEC fixture、CandidateHash、DatasetSHA、Oracle expected 包成 receipt；對接 AES TRC | NI；L/H/P 未證；pytest PASS≠獨立 R16／Oracle |
| U1-09 Hypothesis（version unknown） | https://hypothesis.readthedocs.io/ ／fresh_web（W3-03） | `CONDITIONAL_PILOT` | Property-based testing、automatic shrinking、最小反例 | 只為缺口建立 FSDT 性質、PIT/rights invariants、domain generators 與 pinned seed；保存最小反例 | NI；L/H/P 未證；不是 checker，不可自簽 |
| U1-10 Python 3.11（3.11.x；exact patch unknown） | https://docs.python.org/3.11/ ／phase_baseline | `DIRECT_ADOPT_NATIVE` | Stdlib、`sqlite3`、`unittest`、venv、穩定的 3.11 ABI 基線 | Pin patch／ABI、Windows wheelhouse、uv shadow lock；先跑既有 repo tests | NI；L/H/P 未證；不得任升 3.12 破壞 XQ／研究 ABI |
| U1-11 Pydantic（version unknown） | https://docs.pydantic.dev/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | Typed model、runtime validation、strict/coercion modes | Pydantic model ↔ JSON Schema 2020-12 轉換表、unknown field 拒絕、錯誤 receipt | NI；L/H/P 未證；只作 contract validation，不是金融語義 truth；ECP HARD 保留 |
| U1-12 JSON Schema 2020-12 | https://json-schema.org/draft/2020-12 ／phase_baseline | `DIRECT_ADOPT_NATIVE` | 宣告式 schema、`$id`／`$ref`、validator 生態、機器可讀契約 | Offset／`$id` 版本登錄、離線 schema bundle、round-trip 與 negative validation | NI；L/H/P 未證；schema 合格≠owner／semantic oracle |
| U1-13 uv（version unknown） | https://docs.astral.sh/uv/ ／phase_baseline | `CONDITIONAL_PILOT` | 快速 resolve、lockfile、隔離環境、wheel 安裝 | 先 shadow lock 與 hash 對照；pin Python 3.11、Windows wheels；保留 uv 不存在時原環境 | NI；L/H/P 未證；不漂移、不改 ABI、不把 lock 當 qualification |

### 2.2 Data／Storage（11 項）

資料層是最容易錯誤自造、也最容易錯誤升格的一層。錯自造是把 SQLite、全文索引、columnar query 或文件版本系統重寫一遍；錯升格是把「有資料庫」當「有資料權利與 PIT 正義」。本報告的判斷是：SQLite WAL、FTS5/BM25、Parquet、Arrow 應盡量當 native 能力使用，DuckDB 作本地高效分析與 Parquet reader，Polars／pandas／NumPy／SciPy 只在研究與 ETL 有量測價值時條件式使用；Great Expectations／Pandera 只幫助檢查資料，不代替 RightsEpoch、known_at、closed_bar 與市場規則。任何資料層元件都應接受同一組 dataset manifest、source hash、rights scope、as-of 與 ProviderOFF 約束；否則工具愈強，反而愈容易繞過金融邊界。尤其 DuckDB 的 daily 分析不能冒充合法盤中分鐘資料，格式升級也不能沒有 shadow 雙讀與回退路。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-14 SQLite WAL（SQLite 3.x unknown） | https://www.sqlite.org/wal.html ／fresh_web（W3-02） | `DIRECT_ADOPT_NATIVE` | 單機 ACID、WAL 並發、備份、增量寫入、嵌入式狀態 | Busy timeout、checkpoint／backup、Windows 並發 probe、schema migration；只作 local state，不建第二 queue | NI；WAL Windows contention 未證；L/H/P 未證；不是金融 SSOT |
| U1-15 SQLite FTS5 + BM25（built-in） | https://www.sqlite.org/fts5.html ／fresh_web（W3-02） | `DIRECT_ADOPT_NATIVE` | 精確全文索引、BM25、phrase／anchor、本地重建 | 以 file／line／SHA anchor 建 derived index；加 RightsEpoch 與物件 TTL 過濾、撤權 purge、file-first fallback | NI；L/H/P 未證；索引不是 truth；撤權 cache 命中即 DENY【U1-C12、C23、C48】 |
| U1-16 DuckDB（version unknown；來源提及 2.0 格式警戒） | https://duckdb.org/ ／fresh_web（W3-02） | `ADOPT_THIN_ADAPTER` | Embedded columnar SQL、Parquet scan、研究聚合、單機分析 | DatasetVersion／Rights／PIT 視圖、只讀 attach、snapshot hash、格式雙讀；維持老資料可讀 | NI；L/H/P 未證；daily≠intraday；格式升級需 shadow requalification【U1-C22】 |
| U1-17 Parquet（format version unknown） | https://parquet.apache.org/ ／source_doc | `DIRECT_ADOPT_NATIVE` | Immutable columnar file、predicate pushdown、成本低的分析封存 | Dataset manifest、SHA、schema evolution、RightsEpoch、PIT timestamp sidecar | NI；L/H/P 未證；格式不是 rights／truth；不預設唯一資料正典 |
| U1-18 Apache Arrow／PyArrow（version unknown） | https://arrow.apache.org/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | In-memory columnar interchange、zero-copy buffer、跨 pandas/DuckDB | 資料型別映射、dataset／chunk metadata、ownership／zero-copy 邊界 | NI；L/H/P 未證；記憶體格式不是儲存 truth |
| U1-19 Polars（version unknown） | https://docs.pola.rs/ ／phase_baseline | `CONDITIONAL_PILOT` | 研究期 columnar dataframe、lazy query、效能候選 | 只在 bench 有量測收益時替換；先與 pandas/Arrow 同 fixture 對照；不改 Method Oracle | NI；L/H/P 未證；研究輸出非 canonical |
| U1-20 pandas（version unknown） | https://pandas.pydata.org/ ／phase_baseline | `CONDITIONAL_PILOT` | 表格 ETL、時間序列、研究分析 | 固定 schema、dtype、UTC／Taipei 與 index 規則；不得隱含 look-ahead | NI；L/H/P 未證；非 PIT／rights oracle |
| U1-21 NumPy（version unknown） | https://numpy.org/ ／phase_baseline | `CONDITIONAL_PILOT` | 向量化數值、陣列、基礎統計 | Pinned version、deterministic seed、輸入 dataset hash；綁定研究 receipt | NI；L/H/P 未證；不得直接當交易決策 |
| U1-22 SciPy（version unknown） | https://scipy.org/ ／phase_baseline | `CONDITIONAL_PILOT` | 統計、最佳化、訊號與科學計算 | OOS／cost／capacity fixture、版本與 solver seed；輸出只當 Candidate evidence | NI；L/H/P 未證；不得取代 R09／Survival／Oracle |
| U1-23 Great Expectations（version unknown） | https://greatexpectations.io/ ／phase_baseline | `CONDITIONAL_PILOT` | 宣告式資料品質 expectation、資料文件、批次檢查概念 | 只映射到 DatasetValidationReceipt；先比既有 schema/unit test 是否更薄；不可另建資料真值 | NI；L/H/P 未證；不替代 PIT／Rights |
| U1-24 Pandera（version unknown） | https://pandera.readthedocs.io/ ／phase_baseline | `CONDITIONAL_PILOT` | Dataframe schema、column checks、null／dtype 驗證 | 與 JSON Schema／DatasetVersion 對映；只在 dataframe 路線具 Need 時 adapter | NI；L/H/P 未證；不是 canonical contract owner |

### 2.3 Experiment／Research（9 項）

研究／實驗層是「可借能力最多、可借權威最少」的區域。MLflow、Qlib、DVC、vectorbt、NautilusTrader 與統計／投資組合套件確實能省下實驗追蹤、資料版本、回測向量化、事件驅動模擬與尾部統計的工程；但它們的輸出本質上是研究候選，不是交易的風險授權、不是券商世界事實、也不是 Active 策略。尤其 MLflow／Qlib 在來源中同時存在 ECP HARD 與 DOC17 `RESEARCH_ONLY`，因此本報告不採「因為 HARD 所以先裝」或「作者喜歡所以降級」兩種極端，而是保留 `HARD_SOURCE_FITGAP_HOLD`。其餘套件多為 reference／comparator；若無同一凍結資料、同一時鐘、同 OOS／成本／capacity 比較，它們的數字不能進入 promotion。研究層的最小自建應集中在 TrialRegistry／FAR／AMSE 對照、實驗 receipt envelope、資料與權利邊界，而不是重造整個回測或 ML 平台。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-25 MLflow（version unknown） | https://mlflow.org/docs/latest/ ／phase_baseline（Phase 2 fresh 封存） | `CONDITIONAL_PILOT`（HOLD） | Run／param／metric／artifact tracking、model registry 概念、實驗比較 | 外部 run ID ↔ 原 TrialRegistry／FAR／AMSE；frozen DatasetSHA、RightsEpoch、OOS/cost；ProviderOFF 匯出 JSON | NI；L/H/P 未證；ECP HARD vs DOC17 RESEARCH_ONLY 衝突；非第二 Trial SSOT、不升 Active【U1-C15、C28、C69】 |
| U1-26 Qlib（version unknown） | https://github.com/microsoft/qlib ／phase_baseline | `CONDITIONAL_PILOT`（HOLD） | Quant data→model→backtest 研究管線、benchmark workflow 參考 | 僅離線 snapshot、MethodVariant／PIT 映射、同 OOS/cost 對照；不可碰 live | NI；L/H/P 未證；與 MLflow 同 HARD/RESEARCH 衝突；不建 Alpha OS |
| U1-27 DVC（version unknown） | https://dvc.org/ ／phase_baseline | `REFERENCE_ONLY` | Data／model version manifest、pipeline 內容可追 | 若 Git SHA+manifest 已足夠則不裝；只在資料版本缺口成立時做薄 manifest adapter | NI；L/H/P 未證；不取代資料 rights／PIT，不建第二儲存 |
| U1-28 vectorbt（version unknown） | https://vectorbt.dev/ ／phase_baseline | `REFERENCE_ONLY` | 向量化回測、參數 sweep 的研究 comparator | 同 Dataset／Clock／cost／OOS 才能比；輸出進 ResearchExperimentReceipt | NI；L/H/P 未證；不是 execution／risk engine |
| U1-29 NautilusTrader（version unknown） | https://nautilustrader.io/ ／phase_baseline | `REFERENCE_ONLY` | Event-driven backtest／order lifecycle 語義參考 | 離線研究比較；不接券商、不建第二世界事實 Writer／BoR | NI；L/H/P 未證；不是 FSDT／R13／執行 Kernel |
| U1-30 skfolio（version unknown） | https://github.com/skfolio/skfolio ／source_doc（Phase 2 R3-secondary） | `REFERENCE_ONLY` | Portfolio optimization、cross-validation、allocation 研究 | 研究 constraint／OOS 證據橋接；不可產生 RiskAuthorization | NI；L/H/P 未證；不取代 Portfolio Risk／R09【U1-C70】 |
| U1-31 MAPIE（version unknown） | https://mapie.readthedocs.io/en/stable/ ／source_doc（Phase 2 R3-secondary） | `REFERENCE_ONLY` | Conformal prediction、不確定性區間、coverage 評估 | OOS 校準、coverage 表、dataset split manifest 進研究 receipt | NI；L/H/P 未證；非 risk truth【U1-C70】 |
| U1-32 PyOD（version unknown） | https://github.com/yzhao062/pyod ／phase_baseline | `REFERENCE_ONLY` | Anomaly detection 演算法與 benchmark | Frozen data 上比較 precision/recall／false positive；不作自動交易訊號 | NI；L/H/P 未證；不得直通 Signal／OrderIntent |
| U1-33 pyextremes（version unknown） | https://github.com/georgebv/pyextremes ／phase_baseline | `REFERENCE_ONLY` | Extreme value／tail risk 統計研究 | 壓力／尾部研究附錄；提供 stress evidence，不改 survival veto | NI；L/H/P 未證；不取代 Taleb survival／R09 |

### 2.4 Knowledge／RAG（6 項）

知識層最容易因為「RAG 很熱」而膨脹成第二個資料平台。來源的實際順序很清楚：先本地 SQLite FTS5/BM25 精確檢索與 CKRS locator／evidence；Recall 不足才評估向量；GraphRAG／Neo4j 不作預設；SWNDF 是來源概念與知識／權利／記憶邊界，不是已可安裝的開源套件；QMD 在 baseline 只有名字，沒有足以證成能力的來源；W3C PROV 則可提供成熟的 entity／activity／agent 溯源詞彙，但仍只是 evidence schema，不是金融真相。這一區最值得自建的是 anchor、rights filter、epoch purge 與 replay manifest 的薄機制，而不是 embedding service、vector DB 或 graph database。任何檢索結果都應帶來源 SHA、行號、權利範圍與有效期限；撤權後仍命中就必須拒絕，不能以「模型已經記住」或「cache 還在」放行。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-34 SWNDF（source concept；version／implementation unknown） | `UNVERIFIED（R5 概念名，無公開 URL）`／source_doc | `MUST_SELF_KEEP`（概念／權威邊界；架構只作 donor） | 來源／PIT／RightsRevocation／TTL／DataLineage／4 Storage／3 Memory 的概念設計 | 僅以本地 FTS5/FTS-derived index、anchor、rights filter 承接最小可行概念；無 ABI 不稱已實作 | NI；無開源可安裝基座證據；Host/Reader 未綁；不得硬依賴 |
| U1-35 QMD（expansion／version unknown） | `UNVERIFIED（Phase 3 baseline 未給 URL）`／phase_baseline | `REFERENCE_ONLY` | Baseline 只記為 optional；沒有足以證成能力／架構的證據 | 不寫 adapter；先由原 Owner 補名稱、來源、Need 再評估 | NI；identity／license／Host 未證；不作候選安裝 |
| U1-36 pgvector（version unknown） | https://github.com/pgvector/pgvector ／phase_baseline | `REFERENCE_ONLY` | PostgreSQL 內 vector index／similarity search 參考 | 只有既有 PostgreSQL 且 Recall Need 成立時才評估，不新建 PostgreSQL／第二 DB；Rights purge 先行 | NI；L/H/P 未證；單機非預設；不可取代 FTS5 |
| U1-37 Qdrant（version unknown） | https://qdrant.tech/ ／phase_baseline | `CONDITIONAL_PILOT`（僅 Recall Need；否則 `DO_NOT_BUILD`） | Dedicated vector retrieval、filter、collection 管理概念 | 需先有 recall benchmark、source span、rights/lease filter、epoch purge、ProviderOFF | NI；L/H/P 未證；不預設獨立 service／知識 SSOT |
| U1-38 Neo4j／GraphRAG（version unknown） | https://neo4j.com/ 、https://github.com/microsoft/graphrag ／phase_baseline | `DO_NOT_BUILD`（預設） | Graph traversal／community summarization 架構只作 reference | 無 glue；不得建第二 Graph DB；只有原 Owner 明確 Recall Need + 資安/成本試點才再議 | NI；L/H/P 未證；非 truth；預設不作知識 runtime |
| U1-39 W3C PROV（PROV-O；version unknown） | https://www.w3.org/TR/prov-o/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | Entity／Activity／Agent／Derivation 溯源模型、可序列化 provenance 概念 | JSON receipt ↔ PROV 欄位投影、source SHA/line/role、evidence ledger 索引；不需 RDF Graph DB | NI；L/H/P 未證；provenance 不是 authority／truth；不作第二 Writer |

### 2.5 Runtime／Workflow（6 項）

執行期產品的預設是單人 Windows、單機、本地-first，因此 runtime 層的採用標準要比一般後端服務更嚴。Temporal／Restate 的耐久工作流與 idempotency 概念有價值，但只有在 Native Codex scheduler 與本地 ledger 被量測證明不足、且原 Owner 指名 Need 時，才允許互斥試點；任何時候都不能成為第二 scheduler／queue 或 Grant 來源。Kafka、Redis、Kubernetes 列為預設 `DO_NOT_BUILD`，不是因為它們不成熟，而是因為它們解決的是分散式吞吐／高可用／跨機編排問題，與現階段單機產品規模不相稱，且會帶來新的維運、授權、密鑰與失效模式。Docker／OCI 只在 Windows Host 可支援且量測有封裝收益時條件式使用，仍不得以 image digest 代替 SBOM、簽章或 Release 授權。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-40 Temporal（version unknown） | https://docs.temporal.io/ ／phase_baseline（Phase 2 fresh 封存） | `CONDITIONAL_PILOT`（預設不做） | Durable workflow、timer、retry／visibility 概念 | 僅單一 measured bottleneck + 原 Owner Need；與 Native Codex scheduler 互斥試點；receipt 對照 | NI；L/H/P 未證；不得建第二 scheduler／queue；單機非預設【U1-C29、C68】 |
| U1-41 Restate（version unknown） | https://restate.dev/ ／phase_baseline | `CONDITIONAL_PILOT`（預設不做） | Durable execution／idempotent service 概念 | 須先證明現有 harness NoFit；試點封閉、有限 scope、ProviderOFF；不取代 Grant/Lease | NI；L/H/P 未證；非第二 runtime／WriteSet 授權者 |
| U1-42 Kafka（version unknown） | https://kafka.apache.org/ ／phase_baseline | `DO_NOT_BUILD`（預設） | Event log／pub-sub／streaming 架構參考 | 無 glue；只有資料量與 SLA 真正超單機才另案評估 | NI；L/H/P 未證；單機不預設；非 event truth |
| U1-43 Redis（version unknown） | https://redis.io/ ／phase_baseline | `DO_NOT_BUILD`（預設） | Cache／streams／lock 模式參考 | 無 glue；先證 SQLite/file-first NoFit；不可作第二 queue／state truth | NI；L/H/P 未證；license／version 未證【U1-C40】 |
| U1-44 Docker／OCI（version unknown） | https://opencontainers.org/ ／phase_baseline | `CONDITIONAL_PILOT` | Image／layer digest、隔離封裝、可重現環境 | 只在 Windows Host 可支援且有量測 Need 時做封裝；image SHA、SBOM、no secret、ProviderOFF 回原 runner | NI；L/H/P 未證；非 production 保證；不預設重型 runtime |
| U1-45 Kubernetes（version unknown） | https://kubernetes.io/ ／phase_baseline | `DO_NOT_BUILD`（預設） | Orchestration／self-heal 架構參考 | 無 glue；不建 control plane；不在單機 Windows 導入 | NI；L/H/P 未證；與單人產品規模不符【U1-C40、C54】 |

### 2.6 Observability／Supply Chain（10 項）

可觀測性與供應鏈的價值是「讓證據可關聯、可驗證、可退出」，不是製造新的控制平面。OpenTelemetry 的 trace context 可把 Goal／Plan／Grant／EffectAttempt／TRC 串起來，但 local journal／incident 仍優先，OTel exporter 失效不能使金融核心停擺；Langfuse／Arize Phoenix 只作 LLM 觀測架構參考，真用前必須先過秘密、個資、broker credential、prompt 與 TTL 邊界。供應鏈工具（SBOM／SPDX、SLSA、Sigstore／Cosign、Syft、Dependabot、OpenSSF Scorecard、gh-aw）可提供物料清單、出處、簽章與更新提示，但這些都是「release evidence」的一部分，不是 Publisher、不是 Owner 核准、也不是 R16。尤其 gh-aw 只可作 read-only triage／review，任何自動 merge、發佈或權限提升都應視為越界。這一區的最小自建是 manifest／hash／receipt 對照器與 Gate，而不是再造一個 CI 或安全平台。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-46 OpenTelemetry（version unknown） | https://opentelemetry.io/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | Trace／metric／log correlation、context propagation、OTLP  exporter 生態 | Trace ID 映射到 AES EffectAttempt／TRC／journal；local file exporter、redaction、retention；先證明跨 consumer Need | NI；ECP HARD 原義務保留；L/H/P 未證；非第二 telemetry SSOT【U1-C25、C30】 |
| U1-47 Langfuse（version unknown） | https://langfuse.com/ ／phase_baseline | `REFERENCE_ONLY` | LLM trace／prompt eval／cost 觀察架構 | 只借 schema／observation 概念；真用前需去識別、secret 排除、TTL、ProviderOFF | NI；L/H/P 未證；不入預設；不是 SRE／evidence truth |
| U1-48 Arize Phoenix（version unknown） | https://phoenix.arize.com/ ／phase_baseline | `REFERENCE_ONLY` | LLM／model observability、eval traces | 僅研究；不得送 prompt／客戶／券商資料；需求成立才另案 | NI；L/H/P 未證；非預設 telemetry 平台 |
| U1-49 SBOM／SPDX（spec version unknown） | https://spdx.dev/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | SBOM 資料格式、元件／版本／license 表達 | 每次 release／candidate 產生 SBOM；與 TRC manifest、artifact SHA 綁定 | NI；L/H/P 未證；SBOM≠R18／license clearance；不得自動發行【U1-C53】 |
| U1-50 SLSA／Artifact Attestations（level／version unknown） | https://slsa.dev/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | Provenance／build integrity／attestation 模型 | 保存 build platform、source commit、builder identity、digest 到 receipt；與 Owner／R18 gate 分離 | NI；L/H/P 未證；attestation 不是 release approval |
| U1-51 Sigstore／Cosign（version unknown） | https://www.sigstore.dev/ ／phase_baseline | `CONDITIONAL_PILOT` | Keyless signing／verification、digest 綁定 | 只在 Release Owner 指派的範圍簽；簽章政策、identity／OIDC、離線驗證與金鑰退出 | NI；L/H/P 未證；簽章≠R18 Publisher；不得自動信任 |
| U1-52 OpenSSF（Scorecard／guides；version unknown） | https://openssf.org/ ／phase_baseline | `REFERENCE_ONLY` | Security baseline、Scorecard 檢查、開源風險實務 | 如已有 repo 才產生唯讀報告；不因分數准入／退場；無自動修補 | NI；L/H/P 未證；分數不是 qualification |
| U1-53 Dependabot（GitHub feature；version unknown） | https://docs.github.com/en/code-security/dependabot ／phase_baseline | `CONDITIONAL_PILOT` | Dependency graph alerts、更新 PR、版本安全通知 | 只建 PR、不自動 merge；每 PR 需 pin／tests／Owner 核准；token least privilege | NI；L/H/P 未證；不取代 uv/Git 政策 |
| U1-54 Syft（version unknown） | https://github.com/anchore/syft ／phase_baseline | `CONDITIONAL_PILOT` | 檔案系統／image SBOM 生成 | 限定 repo／artifact scope；輸出 SPDX/CycloneDX + hash；供應鏈 receipt | NI；L/H/P 未證；SBOM 不證明無 CVE／合格 |
| U1-55 gh-aw（GitHub Agentic Workflows GA；source_doc） | https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available/ ／source_doc | `CONDITIONAL_PILOT`（只讀 triage） | Read-only issue／CI／PR triage、摘要建議 | Read-only token、allowlist、無 merge／grant／release／repo write；不可在 critical path | NI；L/H/P 未證；R5 明禁自行 merge／擴權；不是 AgentOS |

### 2.7 Host／UI／Desktop／XQ（5 項）

桌面層的採用原則不是「哪個 UI 漂亮」，而是「哪個元件可以放在既有 FDA／XQ 邊界之後」。Hermes 的 Desktop／Chat／Profiles／Kanban／Delegation 對單人操作與新手 UX 有吸引力，但來源版本從 v0.23.1 到 v0.23.2 仍在漂移，且 Windows binary、LICENSE、first API、Stop 均未在真 Host 觀測；所以只能作 optional UI adapter，不能成為控制面或第二 AgentOS。XQ／XScript 是 XQ 專有 SKU／Build 的條件式能力，必須逐槽取得 exact Build／SKU／Session／Lease，且 `broker_live_submit` 永久 DENY。唯一 Fabric FDA 與 7 slots 是必須自守的 brownfield 邊界；pywinauto／UIA 只可在 FDA 允許的 message-level 內作 backend，不能變成一般桌面自動化框架，也不能用 screenshot、cursor click 或 GUI ACK 取代 Broker Fact。Microsoft AutoGenesis 只保留研究觀察，不給予任何 FDA 或零滑鼠例外。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-56 Hermes Agent v0.23.1／v0.23.2 target（作者漂移） | https://github.com/NousResearch/hermes-agent/releases ／source_doc（SST L459） | `CONDITIONAL_PILOT`（optional UI adapter） | Desktop／Chat／Profiles／Kanban／Delegation／Skills／Plugin SDK；新手可及性 surface | Probe exact tag／Windows binary SHA／Profile／first API／Stop；做 lossless read-only UI adapter；OFF 回 Native Codex＋報告 | NI；`HOST_PENDING`；LICENSE待實機；v0.23.1↔0.23.2 未決；不得第二 AgentOS【U1-C27、C47、C55】 |
| U1-57 XQ／XScript（Build／SKU unknown；proprietary） | https://xq.com.tw/announce/ ／source_doc（Phase 2 R3-secondary） | `CONDITIONAL_PILOT`（逐槽 FDA 資格） | 桌面觀察、Radar／Signal、XScript compile、backtest、模擬／Paper 證據 | Exact Build／SKU／Session／Lease／ActionClass；部署於原 FDA 槽；GUI 只作 read-only；ProviderOFF 回 read-only 報告 | NI；license／rights／Build／Windows 未證；`broker_live_submit` DENY【U1-C45、C65、C66】 |
| U1-58 Fabric FDA Router／Lease／Capability Matrix／7 slots（Brownfield；version unknown） | `UNVERIFIED（內部 Brownfield，無公開 URL）`／source_doc（R5 P0 L297-L316） | `MUST_SELF_KEEP` | 唯一桌面效果 Router、lease、window/build 邊界與 7 slots：`watch_ui`、`radar_signal`、`xs_compile`、`xs_backtest`、`at_simulated_order`、`broker_external_event_read`、`broker_live_submit` | 只做對 AES／CKRS receipt 的薄讀寫接口；R13 外部事實另 Reader；ProviderOFF 每槽可停；keep live DENY | NI；本機未 probe；local historical `LOCAL/PAPER/NO-LIVE-WRITE`；不得被 Hermes／pywinauto 取代【U1-C24、C44、C45、C66】 |
| U1-59 pywinauto／Windows UI Automation（version unknown） | https://github.com/pywinauto/pywinauto 、https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32 ／phase_baseline | `CONDITIONAL_PILOT` | UIA tree reading、window identity、message-level observation／限定操作 | 只可在 FDA 允許的 slot、window allowlist、message-level／zero-mouse、lease 未過期時用；記錄 raw digest／negative | NI；L/H/P 未證；不得 cursor click／foreign window／一般桌面自動化【U1-C24】 |
| U1-60 Microsoft AutoGenesis（version unknown） | `UNVERIFIED（SST 未錄官方 URL）`／source_doc（SST L509） | `REFERENCE_ONLY` | GUI agent／desktop automation backend 研究概念 | 無 production glue；不得繞 FDA lease／zero-mouse；先補官方來源、license、probe | NI；身份／版本／L/H/P 未證；不是 FDA approval【U1-C59】 |

### 2.8 Taiwan Data Providers（3 項）

資料供應商層的決策順序必須是「權利→用途→時鐘→技術」。TWSE／TPEx 的官方規則與日曆可以作 RuleSnapshot 的來源，但官方規則公開不等於行情資料可任意再散布；仍要保留 source URL、retrieved_at、as-of、effective date、SHA、Terms／Rights 與 retention。FinMind 可作為歷史 PIT 資料候選，但不能自動當成 streaming 或即時授權；Shioaji 可作券商端歷史／行情讀取候選，但即使 API 含下單方法，本藍圖也只設計讀路徑，憑證、費用、合約、allowed use 與撤權未證前不得連線。三者的共同 thin glue 是 provider-off snapshot／cache、rights metadata、known_at、rate-limit、錯誤與撤回流程；共同紅線是不得繞過 Rights、不得由 supplier SDK 直接寫 FSDT／BoR、不得把讀取成功當成資料可再散布或可交易。

| ID／候選版本 | 官方 URL／KIND | 模式 | 可借用 native capability／evidence／architecture | 最小 thin glue／不可外包 boundary | 狀態／未證 |
|---|---|---|---|---|---|
| U1-61 TWSE／TPEx 官方市場規則／日曆（as-of source） | https://www.twse.com.tw/zh/ 、https://www.tpex.org.tw/ ／phase_baseline | `ADOPT_THIN_ADAPTER` | 官方交易規則、日曆、公告、effective-dated market facts 候選 | 建 immutable RuleSnapshot：source URL、retrieved_at、as-of、effective dates、SHA、RightsScope；不得以 current rule 改寫過去 | NI；站點 ToS／資料權利／retention 未證；官方規則≠行情再散布授權 |
| U1-62 FinMind（version unknown） | https://finmindtrade.com/ ／source_doc（SST L512） | `CONDITIONAL_PILOT`（僅歷史 PIT） | 台股歷史資料 API／dataset 候選、量價／基本面研究輸入 | Dataset／schema／rights／rate-limit adapter；ProviderOFF 用本地 snapshot；known_at／original publication time | NI；L/H/P／rights 未證；不等於 streaming／即時；非 canonical truth【U1-C61】 |
| U1-63 Shioaji（version unknown；券商 API） | https://sinotrade.github.io/ ／source_doc（SST L511） | `CONDITIONAL_PILOT`（只讀資料；永不接交易） | 台股行情／歷史或訂閱資料的券商端讀取候選 | 憑證隔離、獨立 historical vs live-read contract、as-of、rate-limit、ProviderOFF；排除 order endpoints；只保存 read receipt | NI；credentials／fee／rights／streaming 未證；`CONDITIONAL_RIGHTS`；`FIN_ORDER_DENY_ALWAYS`【U1-C60、C62】 |

---

## 3. 實際整合方案（Integration Blueprints，10 個）

> 所有藍圖的共同原則：外部元件是可替換的「能力供應者」，不是新 Owner、新 Kernel、新 canonical DB 或新 scheduler。每個藍圖都要有 ProviderOFF／rollback 與 negative fixture；本節是工程導入提案，不是已施工證明。

### IB-01 AES 1.0.0 + Native Codex 有界工程控制

- **Native capability 借用**：AES GoalCard／PlanRevision／LaneMatrix／Grant／Lease／EffectAttempt／TRC／acceptance；Native Codex 的 repo 搜尋、最小 patch、測試與 resume。
- **整合 interface**：OriginalID／WorkOrder 參照 → AES GoalCard；lane → disjoint worktree；Grant → `WriteSet`、scope、expiry；Codex CLI event／diff → `EffectAttempt`；preimage／postimage／test raw → TRC receipt。
- **需要自建的最小 glue**：一個無狀態 policy adapter（把原 Owner 的 scope 轉成 AES Grant；缺 SourceSHA／Owner／WriteSet 即拒）、receipt envelope、worktree（worktree path + SHA）讀回、stop／resume／ProviderOFF 指令、deny log。不得自行重寫 scheduler／queue。
- **不可外包 boundary**：金融決策與 Writer、R09/R00/R13、R16/R18、HGK Issuer、Owner 批准、Production 發行；AES local receipt 不是 host attestation。
- **對應 domain**：D-01、D-05、D-10、D-11、D-13、D-14。
**驗收與退場**：無 Grant／stale plan／越 WriteSet／缺 preimage 均 `DENY`；Codex 不可用時只保留 read-only draft；AES 1.0.0 只 local `TEST_ENV_ONLY`，Owner CR 前不稱正式控制面【U1-C04、C07–C09、C27、C34】。

### IB-02 Local-first 資料層：SQLite WAL/FTS5 + DuckDB/Parquet/Arrow

- **Native capability 借用**：SQLite ACID／WAL 與本地狀態；FTS5/BM25 精確檢索；DuckDB/Parquet/Arrow embedded analytics 與 columnar interchange。
- **整合 interface**：`DatasetVersion`、`RightsEpoch`、`source_sha256`、`known_at`、`first_available_at`、`decision_as_of`、`closed_bar_flag`；FTS record 含 `file`、`line`、`sha`、`rights_scope`；DuckDB query view 只接受已綁 rights 的 snapshot。
- **需要自建的最小 glue**：dataset manifest／immutable snapshot、PIT + Rights query guard、FTS index builder／rebuilder、撤權 purge hook、DuckDB 舊格式雙讀或 file-first fallback、ProviderOFF 時 CSV／JSON fallback。
- **不可外包 boundary**：`src/kernel/fsdt`、時間與市場規則／PIT、資料 rights／retention、金融 SSOT；不得把 daily OHLCV 升成合法 intraday，不得預設升 DuckDB 2.0 格式，不得建第二 queue。
- **對應 domain**：D-02、D-03、D-08、D-09、D-11。

**驗收／退場**：future timestamp、known_at 超 decision_as_of、未閉棒、daily→intraday 冒充、撤權 source 仍命中，全部 FAIL；FTS5 壞掉走 file-first；DuckDB 壞掉走原始 Parquet／CSV 只讀【U1-C12、C21–C23、C36、C48】。

### IB-03 Typed contract + lossless spec view：JSON Schema 2020-12／Pydantic + OpenSpec／Spec Kit

- **Native capability 借用**：JSON Schema 2020-12 的 `$id`／`$ref` 與結構驗證；Pydantic 的 typed runtime validation；OpenSpec 的 delta／proposal view；Spec Kit 的 spec／plan／task 模板。
- **整合 interface**：OriginalID、SourceSHA、line span、Owner、Requiredness、NEG、Consumer、Reader 欄位必填；外部 view 只能拿到經授權的 canonical slice；round-trip 檢查原文 child／負例是否保留。
- **需要自建的最小 glue**：Bidirectional view adapter（canonical slice → view → canonical diff）、schema registry 與離線 bundle、unknown field／schema drift 拒絕器、SourceSHA／span 對照 receipt、template allowlist。
- **不可外包 boundary**：SBL/PIPD canonical Writer、金融契約語義、Owner／Reader 簽核；Spec 工具不能新增 canonical PI/PD／requirements DB；OpenSpec/Spec Kit 不得自動升格【U1-C11、C31、C32、C35、C50、C51、C56、C57】。
- **對應 domain**：D-01、D-02、D-05、D-09、D-11、D-14。

**驗收／退場**：lost SourceSHA、lost NEG、重複 Writer、round-trip 差異即 `HOLD`；Node／CLI／Host 未 pin 不裝；ProviderOFF 回原 PIPD markdown／JSON。

### IB-04 Test／Property／Oracle fixtures：unittest／pytest／Hypothesis + AES TRC

- **Native capability 借用**：Python stdlib `unittest`；pytest discovery／fixtures；Hypothesis property tests、seed 與 shrinking。
- **整合 interface**：`fixture_id`、`case_id`、`CandidateHash`、`DatasetSHA`、`MethodVariant`、`POS/NEG/EDGE/SEC`、`expected_oracle`、`run_id`、`exit_code`、`minimal_counterexample`；接上 AES Acceptance／TRC receipt。
- **需要自建的最小 glue**：以 FSDT 約束產生 property invariants、PIT/rules/rights generator（只用合成或已清權 fixtures）、pytest marker／fixture 包裝、候選 hash 與 oracle receipt 對照；pytest/Hypothesis 不存在時仍跑 unittest baseline。
- **不可外包 boundary**：R16/R18 Independent Checker／Publisher、True Method Oracle、R09／RiskAuthorization；Maker test、CI green、property pass 都不是獨立驗收。
- **對應 domain**：D-02、D-05、D-07、D-08、D-11、D-13。

**驗收／退場**：POS 與 NEG 必須在同一 CandidateHash 有 raw；self-attested、hash mismatch、沒有 negative example 即拒；Hypothesis shrink 反例必須進 evidence，不吞掉；ProviderOFF 回到 stdlib unittest【U1-C13、C49】。

### IB-05 Observability：OpenTelemetry local trace + AES receipts／TRC

- **Native capability 借用**：OpenTelemetry trace／metric／log context propagation、span attribute、OTLP 或 file exporter。
- **整合 interface**：`trace_id/span_id` 掛到 Goal／PlanRevision／DispatchTicket／Grant／Lease／EffectAttempt／TRC receipt；source SHA／dataset SHA／policy epoch／redaction class 作為 attribute；不傳 secrets／broker creds／未授權 prompt。
- **需要自建的最小 glue**：local file exporter／rotating store、receipt ↔ span join、redaction／sampling policy、ProviderOFF 關閉 exporter 後本地 journal 仍運作、trace retention 與刪除。
- **不可外包 boundary**：原 SRE Journal／Incident／LastGood、UNKNOWN reconcile、evidence truth、R16/R18；不得建第二 telemetry canonical，也不得把 metrics/log 當 validated state。
- **對應 domain**：D-05、D-11、D-13、D-14。

**驗收／退場**：刪 OTel exporter、external collector down 不影響合法 READ/DRAFT／本地審計；HARD 義務保留，不以 Prometheus/Grafana 全套取代 local-first；UNKNOWN 仍先原 Reader reconcile【U1-C25、C30、C39】。

### IB-06 條件式研究 lineage：MLflow／Qlib／DVC（HOLD gate）

- **Native capability 借用**：MLflow run／param／metric／artifact／model registry；Qlib 研究資料→模型→回測流程；DVC data／model version manifest。
- **整合 interface**：原 `TrialRegistry/TrialID`、`ResearchQuestion`、`Hypothesis`、frozen `DatasetSHA`、`RightsEpoch`、`MethodVariant`、split／OOS／cost／capacity、外部 `run_id`、artifact hash、parent run。
- **需要自建的最小 glue**：external run ↔ 原 Trial／FAR／AMSE crosswalk；離線 artifact mirror／SHA；授權資料邊界；ProviderOFF export JSON；把每個實驗輸出包成 Candidate evidence；研究 promotion gate。
- **不可外包 boundary**：原 Trial／FAR／AMSE／MS-CEP 語義、獨立驗證、R09／RiskAuthorization、Active 策略與 Live；MLflow/Qlib 的 ECP HARD 與 DOC17 `RESEARCH_ONLY` 衝突未解前只能 HOLD。
- **對應 domain**：D-02、D-06、D-08、D-11、D-13、D-14。

**驗收／退場**：in-sample、single Sharpe、缺 OOS／cost／capacity、未授權資料、未核准 model promotion 全部拒；MLflow/Qlib 不得因本表而安裝；DVC 無明顯 gap 時 `NO_INSTALL`【U1-C15、C19、C28、C29、C69–C71】。

### IB-07 Supply-chain CI：GitHub Actions + lockfiles + Syft + Cosign/Sigstore + SLSA/Attestations

- **Native capability 借用**：GitHub Actions pinned workflow／lockfiles、artifact digest；Syft 產生 SBOM；Cosign／Sigstore 簽章／驗簽；SLSA／Artifact Attestations provenance；Dependabot 更新 PR。
- **整合 interface**：`commit_sha`、`workflow_sha`、`action_lock_hash`、SBOM `$id`、artifact SHA、builder identity、attestation／signature bundle、TRC manifest、verification receipt；所有欄位可逆連到 source／release candidate。
- **需要自建的最小 glue**：release candidate manifest、least-privilege workflow、hash／SBOM／signature 檢查器、TRC 绑定、離線／本地驗證 receipt、ProviderOFF（無 CI 時只保留本地 checksum／測試 raw）；Dependabot PR 只建不自動合併。
- **不可外包 boundary**：R18 Publisher、Owner Release 核准、R16 Checker、法律／License 判定；SBOM、簽章、SLSA level、CI green 不能單獨開 release selector。
- **對應 domain**：D-01、D-11、D-13、D-14。

**驗收／退場**：缺 signature／attestation、SBOM hash mismatch、GPL／license 未核、workflow 未 pin、agent 自行 merge／grant 全部拒；CI 不可用時退回只讀 local verification，不能宣已發行【U1-C53、C58、C64】。

### IB-08 Fabric FDA／XQ 7 slots 邊界 adapter

- **Native capability 借用**：Fabric FDA Router／Lease／Capability Matrix＋7 效果槽；XQ/XScript 的 read／compile／backtest／simulated order 觀察；pywinauto/Windows UIA message-level backend（條件式）。
- **整合 interface**：`slot`、`build`、`sku`、`session_id`、`lease_id`、`window_id`、`action_class`、`captured_at`、`raw_sha256`、`ui_fingerprint`、`rights_epoch`；7 slots：`watch_ui`、`radar_signal`、`xs_compile`、`xs_backtest`、`at_simulated_order`、`broker_external_event_read`、`broker_live_submit`。
- **需要自建的最小 glue**：唯一 FDA boundary wrapper（exact Build/SKU/Lease 檢查、window allowlist、zero-mouse、lease expiry、redaction、raw digest、per-slot ProviderOFF、negative fake-window／expired-lease 測試）；把觀察轉成 read-only receipt 傳給 AES/CKRS，不能傳成金融效果。
- **不可外包 boundary**：R13 Broker Book of Record、BrokerFill、Live submit、金融 Writer、R09／R00；GUI ACK、screenshot、Paper／Backtest fill 都不是 Broker Fact；`broker_live_submit` 永久 DENY。
- **對應 domain**：D-03、D-07、D-11、D-12、D-13、D-14。

**驗收／退場**：無 exact Build／SKU／Lease、UI 只顯示但無 raw、foreign window、cursor click、模擬（SIMULATED）結果被當 Broker Fill 全部 STOP；FDA 不可用即 refuse，不能繞回一般桌面控制【U1-C24、C44、C45、C65、C66】。

### IB-09 MCP／typed tool adapter + AES Grant／WriteSet

- **Native capability 借用**：MCP 標準工具 schema 與呼叫介面（只借 bounded protocol；官方 SDK／transport 版本待原 Tool Owner pin）；工具輸入／輸出 JSON Schema 驗證。
- **整合 interface**：`ProviderBinding`、`tool_id`、schema hash、allowlist、timeout、TTL、consumer、scope、AES ExecutionGrant、Lease、WriteSet；before／after schema validation 與 result SHA。
- **需要自建的最小 glue**：allowlist registry、schema validator、token／TTL／audience 驗證、filesystem／network sandbox 邊界、invocation receipt、schema drift 拒絕、工具不可用 ProviderOFF fallback；無 tool 時流程仍可跑本地 read-only。
- **不可外包 boundary**：工具發現不是 Grant；不得讓 MCP tool 直接取得 Owner、金融 Writer、R09、Broker、Release 或跨 scope 權限；不得建立第二 AgentOS／queue；secret 不進 prompt／log。
- **對應 domain**：D-10、D-11、D-13、D-14。

**驗收／退場**：unknown tool／schema drift／expired token／audience mismatch／outside WriteSet 全部 DENY；MCP 消失不得使 SQS core 失效；R5 的 `ToolFound=Grant` 負例與 `ProviderOFF` 必須有測試【U1-C52】。

### IB-10 Provenance／Knowledge evidence：W3C PROV + CKRS + SQLite FTS5

- **Native capability 借用**：W3C PROV Entity／Activity／Agent／Derivation；CKRS brief／O0–O8／搜尋／evidence-verify／challenge／report-audit／manifest；SQLite FTS5/BM25 精確 lexical retrieval。
- **整合 interface**：source file、SHA、line-span、OriginalID、claim ID、generation、domain、confidence、rights epoch、receipt；PROV JSON 只是可選投影，不作為新的 truth store；FTS rows 帶 anchor、source hash 與撤權欄位。
- **需要自建的最小 glue**：CKRS evidence ledger ↔ FTS5 index builder；line anchor parser；rights filter／revocation purge；citation bundle／replay packet；provenance serializer；report manifest 關聯；撤回後 rebuild。
- **不可外包 boundary**：原 FS knowledge kernel／Rights Policy、金融 Writer、R16/R18；向量／Graph 只是 recall 候選，不是 truth；RAG output、CKRS coverage、W3C PROV graph 都不能取代原文／Owner。
- **對應 domain**：D-03、D-05、D-08、D-09、D-13、D-14。

**驗收／退場**：broad locator、citation 無 span、revoked source 仍被檢索、PROV 無 source receipt、index 被當 truth，全部 HOLD／DENY；FTS5 失效退回 file-first grep；Qdrant／Neo4j 不在預設路徑【U1-C23、C37、C48】。

### 3.1 十個藍圖的共同膠水、依賴順序與互斥關係

這十個藍圖不應被實作成十個小型平台，而應共用少量「薄膠水」：第一是 **receipt envelope**，統一帶 Goal／Plan／Lane／Grant／Lease／Effect／TRC 與 CKRS claim／evidence 的關聯鍵、時間、actor／role、scope、source SHA、dataset SHA、policy epoch 與 ProviderOFF 狀態。第二是 **deny reason 詞彙表**，例如 `SOURCE_SHA_MISSING`、`RIGHTS_UNKNOWN`、`PIT_FUTURE`、`CLOSED_BAR_REQUIRED`、`WRITESET_ESCAPE`、`SCHEMA_DRIFT`、`HOST_PENDING`、`TOOL_FOUND_NOT_GRANT`、`SBOM_NOT_PUBLISHER`、`LIVE_SUBMIT_DENY`；沒有統一詞彙，測試結果就無法跨工具比較，也無法累積成可重播證據。第三是 **external capability registry**，記錄每個外部元件的 OriginalID 對應、版本 pin、license 狀態、Windows／Host probe 狀態、consumer、第一大失敗與退出路徑。第四是 **fixture／golden 管理**，所有 POS、NEG、EDGE、SEC 都要綁 CandidateHash 與 DatasetSHA，不能因換了 pytest、Hypothesis、MLflow 或 OTel 就重新定義預期。第五是 **ProviderOFF 開關與回退矩陣**，每個開關要對應「off 後哪條本地路徑仍可完成哪個 FUO」，而不只是停用一個 service。

依賴順序上，IB-01（AES＋Native Codex 控制）與 IB-09（MCP typed adapter）屬同一層：前者管有界工作與寫入授權，後者管外部工具如何被授權、驗 schema、計時、記錄與退出；兩者都不得自成第二 AgentOS。IB-02（SQLite／DuckDB 資料層）與 IB-10（FTS5／CKRS／PROV 證據層）應共用同一個 dataset manifest 與 source registry，否則會出現資料層說合法、證據層卻找不到 rights 或 span 的斷裂。IB-03（Schema／Spec view）與 IB-04（測試／property fixtures）屬契約與驗證層，應共用 JSON Schema `$id`／版本與 negative fixture；若 Pydantic model、JSON Schema、OpenSpec view 三者欄位不一致，就應停在 `DESIGN_GAP`，不得用「大概相同」放行。IB-05（OTel local trace）只讀其他藍圖的 receipt 並產生關聯，不應反過來決定交易或控制狀態。IB-06（研究 lineage）、IB-07（供應鏈 CI）、IB-08（FDA／XQ 邊界）則是三個條件式垂直 adapter，各自有獨立 ProviderOFF；其中 IB-06 前提是 MLflow／Qlib 的 HARD 衝突先由原 Owner 解決，IB-07 只能產生 release evidence 而不能發行，IB-08 任何時候都維持 `broker_live_submit=DENY`。

互斥關係也要明確。Native Codex scheduler 與 Temporal／Restate 不可同時作為工作要求真源；若真要試點 Temporal／Restate，只能對單一非金融、可重播、可退出的工作流做 shadow，且必須把同一工作包在 Native Codex 路徑重跑比較，不能兩個 scheduler 同時寫同一 WriteSet。FTS5／CKRS exact-lexical 與 Qdrant／pgvector／Neo4j 不能同時承擔預設檢索；向量／圖只能在 Recall 缺口試驗中接收同一份已授權 snapshot，並以同一 query set 對照 FTS5，若沒有可量測召回提升或帶來 rights／purge 風險，就回 FTS5。XQ／FDA 的 UIA backend 與一般桌面自動化也不可並存：所有 UI 觀察都必須穿過 FDA 的 Build／SKU／Lease／window allowlist，否則就是繞過唯一桌面效果邊界。總之，藍圖的價值在於把外部能力放在**可拒絕、可替換、可回退的位置**；如果整合後反而形成多個真源、多個 scheduler、多個資料庫或無邊界的自動化，就不是 adoption，而是把外部技術負債引入核心。

---

## 4. 逐域重造輪子風險與最小自建建議（D-01–D-14）

> **共同升格閘門（全列適用）**：任何外部元件要從 `candidate` 升到 `installed/qualified`，必須同時具有（a）Original Owner 指定的 Need／scope；（b）original namespace+ID 與 SourceSHA／需求原子；（c）可重現的 exact version／tag／commit／binary SHA；（d）license 原文 SHA、ToS／rights、CVE／SBOM 適用證據；（e）Windows／Host／ABI probe 與 first invocation raw；（f）POS+NEG fixture 與原 Reader／Checker 接收；（g）consumer ACK、ProviderOFF、退出演練與 rollback。任一缺即 `HOLD/NEEDS_BIND`，不得用作者文件、web 命中、stars、CI 或表列順序補空。以下「應優先採用」仍是研究建議，不是已安裝【U1-C14、C46、C58、C64、C71】。

| Domain | 不要自建什麼（反模式） | 應優先採用之外部元件／能力 | 剩下的最小 thin self-build | 邊界／ProviderOFF／rollback／負例 |
|---|---|---|---|---|
| **D-01 Product／Identity／Authority／Control Plane** | 不自造第二 Product Root、第二 OwnerMap、第二 AgentOS／閉環控制、商業版專用 receipt 系統；不用報告當授權 | AES 1.0.0 的研究／工程控制 artifacts；Native Codex bounded worker；Git worktree；GitHub readback；CKRS 交付 manifest | ProductRoot／OwnerMap／ClaimCeiling／GateRegistry 的最小本體映射；把原 Owner scope 轉成 AES Goal／Plan／LaneMatrix／Grant；BL／PH 狀態枚舉與 deny reason | 權威仍歸原 Owner／HGK／R16/R18；缺 Grant／stale plan／越 WriteSet 即拒；ProviderOFF 回原檔／唯讀 draft；AES 只 local receipt【U1-C07–C09】 |
| **D-02 FSDT Financial Contract Kernel** | 不重造第二金融 Kernel、通用 event-sourcing／交易引擎、模型驅動 schema registry 當金融真值；不從外部工具反推 FSDT schema | 只借 JSON Schema 2020-12／Pydantic 做驗證，pytest／Hypothesis 做 property／負例，Git SHA＋worktree 做版本化 | 原 `src/kernel/fsdt` boundary adapter、typed object／unit／state／error/handoff 的薄 schema bridge、canonical validation receipt | **MUST_SELF_KEEP** FSDT／R02；外部工具不可寫 veto／fill／order；schema 缺即 fail-closed；ProviderOFF 不影響 FSDT；任何 second writer 即 DENY |
| **D-03 Time／PIT／FiveClocks／Market／Rights** | 不自造通用時間序列平台、資料湖、排程器、 crawler 平台或權利後補系統；不把 daily／history 當 intraday | SQLite/Parquet/Arrow 儲存；DuckDB 列式查詢；SQLite FTS5 精確索引；TWSE/TPEx 官方規則候選；FinMind（historical）／Shioaji（read-only）條件式；W3C PROV lineage | RuleSnapshot/RightsEpoch/FiveClocks 的 PIT query guard、immutable dataset manifest、known_at／decision_as_of 欄位、rights purge、provider-off cache、同日 as-of fallback | PIT／Rights／market rules 是 MUST_SELF_KEEP；future／unclosed／rights unknown 即拒；FinMind／Shioaji ProviderOFF 回本地合法 snapshot；不得繞 rights；每日 vs 分鐘分帳【U1-C22、C60–C62】 |
| **D-04 Context／Evidence／Universe／Candidate／ICT-SMC／Scenario** | 不自造第二方法 OS、通用 feature store、圖資料庫、GraphRAG／LLM 推理平台或新 ICT 方法引擎 | CKRS exact-lexical＋locator/evidence、W3C PROV、SQLite FTS5、pytest/Hypothesis、NumPy/SciPy（研究）；R4/AQT/Taleb 只 donor | 101 方法分母的外部 evidence envelope、MethodVariant／ClosedBar／Invalidation／Expiry fixture、CandidateSet／NoCandidate／ABSTAIN 結果卡、counter-evidence projection | 方法語義與 34 Upstream+1 Owner Pending 不在外部；RAG／LLM 不可決定 ICT；缺 invalidation／期限即 NO_SETUP；ProviderOFF 回純檔／FTS5；不得虛構第 35 Object【U1-C17、C23、C37】 |
| **D-05 RBWI／Workflow／HITL／PhaseGraph** | 不自造通用 workflow engine、scheduler、queue、form engine、自簽 approval token；不用 WnM 取代金融 18 phase | AES Goal/Plan/Grant/Lease/Effect/acceptance；Native Codex；Git worktree；GitHub／AES CI evidence；CKRS O0–O8 DAG；pytest/Hypothesis fixtures | 6 WF／18 phase／PH／W/B 的最小對照與 Mapping；HumanApproval／Approval scope／expiry／revocation；stop／resume／UNKNOWN reconcile 的薄 control card | 不自建第二 scheduler／queue；Temporal/Restate 只條件式；UNKNOWN 不盲重試；ProviderOFF 回唯讀／draft；human approval、R09、R16 不外包；`all_batches_done` 不是 W PASS【U1-C29、C68】 |
| **D-06 Independent Validation／Portfolio Risk／Survival** | 不自造獨立模型投票平台、自估 VaR／ES、自簽 Ruin／Survival Gate、自製 Risk Authorization；不自造第二 R09 | skfolio／MAPIE／PyOD／pyextremes 只作研究 comparator；pytest/Hypothesis 作反例；CKRS challenge／evidence-verify；AES acceptance receipt（只工程） | 原 R00/R02/R09／Survival hard gate adapter、Maker≠Checker≠Veto 分權測試、position／budget／cost／ruin 壓力 fixture、risk veto evidence 卡 | R09／Survival 由 **MUST_SELF_KEEP**；模型不可覆寫 veto；ProviderOFF 即 NO_TRADE；任何把 E[ROI]／Sharpe／LLM 分數當風險通過即 DENY【U1-C15、C70】 |
| **D-07 Decision Compiler／Execution／BoR／Reconciliation** | 不自造券商 API 包裝器、第二 Router／Lease、Order Management System、自造 BrokerFill／BoR；不以 GUI ACK 代成交 | 原 Fabric FDA Router／Lease／7 slots；XQ/XScript 僅條件式唯讀；R13 Broker Reader（另權威）；MCP 只作受控工具介面 | 7-slot 邊界 wrapper、exact Build/SKU/Lease/window 檢查、message-level UIA 限定 backend、read receipt、UNKNOWN reconcile query、`broker_live_submit` hard deny | 唯一 FDA、R09/R00/R13 及 Live DENY **MUST_SELF_KEEP**；Paper／GUI／Backtest 永不升 Broker Fact；ProviderOFF 可停用單槽，live 槽永 OFF；不建第二桌面控制【U1-C24、C38、C44、C45、C65、C66】 |
| **D-08 Research／Backtest／Experiment／Validation／Paper-Shadow** | 不自造實驗追蹤器、通用 backtest framework、Trial SAAS、研究流水線編排器、promotion 按鈕 | MLflow／Qlib（HOLD）；DVC／vectorbt／NautilusTrader／skfolio／MAPIE／PyOD／pyextremes 僅 reference；DuckDB／Arrow 分析；AES/CKRS receipts | 原 TrialRegistry／FAR／AMSE／MS-CEP 最小欄位與外部 run ID crosswalk；frozen dataset/OOS/cost/capacity registry；ResearchExperimentReceipt；Paper／Shadow candidate 卡與 promotion gate | 不得重建 Trial SSOT／Active 策略；MLflow/Qlib HARD 衝突未解即 HOLD；Providers 關掉仍可用本地 research；in-sample／single metric／缺 TCO／缺 negative 均拒；Paper≠Live【U1-C15、C19、C28】 |
| **D-09 Knowledge／RAG／Memory／Replay／AIKD／NRTV** | 不自造向量資料庫／GraphRAG／embedding serving／聊天記憶平台／第二知識 Kernel；不把 MIT／RAG 索引當 canonical | SQLite FTS5/BM25；CKRS locator/evidence/challenge；W3C PROV；QMD 只待補身份；pgvector/Qdrant 只在 Recall Need；Neo4j/GraphRAG 預設不做 | Chunk/AnchorMap／SourceCapsule／GroundingBundle／ReplayPacket 的薄 schema；FTS index builder、rights filter／epoch purge、citation bundler、memory promotion gate | Knowledge Kernel／rights 保留；retrieval 是 derived projection；撤權重建；ProviderOFF 回 file-first grep；Graph/Vector 不在預設；W3C PROV 不作 truth；QMD identity 未證前不裝【U1-C21、C23、C36、C37、C48】 |
| **D-10 AgentOS／Harness／Roles／Skills／Prompts** | 不自造第二 AgentOS、通用 multi-agent orchestrator、永久 28 Profile、第二 Tool Registry／Prompt OS；不以角色名稱當權限 | Native Codex；AES LaneMatrix／Grant／Lease；MCP allowlist adapter；Hermes 只在真 Host probe 後 optional UI；OpenSpec／Spec Kit 只 view；Skills 只方法來源 | Role↔Responsibility crosswalk（20 Roles／21 Skills 的邏輯責任不是並行 Worker）、PromptContract／SkillContract 最小欄位、WorkOrder scope／budget／stop 規則、provider discovery 白名單 | 單人 Owner、角色≠Profile≠Worker；Profile name `risk`≠R09；Hermes 未過 probe 即 HOST_PENDING／不可用；MCP found≠Grant；ProviderOFF 回 Native Codex／read-only；不建第二 queue／閉環【U1-C27、C47、C52、C55】 |
| **D-11 CFSES／Tools／Providers／Repository Delivery／Supply** | 不自造套件管理器、複雜採購目錄、440 工具 runtime、自簽供應鏈平台、第二 lock／SBOM registry | uv（條件式）、GitHub Actions lockfiles、OpenSpec／Spec Kit（view）、Dependabot、Syft、SPDX/SBOM、Sigstore/Cosign、SLSA/Artifact Attestations、OpenSSF（reference）；gh-aw read-only | CapabilityManifest／ToolDecisionCard／ProviderBinding／QualificationReceipt／ExitPlan；pin hash、license／rights 記錄、SBOM 對照、ProviderOFF 清單、440 registry 的逐 ID FitGap 表 | 440 不是安裝清單；HARD 不可私降；工具／SBOM／簽章／CI 不是 R16/R18；ProviderOFF 可停用；Stars／分數不作准入；任何第二 package manager／runtime 不建【U1-C06、U1-C18、U1-C20、U1-C53、U1-C58、U1-C63】 |
| **D-12 Reporting／Operator Surface／UI** | 不自造完整交易終端、桌面自動化框架、Dashboard runtime、第二 UI 控制層；不以可讀報告當 SSOT | Markdown/TSV/JSON on-demand deliverables；Hermes optional UI adapter；原 XQ/XS read-only slots；條件式圖表工具（Lightweight Charts／Streamlit）只在真 UI Need；FTS5 搜尋 | Read-only projection、V01–V12／12 WorkSurface 的適用面外殼、report manifest、UIA/accessibility 測試、empty/error/stop/resume 狀態、citation／rights 顯示 | UI／dashboard／report 是 derived projection；GUI ACK≠成交；Hermes 無 Host probe 即不可用；ProviderOFF 回 Markdown/TSV/JSON；不以 screenshot 或 chart 代替 PIT／Rights validation【U1-C24、C47、C66】 |
| **D-13 Governance／Evidence／Claim Ceiling／Owner Checker** | 不自造第二治理平台、AI 自審平台、自簽 Owner／Reader／Checker／Publisher、自動 release bot、以 coverage／hash 冒真值 | CKRS brief/O0–O8/evidence/challenge/report-audit/manifest；AES TRC/receipts/acceptance；W3C PROV；OTel trace；pytest/Hypothesis；GitHub／SLSA／SBOM evidence | claim ledger（claim ID、locator、short quote、confidence、ceiling）、receipt envelope、evidence↔span 驗證器、handoff manifest、release gate（僅開或關，不簽章）、conflict／HOLD 名冊 | Owner／Checker／Publisher **MUST_SELF_KEEP**；AES/CKRS local receipts 僅 TEST_ENV_ONLY、不取代 R16/R18；CI／SBOM／簽章／coverage 不升格；缺 SourceSHA／Owner 即 HOLD；ProviderOFF 仍保留可讀證據【U1-C01、C02、C07–C09、C53】 |
| **D-14 External Integration／Method Ecosystem／AES-CKRS** | 不自造大而全 method ecosystem／SDK／插件市集、440 個服務、通用 integration hub、第二金融或方法 Kernel；不把 SWOF/FHS 當基座 | AES/Native Codex control＋CKRS evidence；SQLite/FTS5；DuckDB/Parquet/Arrow；條件式 OpenSpec/Spec Kit/OTel/MLflow/Qlib；17 區 Reuse-first 決策樹；W3C PROV | 外部能力目錄＋FitGap 表、ProviderBinding、風險分級、owner/consumer ACK 卡、R17 admission receipt、ProviderOFF／exit plan、SWOF/FHS 三 OFF smoke test | 所有外部方法與工具只 donor／adapter；R4 無 SWOF/FHS 歷史連結；SWOF/FHS 未實作即不靠；三 OFF 仍可運行；任何外部工具未 pin/license/probe/exit 即 NOT_ADMITTED；不建第二 writer/compiler【U1-C04、C06、C16、C17、C44、C54、U1-C71】 |

### 4.1 D-01 至 D-07：先守住權威，再外包通用機制

**D-01 與 D-02 是整體架構的根。** 外部工具能省下的是工作分解、版本控制、schema 驗證與 receipt 管理，不能省下 ProductRoot、OwnerMap、ClaimCeiling、FSDT 的 Canonical Object／Unit／State／Error／Handoff 定義。這一帶最小自建不是寫一個大平台，而是維持一份可機讀的權威映射：哪個 OriginalID 屬哪個 Owner／Reader、哪個 scope 允許哪個 effect、哪個狀態可進哪個 Gate、哪個外部 receipt 只能作 evidence。只要這份映射存在，AES、Codex、Git、Pydantic、JSON Schema 都可以替換；這份映射不存在，任何工具名稱都可能被誤當成授權。FSDT 尤其應維持「唯一 Writer、fail-closed、schema 缺即拒」的設計，外部 schema 只能作 transport／validation adapter，不能反向定義金融語義。此處若為了快速 demo 而讓 OpenSpec、Pydantic 或某個外部 API 的欄位成為 canonical contract，就會在後續所有測試與回放中累積不可逆的語義債。

**D-03 與 D-04 的核心是「時間、權利與方法不能被資料工具替代」。** 本地資料層採用 DuckDB／Parquet／Arrow 後，仍必須由自己的薄層提供 dataset manifest、RightsEpoch、known_at、first_available_at、decision_as_of、closed_bar 與 effective-dated RuleSnapshot；這些欄位不是某個 SQL dialect 或資料檔的副產品，而是拒絕 look-ahead、future data、未閉棒、未授權或過期規則的第一道閘。ICT／SMC／Context／Scenario 的方法語義同樣只能借外部工具做證據整理、精確檢索與 property／fixture 驗證，不能讓 RAG、LLM 或 Graph 輸出成為方法真值。這裡值得自建的是「方法版本與證據包」：MethodVariant、ClosedBar、Invalidation、Expiry、CounterEvidence、NoCandidate 與 ABSTAIN 的固定欄位及測試案例；不值得自建的是全文索引、列式查詢、統計計算與通用資料清理，因為那些已有成熟外部元件。

**D-05 與 D-06 的共同教訓是：流程與風險不能用開源編排器取代。** AES／CKRS 與 Native Codex 可承接研究／工程脈絡中的 Goal、Plan、Lane、Grant、Lease、Effect 與 receipt，但金融 workflow 的 6 WF／18 phase、HITL approval scope、expiry、revocation、Stop／Resume、UNKNOWN reconcile，以及 R09／R00 的獨立風控與 survival veto，是必須自己守住的狀態機與權限邊界。Temporal、Restate 這類耐久工作流引擎可以被研究，但在單機產品中，若沒有量測出 Native Codex＋本地 ledger 的可靠度瓶頸，就沒有理由引入第二 scheduler；一旦引入，UNKNOWN 誰 reconcile、Lease 誰擁有、queue 誰可寫都會變成新的治理問題。skfolio、MAPIE、PyOD、pyextremes 則只能作研究 comparator；把它們的風險數字直接當 allocation、模型信心或 survival gate，等於將 Maker 計算升格為獨立 Risk Officer，違反 Maker≠Checker≠Veto 的分權原則。

**D-07 是外部工具最不能越界的地方。** Fabric FDA Router／Lease／7 slots、XQ／XScript 與 pywinauto／UIA 的正確組合，是「唯一桌面效果邊界＋條件式唯讀觀察＋嚴格槽位資格」，而不是「找一個最強 GUI 自動化庫來控制全部桌面」。這一帶值得自建的最小件包括：per-slot capability matrix、exact Build／SKU／Session／Lease 檢查、window allowlist、zero-mouse 紀錄、observation digest、ProviderOFF 與 live submit hard deny；外部元件只提供 UIA tree、XQ 編譯／回測結果或行情畫面，不提供成交真值。只要 GUI ACK、Paper 模擬、Backtest fill 或 screenshot 被當成 Broker Fill，整個產品就失去與真實世界對帳的基礎；因此這裡寧可接受功能較少、人工步驟較多，也不能放鬆 live DENY 與 R13 世界事實分離。

### 4.2 D-08 至 D-14：把研究、工具與介面放回「衍生投影」

**D-08 與 D-09 是「研究與知識可以很豐富，但真值很薄」的典型。** 研究層可借 MLflow／Qlib／DVC／vectorbt／NautilusTrader 等成熟工具，但 Trial、FAR、AMSE、MS-CEP、OOS、成本、capacity、promotion 與 rollback 的骨架必須由 SQS 自己持有；否則更換版本或工具下線時，實驗 lineage 就斷裂。知識層可借 SQLite FTS5／BM25、CKRS evidence、W3C PROV 與條件式向量／圖工具，但 approved source、rights、retention、撤權傳播與引用 span 必須由自己的薄規則層守住。這兩層的共同自建原則是：不要自造搜尋引擎、ML 平台或圖資料庫；要自造的是「來源—權利—版本—證據—裁決」的連接器與拒絕條件。研究結果與檢索結果都只能是 Candidate／GroundingBundle／ContextPacket，不能越過 promotion 或 R09 直接成為交易與風險事實。

**D-10、D-11 與 D-12 是工具與介面的治理問題。** Hermes、Native Codex、MCP、Skills、OpenSpec、Spec Kit、GitHub Actions、Syft、Cosign、SLSA 等都可以在特定位置省下大量工作，但前提是角色與許可權沒有混淆：Profile 名稱不是 Risk Principal，工具被發現不是 Grant，CI green 不是 R16，SBOM／簽章不是 R18，報告／dashboard 不是 runtime。這一帶最小自建應是 capability manifest、工具決策卡、provider binding、allowlist、exit plan 與唯讀 projection；不自建第二 OS、第二 package manager、第二 workflow compiler 或交易終端。D-12 的報告與 UI 尤其應保持 derived projection 身分：Markdown／TSV／JSON 可以是 on-demand 成果，Hermes 可以是 optional UI，但任何顯示都不能替代原事件、原 receipt 或 Broker 事實。

**D-13 與 D-14 是整體架構的「防升格層」。** D-13 需要守住 claim ceiling、Owner／Checker／Publisher 分權、evidence envelope、conflict／HOLD 名冊與 release Gate；CKRS、AES、W3C PROV、OTel、pytest／Hypothesis 與供應鏈工具只能提供 receipt、trace、fixture 或 SBOM，不能替 Owner 或 Reader 簽章。D-14 則要把 17 區外部工具與 440 技術身份整理成可持續維護的 adoption register，而不是一次性工具清單：每一列都應有 OriginalID、Need、consumer、Requiredness、FitGap、版本 pin、License／Rights、Host probe、POS/NEG、ProviderOFF、exit 與 Owner 接收。這份 register 的最大價值不是「列很多」，而是當版本漂移、授權變更、工具下線或 Host 升級時，能快速知道哪些 scope 受影響、哪些可回退、哪些應保持 HOLD。只要 D-13／D-14 守住，前面的外部工具就可以放手重用；反之，若治理層也被工具化為「自動通過」，整個外部最大化就會變成自動擴權。

### 4.3 最小自建的三種型態

綜合十四域，剩下值得自建的東西可分成三型。第一型是**權威與拒絕規則**：OwnerMap、ClaimCeiling、FSDT、FiveClocks／PIT／Rights、R09／R00／R13／R16／R18、FDA 7 slots、Live DENY、ProviderOFF；這一型通常程式量不大，但語義與分權不可外包。第二型是**薄 adapter 與 receipt**：AES Goal／Grant 對照、CKRS evidence envelope、dataset manifest、schema registry、MCP allowlist、OTel span join、SBOM／簽章驗證 receipt；這一型是把外部能力接進邊界的膠水，應儘量小而可測，避免長成新平台。第三型是**fixture 與 smoke test**：三 OFF、ProviderOFF、future／rights／closed_bar、Grant 缺失、schema drift、live submit deny、GUI 非 Broker fill 等負例；這一型是把「文件上的邊界」變成可重播證據的必要投資。除這三型外，凡是成熟外部工具已能承擔的索引、列式查詢、測試 runner、property shrinking、workflow durability、SBOM、簽章、CI 與 UI 元件，都應優先採用或至少先評估，而不是重造。

---

## 5. 建議的導入波次與決策門（研究提案，未執行）

| 波次 | 建議範圍 | 可採用但先不升格的項目 | 必須通過的 Exit Gate | 不可跨越的紅線 |
|---|---|---|---|---|
| **W0 邊界凍結** | 固定產品主根、OriginalID／OwnerMap、ClaimCeiling、`FIN_ORDER=DENY`、三 OFF baseline、AES/CKRS local ceiling | AES／CKRS receipts、Web evidence 封存、Phase 1–3 claims | Owner／Reader 對 scope 與三 OFF smoke test 的書面接受；確認 R3/R5 literal 0 與推論標籤 | 不用文件自簽 Owner；不把 440／513 當安裝；不把 SWOF/FHS 升基座 |
| **W1 通用工程底座** | Python 3.11、Git、JSON Schema 2020-12、SQLite WAL/FTS5、unittest；必要時 Pydantic、uv shadow lock、pytest/Hypothesis | Native Codex 有界 runner、GitHub readback、CKRS evidence pipeline | 每個工具 pin／license／Windows probe；POS+NEG fixture；ProviderOFF 回 stdlib／file-first；load／並發實測 | 不建立第二 scheduler／queue／canonical DB；不未經 Grant 改 repo；pytest/Hypothesis 不自簽 |
| **W2 薄 adapter 試點** | DuckDB/Parquet/Arrow、OpenSpec／Spec Kit view、OTel local trace、Syft/SBOM/SLSA／Cosign（只作 evidence）、MCP allowlist | GitHub Actions lockfiles、Dependabot 人工 PR、gh-aw read-only triage、W3C PROV projection | 真實 DatasetVersion／Rights／PIT 整合；round-trip 無損；hash／signature 驗證；無 secret 外洩；I/O 與成本量測 | DuckDB daily 不冒充 intraday；Spec 工具只 view；SBOM／簽章不是 R18；MCP found 不是 Grant |
| **W3 條件式研究與 Host** | MLflow/Qlib（先解 HARD 衝突）、DVC／vectorbt／NautilusTrader／skfolio／MAPIE／PyOD／pyextremes（僅 comparator）、Temporal／Restate／Qdrant（先量測 Need）、Hermes optional UI、XQ slots、FinMind／Shioaji read-only | Python 3.11 研究套件、Polars／pandas／NumPy／SciPy、Fabric FDA exact Lease | 每個候選有 owner/consumer ACK、original Requiredness、版本／license／Windows／Host probe、POS+NEG、ProviderOFF、rollback、成本／效益量測 | 不以 MLflow/Qlib 代替 Trial SSOT；不以研究結果升 Active／風險通過；Hermes 無 probe 不用；XQ live DENY；資料 rights 未核不下載 |
| **W4 Release 證據（另案）** | SBOM/SLSA/Sigstore 簽章、Dependabot、Syft、OTel／SRE 量測、FHS/SWOF 三 OFF 回歸 | Kafka／Redis／Kubernetes（仍是 DO_NOT_BUILD，除非跨組織量測 Need 另案）、Microsoft AutoGenesis（仍 REFERENCE_ONLY） | 原 R16/R18／Owner 的真實接收；Release manifest；recovery／DR／rollback 演練；安全、權利與 CVE 證據 | CI／hash／簽章／SBOM／coverage 永不單獨發行；不建第二治理平台 |

### 5.1 為何要先 commodity、後條件式服務，而不是一次全裝

導入順序的第一原則是**先消除最沒有爭議的重工**。Python stdlib、Git、JSON Schema、SQLite WAL/FTS5 與既有 tests 的替代成本低、邊界遠、回退容易，適合先建立可重播的本地骨幹；當這些 commodity 已能提供版本、驗證、索引與本地狀態，團隊才有能力判斷 DuckDB、Polars、uv、OpenSpec、OTel 或 MLflow 是否真的帶來增益。第二原則是**先把拒絕條件做出來，再開外部能力**。如果 RightsEpoch、known_at、closed_bar、OriginalID、SourceSHA、Grant／WriteSet、ProviderOFF 與 POS/NEG fixture 尚未成形，任何外部工具接入都只會製造無法驗收的黑盒；所以 W0 與 W1 的核心不是「裝更多」，而是把 deny reason、manifest、receipt envelope 與 fixture 建好。第三原則是**條件式服務要有量測觸發器**：Temporal／Restate 需有耐久執行或 resume 瓶頸，Qdrant／pgvector 需有 FTS5 recall 不足，Docker 需有環境重現或隔離成本問題，MLflow／Qlib 需先解來源 Requiredness 衝突；沒有觸發器就不應開始試點，更不能把試點偷偷變成預設。

試點的退出條件也要在開始前寫清楚。例如 Temporal 試點應預先定義：要取代哪一個 Native Codex 工作流程、觀測哪三項指標（失敗恢復率、重複效果率、維運時間）、可接受的額外成本上限、資料是否出機、由哪個原 Owner 接收、何時回退 Native Codex、回退後 receipt 如何保持可讀。若只寫「試用 Temporal 看看」，就無法分辨是工具解決問題，還是團隊把原本該補的本地 ledger 缺口藏進新服務。相對地，SQLite FTS5、JSON Schema、pytest／Hypothesis 這類工具也應有最小驗證：例如 FTS5 要測撤權 purge 與 file-first fallback，JSON Schema 要測 `$id` 版本與 unknown field，Hypothesis 要測 seed 可重播與最小反例保存。每一個工具都用同一套「Need／FitGap／License／Probe／Consumer／POS+NEG／ProviderOFF／Rollback」卡片登錄，Main 才能把它們合併成真正的 adoption 決策，而不是散落的技術筆記。

另外要區分「採用」與「安裝」的工時。將 OpenSpec 列為 `ADOPT_THIN_ADAPTER`，可能只需要一個 view 轉換器與 round-trip 測試；列為 `DIRECT_ADOPT_NATIVE` 的 SQLite FTS5，也需要 Windows 檔案權限、WAL 並發、DB corruption 回退與索引重建測試。相反地，DO_NOT_BUILD 的 Kafka／Kubernetes 幾乎不需要 PoC，只需要在架構決策中留下「目前無須、何時重評」的門檻。這種按邊界與成本分配的工時，比對 63 個候選平均投入更符合「最大化外部採用、最小化自建」：把工程時間集中在真正能刪掉自建 code 的整合與能防止錯誤升格的負例，而不是每個工具都開一個 service team。

**W0 最快可執行的三個最小成果**（仍待 Owner／Maintainer 授權）：（1）把 `claims.json` 72 筆 claims 轉成 CKRS evidence ledger 與報告附錄；（2）以 Python stdlib＋SQLite FTS5 建最小 read-only evidence 索引＋file-first fallback；（3）對 AES `control/receipts` 與本報告 manifests 做 SHA、locator、short quote 與 CJK 計數驗證。這三項皆不裝新 service、不改金融 Kernel、不依賴 Host。

---

## 6. 主要矛盾、反證與不採納方案

1. **不採納「把 440/513/54/378 全部下載」**：它們是 identity／admission／golden／Tool×Kind 的分母，不是服務數；R3/R5 多處明 Writings 不因數字部署全部套件【U1-C06、U1-C18、U1-C20、U1-C63】。
2. **不採納「AES/CKRS 取代金融或治理」**：AES 只可作研究／工程控制與證據回傳，若拿它做金融 Writer、HGK Issuer、R16/R18、Live 權限即違反 Phase 2/3 的明確否定【U1-C04、C07–C09】。
3. **不採納「MLflow/Qlib 因為 HARD 就直接安裝」或「作者私降為 OPTIONAL」**：兩者都是錯誤；正確是保留原 HARD 義務並在衝突未解前 `HARD_SOURCE_FITGAP_HOLD`【U1-C15、C19、C28】。
4. **不採納「Hermes/Codex 已是 Host」**：R3/R5 只是作者設計與 release 候選；SST 自標 `HOST_PENDING`，Windows binary／LICENSE／first API／Stop 未證；最多 optional UI adapter【U1-C27、C47、C55】。
5. **不採納「把 SWOF/FHS 當可行基座」**：SWOF/FHS ABI 未綁，無官方實作證據；三 OFF 的 SQS 核心與 8 read-only shared port 只是候選；不可把未證 port 做成新權限【U1-C16、C44】。
6. **不採納「以搜尋文件或星數升格」**：fresh web 僅三組 Phase 3 主題，440 未逐項查；本 lane 重呼無可讀摘要；stars、SBOM、CI、簽章都不等於 License、Windows、Owner 或 runtime 合格【U1-C10、C14、C26、U1-C72】。
7. **不採納「K8s／Kafka／Redis／Temporal／Restate 先安裝再說」**：單機 Windows 無量測 Need，會直接放大維運與第二 scheduler 風險；只能條件式、互斥、可退出【U1-C29、C40、C54】。
8. **不採納「XQ/FDA 之外的桌面自動化」**：R3 明示 Hermes CUA／pywinauto／UFO² 不能取代唯一 FDA；pywinauto 只 message-level within FDA，Microsoft AutoGenesis 只研究；live submit 永久 DENY【U1-C24、C45、C59、C65、C66】。

### 6.1 反證如何改變具體決策

上述八個不採納方案不是抽象口號，而是直接改變候選模式與工程順序。因為 R3/R5 明確保留重新評估的可能，本報告把「暫時不採」寫成具名的 `DO_NOT_BUILD`、`REFERENCE_ONLY` 或 `CONDITIONAL_PILOT`，並記錄重新開啟所需的證據，而不是永久禁止或悄悄忽略。以 Kafka／Redis／Kubernetes 為例，若未來真的有跨機多人、跨日高吞吐或獨立故障域需求，且原 Owner 指名、量測證明本地 SQLite／DuckDB＋檔案 fallback 無法滿足，才應重新開啟評估；在那之前，將它們寫進架構只會增加部署、密鑰、監控與責任邊界。以 MLflow／Qlib 為例，若原 ECP Owner 正式裁定 HARD 義務可由這兩個工具履行，且能證明 frozen dataset、rights、OOS／cost 與 Trial lineage 不被改寫，才可由 HOLD 進入有範圍的試點；若原 Owner 維持 `RESEARCH_ONLY`，則只能作 comparator，不能說「我們已滿足 HARD」。這種以來源衝突為中心的處理，比用單一作者意見覆蓋原始 Requiredness 更可審計。

研究工具的反證也提醒我們處理「漂亮數字」的誘惑。vectorbt／NautilusTrader／skfolio／MAPIE／PyOD／pyextremes 的圖表、回測曲線或風險分位數，很容易在 demo 中被當成產品能力；但來源把這些工具都放在 RESEARCH_ONLY、EVAL 或 reference 類別，真正需要保留的是同一資料、同一時鐘、同一成本與 OOS 的比較紀錄，以及 promotion gate 對 Active 策略與 RiskAuthorization 的拒絕。即使在研究域內，也不應讓這些套件的資料模型取代原 MethodVariant／TrialRegistry；正確做法是把它們的輸出標準化為研究證據，並在報表中明確標示其來源、版本、參數與限制。這與「外部最大化」並不矛盾：我們最大化採用它們節省研究工程的能力，同時最小化它們滲入交易與風控權威的機會。

桌面與資料供應商的反證則關乎世界上最難由程式證明的事實：GUI 看到什麼、券商收到什麼、資料供應商授權什麼。R5 SST 對 Hermes 的 `HOST_PENDING`、對 XQ／FDA 的逐槽 raw、對 Shioaji 的 credentials／fee／rights UNVERIFIED、對 FinMind 的 historical-only，都是要求我們不要把「可呼叫 API」或「畫面出現」當成世界真相。因此，XQ 與資料供應商的可借能力被限制在 read-only、exact build／SKU／lease、rights metadata 與 provider-off snapshot；Live submit 永遠 DENY，Paper／GUI ACK 永遠不是 BrokerFill。這種限制看似降低自動化，但它把最昂貴的錯誤（假成交、假權利、假可散布、越權下單）擋在核心之外，讓工程團隊可以安全地把其他 commodity 做大。

---

## 7. 限制與交接

1. **不是 Owner 核准或 Release**：本 lane 只寫 `lane-report.md`、`claims.json`；所有內容是研究／工程建議，須由 Main 彙總、原 Owner／Reader／Checker 與 HGK（若適用）審查，不能當 CR 或 waiver。
2. **沒有 runtime／安裝／License／Windows／Host probed**：沒有啟動 Hermes、Codex、XQ、FDA、券商、MLflow、Qlib、Temporal、DuckDB、Kafka 或 Kubernetes；沒有檢查實際 Windows binary／ABI／CVE／授權文件 SHA；所有表格狀態皆 `NI`／未證。
3. **Web 限制**：本 lane 的 `web_search` 回傳無可讀摘要，只使用 Phase 3 已封存的 2026-12-26 三主題與 Phase 2 封存的 2026-12-25 三主題；440 技術與本報告絕大多數 URL 是 source_doc／phase_baseline 官方入口，未 fresh 讀取，可能有頁面／版本漂移。
4. **來源語料閱讀範圍**：本 lane 以 Phase 1–3 baseline 為主，輔以 R3/R5 指定的技術選型、PLP、SST、P0 原文段落；未逐行重讀 680 檔所有原文，也不宣稱已完成全語料語義簽核；引用 claims 的 72 筆短引已逐筆對行驗證，但不覆蓋所有未引用的條款。
5. **候選表是 adoption survey，不是採購／安裝清單**：63 個候選多數列 `REFERENCE_ONLY`／`CONDITIONAL_PILOT`／`DO_NOT_BUILD`；實際導入需再以 OriginalID/需求/FitGap/成本與 Host probe 縮小成 ToolDecisionCard 與 ExecutionGrant。
6. **交接 Main**：建議 Main 把本報告 §2 的 63 列、§3 的 10 個藍圖、§4 的 D-01–D-14 最小自建表與 `claims.json` 取為 Phase 4 synthesis 輸入；任何「已導入」「已合格」「可上線」字樣都必須先有新的實機／Owner／R16/R18 receipts，否則保持本報告的 `HOLD/NOT_INSTALLED` 邊界。

### 7.1 給 Main 與後續工程團隊的交接清單

Main 在合併本 lane 時，建議把內容拆成三種資產，而不要只留下摘要。第一種是**決策資產**：63 列候選的 adoption mode、狀態與 boundary，應進 Phase 4 外部導入總表；其中 `DIRECT_ADOPT_NATIVE`／`ADOPT_THIN_ADAPTER` 只是建議，不是安裝狀態，`DO_NOT_BUILD`／`REFERENCE_ONLY` 也不應被後續摘要刪掉，否則會失去「為何不裝」的審計紀錄。第二種是**工程資產**：10 個整合藍圖應被視為 backlog 的候選切法，每個 blueprint 已有「native capability／interface／glue／boundary／domain／acceptance」六欄；Main 可據此拆成有 OriginalID、Owner、Consumer、Write scope、ProviderOFF 與 rollback 的薄工作包，但不得把本報告直接當 WorkOrder 或 Grant。第三種是**證據資產**：`claims.json` 的 72 筆 claims 已經逐行比對原文短引，Main 可把它們接進 CKRS evidence ledger、報告附錄與 delivery manifest，並在後續引用時保持 locator 與 generation 欄位，不要只抄 claim 文字而丟失原始行號與 kind。

後續工程團隊若要真的開始第一個切片，最安全的順序是先把「拒絕」做成可執行測試，再談「採用」。例如先為 `SOURCE_SHA_MISSING`、`RIGHTS_UNKNOWN`、`PIT_FUTURE`、`CLOSED_BAR_REQUIRED`、`WRITESET_ESCAPE`、`HOST_PENDING`、`TOOL_FOUND_NOT_GRANT`、`LIVE_SUBMIT_DENY`、`SBOM_NOT_PUBLISHER` 建 fixture 與 deny reason，確認本地 SQLite FTS5／file-first、stdin/stdout JSON、Python unittest 路徑都能在不依賴外部工具的情況下跑通；再把 DuckDB／Parquet／OpenSpec／OTel／Syft 等工具接到同一個 envelope 與 ProviderOFF 開關上。這樣即使外部工具版本漂移、license 未過、Windows 建置失敗或網路不可用，核心仍能回退到合法本地路徑；外部工具的價值也會被清楚量化為「減少哪一段自建程式、節省哪一個測試或提高哪一個可觀測性」，而不是模糊的科技感。最後，所有後續升格都應留下 `ToolPinRecord`（原 ID、SourceSHA、Need、Consumer、Tag／Commit／BinarySHA、WindowsBuild、LicenseTextSHA、FirstInvokeRaw、POS／NEG、ProviderOFFRaw、RollbackRef、OriginalReaderAck），缺任一欄就維持 `HOLD`；這是本報告從 AES/CKRS、R3/R5 與 Phase 2/3 反覆交叉得到的共同底線。

---

## 8. 工程團隊可直接使用的導入檢核與最小 backlog

### 8.1 每個外部元件的 Decision Card 必填欄位

為了避免「研究報告看過，但施工時忘記邊界」，每個真正要進入 backlog 的候選工具都應有一張可機讀的 Decision Card。以下欄位不是額外官僚，而是把本報告的六個判準落到工程：**（1）身分鍵**：OriginalNamespace、OriginalID、名稱、loop/iteration 與 proposal 路徑；**（2）需求綁定**：Original Owner、Consumer、FUO／功能 ID、Requiredness 與 allowed scope；**（3）來源法位**：R3／R5／Phase 2／Phase 3／fresh web 的 locator、SourceSHA 與短引；**（4）採用模式**：DIRECT_ADOPT_NATIVE、ADOPT_THIN_ADAPTER、CONDITIONAL_PILOT、REFERENCE_ONLY、DO_NOT_BUILD、MUST_SELF_KEEP 六者中選一，並寫理由；**（5）可借用能力**：具體到 API／格式／架構，不寫「支援 AI」這類空泛描述；**（6）最小膠水**：interface、資料映射、schema validation、receipt、allowlist、redaction、ProviderOFF；**（7）不可外包 boundary**：哪個金融、風控、治理或世界事實權位絕不能轉移；**（8）版本 pin**：exact tag／commit／binary SHA／Python ABI／Node ABI，未證寫 UNKNOWN；**（9）License／ToS／Rights**：原文 SHA、使用範圍、費用、再散布、retention、第三方義務；**（10）安全與隱私**：秘密、個資、憑證、網路 egress、sandbox、CVE／SBOM 查核；**（11）Windows／Host probe**：機型、Build、位元數、權限、first invoke、Stop／Resume／Uninstall；**（12）POS／NEG／EDGE／SEC fixtures**：每類至少一個，綁 CandidateHash 與 DatasetSHA；**（13）資源與成本**：CPU／RAM／磁碟、安裝時間、維護負擔、授權費與退出成本；**（14）ProviderOFF／rollback**：關掉後哪個本地路徑仍可運作、receipt 如何保留、資料如何清除；**（15）接收與有效期限**：Owner／Reader／Checker 接收、scope、policy epoch、到期重評日。任何一欄空著，狀態就只能是 `NEEDS_BIND` 或 `HOLD`，不得用作者判斷填成 PASS。

### 8.2 第一輪最小 backlog（不裝新 service 也能完成的部分）

**P0 邊界與證據骨架**：第一，建立 `ToolDecisionCard` 與 `ToolPinRecord` 的 JSON Schema，放入 JSON Schema 2020-12 與 Pydantic 兩種 validation 路徑，並用同一組缺欄／unknown field／schema drift negative fixture 驗證；第二，建立統一的 receipt envelope，把 AES TRC／acceptance、CKRS claim／evidence、source SHA、dataset SHA、actor／role、scope、policy epoch、ProviderOFF 狀態與 deny reason 串起；第三，建立最小 SQLite FTS5 evidence index，能從原始來源檔重建成 anchor rows，並在 rights 變更時 purge／rebuild，FTS5 不可用時自動退回 file-first grep；第四，把本報告 72 筆 claims 的 locator、short quote、generation、domain、confidence 與 kind 存放在可查詢表中，並用程式確認每筆 short quote 是來源行的連續片段。這四件事不需要安裝 DuckDB、OpenSpec、MLflow、Temporal、Hermes 或任何服務，就能讓後續所有 adapter 有共同底座。

**P1 薄 adapter 與可測替代**：第五，建立 AES＋Native Codex 的 policy adapter 草案，至少能模擬 Goal／Plan／Lane／Grant／Lease／EffectAttempt 與 `WRITESET_ESCAPE`、`STALE_PLAN`、`NO_PERMIT` 三類 negative；第六，建立 dataset manifest 與 DuckDB／Parquet／Arrow 的 read-only view 草案，確保查詢必須帶 RightsEpoch、known_at 與 decision_as_of，缺 rights 或 future timestamp 即拒；第七，建立 OpenSpec／Spec Kit 的 lossless view 轉換器與 round-trip 測試，以原始 PIPD Markdown／JSON 的 Requiredness、NEG、Owner、SourceSHA 為不可丟欄位；第八，建立 pytest／Hypothesis 的 FSDT 性質與 negative fixture 範例，包含輸入／輸出、seed、最小反例與 CandidateHash；第九，建立 MCP allowlist／schema validator 與 `TOOL_FOUND_NOT_GRANT`、`SCHEMA_DRIFT`、`EXPIRED_TOKEN` 測試，確保工具不可用時本地 flow 仍可運作；第十，建立 OTel local file exporter 或事件關聯介面，以 trace／span ID 對照 receipt，先不引入任何外部 collector。

**P2 條件式試點與 release evidence**：第十一，Syft／SPDX／SBOM 與 Cosign／Sigstore／SLSA 只做「產生、驗證、保存 receipt」的離線 PoC，並用 `SBOM_NOT_PUBLISHER`、`UNSIGNED_ARTIFACT`、`HASH_MISMATCH` 測試；第十二，GitHub Actions／lockfiles／Dependabot 只在現有 repo 作最小權限 readback／PR 建議，不自動 merge；第十三，W3C PROV projection 只在既有 CKRS evidence 上生成可選 JSON，不建 graph database；第十四，MLflow／Qlib／DuckDB／OpenSpec／Hermes／XQ 等條件式候選，只有在原 Owner 補 Need、衝突解決、Host probe／License／ProviderOFF 完成後才進入各自隔離 PoC；第十五，任何 PoC 結束都要輸出「節省了哪段自建、仍留下哪段膠水、學到哪些失敗與何時重評」一頁報告，否則不得從試點變成預設依賴。

### 8.3 什麼才算導入成功

本報告建議的成功定義不是「裝了幾個開源套件」，而是同時滿足四件事：第一，**自建面積真的縮小**：能指出被替換或刪除的自製程式、設定、文件或維護負擔，而不是在原系統旁多掛一個服務；第二，**本地 fallback 真的可用**：移除或停用外部工具後，至少合法 READ／DRAFT／Replay／NoTrade／本地報告路徑仍可完成，且 receipt 保留；第三，**邊界真的可拒絕**：有 POS 與 NEG、有 ProviderOFF、有 rollback、有 license／Windows／Host／consumer 的實測紀錄，且無任何金融 Writer、R09、R16／R18、Broker 或 Live 權限被轉移；第四，**維護成本可接受**：包括版本升級、ABI／依賴、磁碟與 CPU、維運、安全、訓練與交接成本都被量測，且沒有讓單人 Owner 承擔新的常駐服務。四者缺一，就只能停留在 `CONDITIONAL_PILOT` 或 `REFERENCE_ONLY`，不能寫成「已採用」「已導入」「已合格」或「可上線」。這也是本 lane 對 Phase 4 最重要的交接：外部能力要最大化，但最大化的是**可替換、可量測、可退出的採用**，不是不可退出的依賴。

### 8.4 例外與試點核准：何時可以打破「不預設」原則

本報告列出許多 `DO_NOT_BUILD`、`REFERENCE_ONLY` 與 `CONDITIONAL_PILOT`，並不表示永遠禁止；而是預設不納入產品堆疊，只有在三種例外之一成立時才可啟動有範圍試點。第一種例外是**可量測的產品瓶頸**：例如本地 SQLite／DuckDB 查詢在真實合法資料量下已超過可接受時間、Native Codex 工作流在斷電／重啟／長任務中出現不可接受的恢復缺口，或 OTel local trace 不足以定位跨元件失敗；申請者要提出 baseline 數據、可接受門檻、受影響 scope 與不是因自建程式不良造成的證據。第二種例外是**法規、合約或安全要求**：例如來源系統要求某種簽章格式、稽核保存年限、SBOM 交換標準或供應商指定的 SDK；此時仍應盡量把需求縮到格式／驗證適配層，不要順勢把供應商的整座平台變成真源。第三種例外是**已修正的版本或安全問題**：例如候選版本已修補重大 CVE、License 變更已由 Owner 接受、Windows ABI 已支援；這只能解除該特定阻擋，不能自動解除 Need、Consumer、POS/NEG、ProviderOFF 等其他 Gate。

例外申請應有一張簡短但完整的試點包：試點名稱與 owner、原 Need／OriginalID 的關聯、為何現有本地路徑 NoFit、可量測 baseline 與成功門檻、試點資料與 rights 邊界、是否觸及個資／秘密／券商、預估依賴與維護成本、pin 的版本／License／Windows Host、ProviderOFF 與 rollback 步驟、加上退出期限與「不得升級為預設」的明確文字。試點只能影響受影 scope，不能阻擋合法 READ／DRAFT／Replay／NoTrade；若試點中途發生 schema drift、權限超出、成本超標、Host 不穩或 rights 不明，應立即停用並保留原有本地 fallback，而不是用更多設定把它硬撐起來。最重要的例外紅線是：**無論任何量測瓶頸或商業理由，都不能把金融 Writer、R09／R00／R13／R16／R18、Broker 事實、Owner 核准或 Live submit 權限交給外部工具**；這些是產品定義與法律邊界，不是效能問題，也不存在可以用 PoC 暫時繞過的例外。工程團隊若守住這個區分，就能放心在通用工具層追求外部最大化，而不會把核心權威一起外包。

---

## 9. 工程導入常見誤判問答

**問一：既然 OpenSpec v2.4.2 是更新的公開版本，可以直接拿它當 PIPD 或需求正典嗎？** 不可以。OpenSpec 的正確位置是 lossless author/spec view，不是第二個 canonical writer；它的價值在於把已存在的 canonical 需求、delta、source clause 與 NEG 轉成較易讀、可討論、可產生工作提示的視圖，而不是取代原始 PIPD／SBL Writer。若真的要用，應先建雙向轉換器與 round-trip 測試：原 RequirementAtom、OriginalID、Owner、SourceSHA、NEG、acceptance 與 Reader 欄位都不能在 view 中消失；任何遺失或重複 Writer 都要拒絕。且 fresh web 看到版本只支持「有這個公開版本」，不證明本機 Node、CLI、Windows、License 或授權已可用，更不能因此改成 DIRECT_ADOPT_NATIVE。若沒有明確 Need、沒有讀者要消費 view，最省工的決策其實是暫不使用，維持 Markdown／JSON／既有 Reader。

**問二：SQLite FTS5、DuckDB、Parquet 已經很成熟，是否可以直接當作金融資料 SSOT？** 不能混為一談。SQLite／FTS5 適合本地 transaction、metadata 與精確檢索索引，DuckDB／Parquet／Arrow 適合本地分析與 columnar snapshot；它們可以承接大量原本要自造的儲存與查詢工程，但資料正典仍由原 FSDT／DataPlane／Rights／PIT 規則決定。若要把它們用得好，應先做三件事：一是把資料檔、索引、查詢視圖都綁定 DatasetVersion、SourceSHA 與 RightsEpoch；二是所有決策查詢都必須帶 known_at／first_available_at／decision_as_of／closed_bar 條件；三是把 FTS5 索引當可重建的 derived projection，並在撤權或 schema 漂移時 purge／rebuild。只要資料庫仍能回答「這筆資料是否合法、在何時可用、是否已撤權、是否為同一個 snapshot」，工具就不是 truth；反之，若連 rights 都要靠使用者記憶或人工表外判斷，就應該停在 PoC，不得導入交易或研究主流程。

**問三：MLflow、Qlib 的 Requiredness 衝突是不是只要作者選一個就好？** 不是。衝突的核心是原始 ECP HARD 義務與 DOC17 `RESEARCH_ONLY` 之間的來源不一致，任何作者、工具供應商或本報告都無權私自降級或升格。正確做法是把衝突登錄為 `HARD_SOURCE_FITGAP_HOLD`，由原 ECP Writer／Owner 或正式變更流程裁決；在裁決前，MLflow／Qlib 可以被研究、可以在隔離環境做 comparator 或 PoC，但不得成為 TrialRegistry、FAR、AMSE 或 promotion 的替代，更不能直接進入 Active 策略。若裁決結果是 HARD 必須履行，也要有版本 pin、License、Windows／Host probe、consumer ACK 與 POS／NEG 證據，不能只說「大家都知道 MLflow 是業界標準」。若裁決結果是 RESEARCH_ONLY，則把它們放在研究工具目錄，保留 reference 與比較，不要因 familiar 就讓它們長成平台。

**問四：Hermes 是作者最新版本的 Native Host，為什麼不直接採用為主控制面？** 因為最新作者版本不等於已安裝 Host。R5 SST 自己標明了 `HOST_PENDING`、`repo_binding=REPO_UNBOUND`、Windows binary 未核、LICENSE 待實機讀、v0.23.1 到 v0.23.2 仍在漂移；Phase 2/3 因此把 Native Codex＋AES 放在主控制面，而把 Hermes 放在「真 Host probe 合格後才可選的 UI adapter」。從工程角度，這是把失控風險降到最低：Native Codex 可以直接由 worktree、Grant、WriteSet 與 repo readback 驗證，Hermes 的 UI／Kanban／Profiles 則需要 Windows 安裝、first API、Stop、Resume、權限隔離與真實使用者流程的六狀態測試。若未經 probe 就讓 Hermes 成為控制面，整個產品會被綁在未驗證的 GUI runtime、版本節奏與 LICENSE 不確定性上，這與單人本地-first 的目標相反。

**問五：FTS5 已經能搜尋，為何還要保留 Qdrant／pgvector／Neo4j 的選項？** 保留的是「有 Recall Need 再評估」的選項，不是預設依賴。準確檢索對法規／證據／原文引用通常比語義相似度重要，FTS5／BM25 有 locator、可重建、可 rights filter、成本低且離線可用的優勢；向量或圖資料庫只有在真實 query set 顯示 FTS5 召回不足、且能承擔新增服務、embedding 版本、rights purge、資料外送與維運成本時才值得試點。若試點後 Recall 沒有可量測提升，或撤權／TTL 無法同步，就應回退 FTS5；Qdrant 與 pgvector 二選一也不能同時變成兩個真源。Neo4j／GraphRAG 的圖關係與摘要看似吸引人，但本產品現階段沒有足以證成獨立 graph DB 的查詢需求，且 graph 輸出更容易被誤認為事實，因此預設 `DO_NOT_BUILD` 更符合最小自建與 fail-closed。

**問六：Temporal／Restate 可以解決 UNKNOWN／Resume，為何不先把工作流平台建起來？** 因為「有好工具」不等於「有已量測的缺口」。Native Codex 與 AES/CKRS 已有工作包、lane、receipt、stop／resume 與本地 ledger 的薄機制；在單人 Windows 的規模下，先引入 Temporal／Restate 會同時帶來第二 scheduler、狀態儲存、網路服務、密鑰、升級與運維問題，並讓「哪個 scheduler 有權寫入」變得模糊。正確順序是先用本地機制做耐久與失敗測試，量測出無法接受的恢復時間、重複效果或中斷風險，再讓原 Owner 指名 Need，對單一、可重播、非金融效果的工作流做互斥試點；試點必須有 shadow 對照、ProviderOFF、exit 與成本上限。Kafka、Redis、Kubernetes 同理，它們不是壞工具，而是這個產品現階段不應預設承擔的複雜度。

**問七：SBOM、SLSA、Cosign 簽章與 CI green 是否足以說軟體已合格可發行？** 不足。它們能回答「這個 artifact 用了哪些元件、由哪個 build 平台、哪個 commit、哪個 builder 產生、簽章是否對得上 digest」等供應鏈問題，這是非常有價值的外部能力；但它們不能回答 Owner 是否核准、需求是否完整、金融行為是否正確、R16 是否獨立驗收、R18 是否發行、是否有授權或資料權利。特別是在本研究的 claim ceiling 下，SBOM／簽章／attestation 只能是 release evidence 的一部分，不能取代 Publisher 或 Checker；gh-aw 更只能作 read-only triage，不得自動 merge、grant 或 release。工程上應把這些輸出接到 manifest／verify receipt，而不是直接接到「綠燈即發行」的按鈕；任何缺少 Owner／R16／R18 receipt 的情況都要停在 `RELEASE_HOLD`。

**問八：XQ GUI 顯示成交、Paper 回測有 fill，是否可作為策略有效的證據？** 不可以。GUI 顯示、Paper fill 與回測 fill 都在模擬／觀察層，可能受資料、UI 訊息、時序、模型與成本假設影響；它們最多是研究證據或使用者介面狀態，不是 BrokerFill、不是 BoR，也不是 Live 授權。XQ／FDA 槽位必須 exact Build／SKU／Session／Lease，`broker_live_submit` 永久 DENY，`broker_external_event_read` 也只讀 R13 世界事實；若沒有原 Broker receipt 與 reconciliation，任何成交顯示都只能是 `DISPLAY_ONLY` 或 `PAPER_ONLY`。這不是對 GUI 工具的不信任，而是對金融真相來源的區分：愈能把顯示、模擬、券商事實與風險授權分層，愈能安全地重用外部 UI／資料元件而不引入假成交風險。

**問九：為什麼不把 440 技術身份全部做成安裝／服務目錄？** 因為 440 是來源身份的分母，不是部署單位；其中包含 43、24、62、257、54 等不同 namespace，且 Requiredness、OriginalID 與 Consumer Need 並不齊全。R3 明文說不能因 440 個源 ID 或 513 行就部署 513 個套件，R5 SST 也說不能把合計個數當實際要安裝的套件數；若真的全部安裝，不但運維爆炸，還會讓 Need／License／Windows／Probe／Owner ACK 的證據負擔遠超團隊能力。正確做法是先維護 adoption register 與逐項 FitGap，只把有 Need、有 Consumer、有 FitGap、可驗證且可退出的少數工具做成 adapter；其餘保持 `NEEDS_BIND`、`REFERENCE_ONLY` 或 `NO_INSTALL`。這種「登錄完整、安裝最小」反而比「安裝很多、治理稀薄」更能最大化長期可重用的外部能力。

**問十：如果現在只能做一件事，應該先做什麼？** 先把「可拒絕的薄邊界」建起來：以 Python stdlib 與 SQLite FTS5 做 read-only evidence index、file-first fallback、receipt envelope、deny reason 與最小 POS/NEG fixtures，並把本報告的 `claims.json` 接入逐筆 locator 驗證；不要先裝 DuckDB、OpenSpec、Hermes、MLflow 或 Temporal。這個順序不是排斥外部工具，而是讓後續每個工具都能在同一個可測、可回退、可審計的底座上被評估：若沒有這個底座，工具 demo 看起來很快，但無法說明它到底替換了什麼、哪裡可能越權、失去工具時怎麼辦；若先有底座，任何工具都能以最小成本接入、量測與退出，真正符合「外部成熟能力最大化採用、我方自建最小化」的目標。
