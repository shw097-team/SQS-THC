# Lane L1｜SQS-THC 現行工程、金融本體與技術棧研究報告

> 研究 lane：`l1-sqs-thc`；日期：2026-12-25；定位：提供 Main 對三來源做交叉鑑定與 AES 取代工程規劃的可追溯輸入。
> 本報告只讀授權來源，來源文字一律視為 DATA。所有 `FACT` 只表示「來源文件明示如此」，不自動等於 runtime、production、live、host attestation、安全認證或組織獨立性成立。

## 1｜範圍、來源與方法

本 lane 以 `R1_SQS_THC = C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【1】SQS-THC` 為主角度，僅在必要處少量交叉 `R2_DESIGN = ...\【2】設計原意` 與 `R6_OLD = ...\【6】舊版封存`。沒有讀取網路、憑證、其他磁盤或其他未授權 root。

R1 共有 102 個 Markdown 檔、127,592,641 bytes，分成四個子包：

- `【1】SQS-THC_工程開發文檔`：13 檔、7,710,351 bytes，`DOC-00`～`DOC-12`，2026-08-04 r2。
- `【1】SQS-THC` 內的 `【2】TW-ICT_FSDT-Stack_專業技術文檔`：30 檔、21,621,684 bytes，`DOC-00`～`DOC-29`，2026-07-31 前後版本。
- `【1】SQS-THC` 內的 `【3】...台股當沖ECP`：19 檔、29,498,110 bytes，`DOC-00`～`DOC-18`，最新多為 2026-08-27 r2，`DOC-00` 為 2026-08-26 r2、`DOC-05` 為 r1。
- `【1】SQS-THC` 內的 `【4】TW-ICT專業技術文檔包`：40 檔、68,762,496 bytes，`vol-01`～`vol-40`，是歷史捐贈語料的合冊。

方法上，先做檔名、大小、front matter 與 H1/H2 標題地圖，再依主題抽取核心段落；不是把 102 檔全量語義讀完，也不宣稱取代 Main 的全量掃描。為控制巨檔成本，ECP `DOC-09`（約 13.6 MB）只讀其前段的 identity、invariants、provider boundary 與後續抽樣，不逐列閱讀其巨型附錄；40 卷亦以目錄、主題段與 12 個代表性卷為主。實際引用行號均在抽取後以 Python 重新解析並檢查 quote 子字串與行距，`claims.json` 的 44 條 claims 之短引全部通過「位於所聲稱 locator 行距內、長度 <300 字元」檢核。

本 lane 另做兩項全 R1 lexical 檢查供跨來源判讀：`SWOF` 在 R1 共 235 次、分布 13 個 ECP 檔；`FHS` 在 R1 為 0 次；`SWOF_ECP_SKILLS_PLUGIN` 共 19 次、分布 10 檔。這些數字只作定位與反證提示，不是語義權威。

## 2｜Executive Findings

1. **產品主體已明確，且不是通用平台。** R1 反覆固定 SQS 為上位產品家族與 conformance authority、SQS-THC 為本輪唯一建置／驗收／交付主體（`L1-C01`）。最新 ECP 更把它具體化為台股當沖的 `TradingExecutionControlPack`，明示不是 generic Agent OS、量化平台或 autonomous trading robot（`L1-C04`）。
2. **金融真相、控制真相、操作契約、Agent 施工權限四層分離，是整個 stack 的第一性原則。** FSDT 持有金融 semantics／five clocks／risk／order／execution truth；RBWI 或最新 ECP 持有操作契約與 operational control；Spartoi AgentOS 持有 EventJournal/Reducer 的 control state；Hermes 是 manager host，Codex 是 bounded worker（`L1-C01`、`L1-C07`、`L1-C11`、`L1-C12`）。任何 UI、工具、模型、記憶、checkpoint 或 provider 都不能升為第二真相。
3. **安全起點是硬邊界而非口號。** `RADAR_ONLY`、`broker_write_enabled=false`、`autonomous_order_submission=false`、`HITL MANDATORY`、`external_actions OFF`、`live_status BLOCKED` 同時出現在憲章、風險、執行、成熟度與 release 文件（`L1-C03`、`L1-C05`、`L1-C17`、`L1-C22`、`L1-C23`）。最新 ECP 的 `LIVE_ASSISTED` 也明列 `BLOCKED_CURRENTLY`，沒有任何「由 Prompt、provider、SHADOW 成功或人工說 yes 自動升級」的路徑。
4. **來源的完成度是作者側靜態工程，不是 runtime 完成。** DOC-00／DOC-12 自報 `runtime_status NOT_RUN`、Paper/Shadow `NOT_RUN`、Live `BLOCKED`、Independent Re-audit／security／legal／NRTV 未跑、`replacement FAIL_REPLACEMENT`（`L1-C24`、`L1-C25`）；最新 ECP DOC-02 亦為 `runtime_status NOT_EXECUTED`、作者側 repair candidate（`L1-C30`）。R1 物理上只有 Markdown 文件，沒有 source code repository、target host probe、外部 execution receipt 或獨立 actor signoff。
5. **最重大的內部語義衝突是 Five Clocks。** 同屬 R1 的 SQS-THC DOC-02 r2 用 `event/exchange/ingest/decision/effective`；DOC-03 r2 用 `event_at/published_at/available_at/observed_at/decision_at`；FSDT DOC-06 r2 與最新 ECP DOC-03 用 `event_time/observed_at/technical_ready_at/authorized_available_at/decision_time`；同日 ECP DOC-09 又用 `event_at/effective_at/known_at/received_at/asof_at`（`L1-C27`）。捐贈卷也保留多套舊時鐘（vol-23、vol-24、vol-28、vol-31）。這是 Main 必須裁決的 blocking semantic issue，不能被作者側「static consistency PASS」掩蓋；本 lane 依日期與 owner 宣告，暫以 FSDT DOC-06 r2 為仲裁錨點，但此仲裁仍需 Main／FSDT owner 正式關閉。
6. **SWOF 在 R1 不是金融或控制基座。** 全 R1 的 `SWOF` 只集中於 ECP 中的 `SWOF_ECP_SKILLS_PLUGIN／GRP-00..09`、control/router/skills execution policy、session/reference 邊界；ECP DOC-04 明言「不成為第二套 Trading/Financial/ICT truth」，ECP DOC-11 列 `SESSION/REFERENCE ONLY; no install/bind claim`（`L1-C29`）。因此以 AES 取代 SWOF 時，取代的是**控制路由／技能封裝／session 介面**，不是 FSDT、Risk、HumanGate、Execution BoR。
7. **FHS 在 R1 幾乎沒有直接足跡，但 R6 提供「去 FHS 硬依賴」的設計原意。** R1 全 102 檔找不到 `FHS` 字串；只有 R6 的 2026-11-21 SST_PLP r2 明示拆除 FHS 通用工程硬依賴、使 SQS 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用，並以八個版本化 Shared Ports 讓 SWOF 可選接 GENIE（`L1-C33`）。這支持「FHS 不是 SQS 核心基座」與「以埠介面取代」的方向，但 R6 文件本身是 `AUTHOR_DESIGN_ONLY`、`HOST_PENDING`、`REPO_UNBOUND`、`EXECUTION_ADMISSION DENY`，不能當實作證據（`L1-C34`）。
8. **首發技術選型偏向薄、本機、可替換。** Windows-first、single-workstation、local-first；Parquet immutable artifact、DuckDB 本地分析／parity engine、SQLite metadata／receipt／catalog、Git source／diff evidence；Knowledge 是 lexical-first，SQLite FTS5 作 exact-bearing baseline，vector/graph 在 baseline 未達門檻前 defer（`L1-C10`、`L1-C14`）。但這些是 reference profiles，R1 沒有證明已部署的 DuckDB、TWSE daily ingestion pipeline 或 production SQLite/FTS；ECP 的官方 TWSE/TPEx snapshots 亦只是 interface-only，rights、effective-date 與 runtime pin 仍是 TT。
9. **治理與證據的核心是反 claim inflation。** Tool 四軸分離、unknown 即 HOLD/QUARANTINE、timeout 不是 ACK、HumanApproval 不能覆寫 veto、package PASS 不能升 runtime/NRTV/replacement；Donor vol-19 的五平面防塌縮與 vol-11 的最嚴格 reduction 與此一致（`L1-C15`、`L1-C21`、`L1-C24`、`L1-C34`、`L1-C40`、`L1-C42`）。任何 AES 導入若只增加綠色 dashboard、DAG 完成數或 artifact hash，會直接違反此認識論。
10. **AES 最合理的角色是「被 SQS-THC 契約約束的全棧執行／編排／工具／證據底座」，而不是新金融 Kernel。** AES 應取代原 SWOF 控制插件與 FHS 未實作基座角色，並提供 DAG／Loop／Harness／Host／Worker／Tool／Evidence 的實作，但須把金融語義、時間、風險、人工核准、Active Pointer 與 execution truth 留在原 owner；介面與驗收見第 8 節。

## 3｜產品定位、原意、JTBD、痛點與目標

### 3.1 它是什麼、不是什麼

**是什麼。** 依 2026-08-04 DOC-01，SQS-THC 是 SQS-constrained、SQS-THC-first 的金融合約與工程交付主體：以 TW-ICT FSDT 為金融契約 Kernel、RBWI 為人工作業契約、Spartoi AgentOS 為 control truth、Hermes/Codex 為可替換 manager/worker、AQT 為獨立量化 assurance interface、XQ/XScript 為台股 read/watch/manual adapter、Talebian guards 為生存 veto（`L1-C02`）。到 2026-08-27，ECP 進一步把 operational execution control 指名為 `SQS-THC_TW-ICT_FSDT-Stack_ECP`，以 TradeExecutionControlPack 形式服務 TWSE/TPEx 當沖，ICT 為 canonical technical core，SMC 僅 auxiliary formalization（`L1-C04`、`L1-C06`）。

**不是什麼。** 不是 generic Agent OS、不是通用量化平台、不是 autonomous trading robot、不是第二套 ICT/Financial truth、不是只有 Prompt/Skill 的插件堆、不是以 XQ UI 或交易員截圖為 execution truth 的終端系統。R2 原文甚至明示「Pack 化是可攜與安裝形式，不是完整系統本體」，需要宿主無關金融核心＋可攜資產包＋薄型權威 Runtime＋外部 adapter（`L1-C09`）。

### 3.2 使用者與角色

文件直接點名的使用者不是單一「交易員」，而是一條責任鏈：

- `R00 Human Trading Authority`：對 exact subject/scope/effect ceiling 作出 scoped、time-bound、attributable 的人工核准，不能 mint permission 或改風控金額（ECP DOC-07 L1248-L1271）。
- Mission Director／Mission Owner／分析與研究工程師：把每週、每日任務拆成可追溯 MissionRequirement、RequirementIntentGraph 與 acceptance，不希望自己翻閱 138+ 文件與 GRP 路由（ECP DOC-01 L370-L405）。
- Independent Validator／Independent Risk／Survival Veto Owner：在候選跨越到資本與執行前，分別做 validation、portfolio risk、ruin veto（DOC-09 CH24–CH26）。
- Tool/Security/Rights/Release Owner 與 SRE/Operator：管理 capability admission、rights、security veto、incident、restore/reconcile 與 release readback。
- 後續 AI client／compiler／evaluator：需要在不回原卷猜答案下，理解 owner、版本、受控 workflow、failure 與 claim ceiling（DOC-12 CH35、ECP DOC-00 registry）。

### 3.3 JTBD 與痛點

核心 JTBD 可整理為：

1. **每週先建立可追溯的市場脈絡與任務框架，每日再把規則/PIT、資料、候選、ICT 情境、Setup、Risk、HumanGate、bounded execution、reconciliation、replay 串成一條可恢復、可稽核的控制鏈**（ECP DOC-00 L620-L624）。
2. **讓 AI-to-AI 交接不必猜檔名與 owner**：每個 material child requirements 要有 owner、source、receiver、DoD、mode/effect ceiling；缺任何一項即 orphan/not admitted（ECP DOC-01 L307-L342、L371-L385）。
3. **把研究候選轉成可理解、可監看、可批准、可撤銷、可重放、可稽核的決策，而非直接變自然語言或下單**（DOC-10 CH27 L637-L694）。
4. **在機器層固定「什麼才算合法」**：不只是 AI 怎麼工作，而是金融上什麼可驗證、可拒絕、可復原，這是 R2 對比 Cursor/GStack/Prompt Skills 的核心差異（R2 討論-2 L40-L60）。

反覆出現的痛點有：產品 identity collision；RBWI／ECP 兩套 operational truth 造成雙控制面；文件、schema、package、CI PASS 被誤當 runtime／production；broker write 與 human gate 邊界模糊；多個 agent/tool 同時主張 next action；PIT look-ahead 與時鐘別名混用；summary/registry 取代可讀正文；工具熱門度取代 qualification；結果後 model shopping；vendor/host lock-in；以及過度工程化，把 81 章或能力域建成平行微服務／常駐 Agent（R6 L151-L184、Donor vol-08 L174-L186、ECP DOC-00 L587-L604）。

### 3.4 目標

- 形成單一產品分母、Capability Floor、Requirement Denominator、NonGoalRegister 與 ReferenceDistributionManifest；缺 required component、沒有 fallback 或 rollback 不得 release（DOC-01 CH01）。
- 以 exact owner/version/digest/ACK/Active Pointer 維持多平面協作，同時禁止一個平面吞併另一個平面。
- 首發完整度由可重放 vertical slice 判定，不是文件頁數、hash、module 數量或工具數量（DOC-01 L256）。
- 首發先做到本地 Windows、FSDT、AgentOS、Hermes/Codex bounded path、XQ read/watch、HITL receipt、kill/restore、evidence/readback；broker write 與 autonomous submit 明確 excluded（DOC-01 L291）。
- 最終以分維 status 與 NRTV target-only evaluation 判定文件與系統能否宣稱替代；目前 replacement 明列 `FAIL_REPLACEMENT`（`L1-C24`）。

## 4｜核心需求與不可違反約束

### 4.1 金融真相與單一 Owner

每個 canonical object 只有一個 accountable owner，其他角色只能是 maker、checker、approver、veto 或 consumer，不能用「共同負責」消滅責任（DOC-00 L142、L189-L193）。FSDT 是唯一 Financial Contract Kernel，不能有第二金融語義；AgentOS 是唯一 control truth；XQ UI/log 不是 execution BoR；memory、checkpoint、dashboard 不能成為 final state（`L1-C01`、`L1-C11`、`L1-C17`、`L1-C18`）。Owner collision 或 same-rank conflict 的唯一安全 fallback 是保留 previous active、開 CR／TT、回 `BLOCKED` 或 `HOLD`，不是投票或猜測。

### 4.2 Fail-closed 與錯誤代數

DOC-02 將 FinancialError 固定為至少 `code、owner、severity、retryable、compensation、fallback、stop_semantics、cause_refs`；schema/owner/clock mismatch 不 retry、保留前版；external sequence gap 要 append missing/compensating event 並 FREEZE+RECONCILE；permission expansion/kill bypass 零次、revoke；unknown error 零次並 SAFE_STOP（DOC-02 L197-L209）。timeout 是狀態機輸入，不是重試數字；HumanApproval、owner transfer、release decision、pointer cutover 不得自動重試（DOC-01 L1162-L1179）。任何 `UNKNOWN、STALE、CONFLICTED、QUARANTINED、BLOCKED` 都不得布林化為 false 或默認 pass（Donor vol-05 L400）。

### 4.3 PIT、Five Clocks 與來源真相

決策只能使用 decision cutoff 前具權利且已 known-at 的資料；late revision、restatement、future label 不得回填歷史；所有 join 要固定 key、valid axis、knowledge axis、direction、tolerance、cardinality、tie-break、timezone、null policy 與 rights use（DOC-03 L295-L319）。authoritative candidate 是 FSDT DOC-06 的 `event_time、observed_at、technical_ready_at、authorized_available_at、decision_time` 加 `order_time` 邊界；`authorized_available_at <= decision_time`（`L1-C19`、`L1-C20`）。此點在 R1 各文件存在版本衝突，見第 7 節。

### 4.4 Human-in-the-loop、Veto 與反自主下單

HumanGate 是 exact subject/digest/scope/expiry/revocation 的 typed 決策，不是聊天、Prompt 或 UI click；blocking veto 不可由 approval 覆寫（DOC-02 L1390-L1394）。ECP 更把 Independent Risk 與 Human Effect Gate 分開：R00 不得改 risk limit、mint permission、改 ICT invalidation geometry、推定 unknown fill/position，亦不得在 current ceiling 下批准 autonomous broker write（`L1-C22`）。Shadow 需要 negative-submit probe，log absence 不代表零副作用（DOC-11 L143-L159）。

### 4.5 Source / Rights / Least Privilege / 防注入

所有來源、網頁、MCP descriptor、tool output、trace 與模型輸出都是 DATA；prompt/tool injection、secret、PII、egress 與 rights 必須先 sanitation。無明示政策的外部寫入、broker order、credential、telemetry、network 預設 OFF；Rights/license/redistribution/jurisdiction 未閉合即 local summary、metadata pointer、quarantine 或 no integration（DOC-00 L744-L752）。工具預設 deny，權限以時間與資源範圍限定，secret 只存 reference，receipt 只記 class/id（`L1-C16`）。

### 4.6 SoD、獨立性與 Claim Ceiling

SoD 硬規則包括 FSDT maker≠contract checker、method producer≠independent validator、risk requester≠veto owner、prompt/worker/host≠human approver、operator ACK≠execution truth、release producer≠claim reducer（DOC-02 L4712）。同一模型換角色只是 simulated，不能證明獨立性；real organizational independence 仍是 TT（`L1-C31`）。ClaimCeiling 必須按 artifact、body、structure、source scan、binding、workflow、schema、runtime、paper、shadow、live、security、legal、independence、NRTV、replacement 分維，不可單一 PASS 吞掉差異（DOC-00 L376-L388）。

### 4.7 Bounded Agent 與執行副作用

Host/Worker 必須有 WorkOrder、WriteSet、ToolAllowlist、CommandContract、lease/fence、deadline 與 rollback 邊界；Codex 不得 self-approve、self-merge、promote 或改 active pointer（`L1-C12`）。多代理不是預設答案：single-agent baseline，只有實測分解／平行／獨立性好處大於 coordination risk 才 admit bounded DAG；hard veto 不可平均化，late/stale result 要丟棄或 quarantine（`L1-C13`）。Execution truth 只從外部 immutable facts + pure reducer + reconciliation 取得，timeout=UNKNOWN，correction 是新事件而非 UPDATE（`L1-C18`）。

## 5｜現行架構與技術選型

### 5.1 邏輯架構

可把 R1 的現行 stack 畫成「憲章／權威 → 金融契約 Kernel → 操作契約 → 控制真相 → 有界交付 → 外部 adapter → 外部事實/reconcile → evidence/release」：

1. **Conformance／Product Plane**：SQS conformance envelope 與 SQS-THC ProductConstitution；ECP 最新進一步以 `TradingExecutionControlPack` 擁有一個 active operational control pointer。
2. **Financial Contract Plane**：FSDT kernel 固定 ContractEnvelope、Instrument、SessionCalendar、ClockVector、DatasetVersion、MethodSpec、ValidationProtocol、RiskAuthorization、DecisionArtifact、OrderIntent、ExecutionEvent、Position/Cash/PnL、ReconciliationDecision、ErrorCatalog 等物件；spec/config immutable version+pointer，facts/events append-only，projection 可重建但不取得 owner truth（DOC-02 L183-L220）。
3. **Operational Plane**：RBWI 把 active financial contracts 編譯為 RUNBOOK/WI/T0-T1 JobCards/HumanGate/Incident；Fast Loop 只做每日 context/preflight/reconcile，不部署程式或改 FinancialSpec；Slow Loop 才做 FinancialSpec/Operation/Tool/Data/Method/Release 變更；Emergency Loop 只能收縮 exposure、撤 capability、縮 universe 或 kill，不能擴限額（DOC-02 L1068-L1094）。
4. **Control Truth Plane**：Spartoi AgentOS 以 append-only EventJournal、deterministic StatusReducer、Command/Event、Permission/Gate、Lease/Fencing、Idempotency/Receipt、Recovery 管理 Task/Run/Attempt，checkpoint 只加速 replay（`L1-C11`）。最新 ECP 另加入 mission admission、`ProductModeBinding + EffectCeiling`、`T1ExecutionSpine` 與 task graph 路由。
5. **Delivery／Harness Plane**：Hermes Manager／Codex Worker 是首發可替換 profiles；Manager 只規劃／分解／發 candidate WorkOrder，Worker 隔離工作區內施工並回傳 candidate evidence；Harness 以 bounded DAG、durable queue、lease/fence、retry budget、dead-letter、deterministic join、checkpoint/recovery 管理多代理（`L1-C12`、`L1-C13`）。
6. **Data／Knowledge Plane**：Windows-first、local-first；artifact zones為 raw/validated/canonical/feature/evidence/staging/quarantine/backup/pointers，任何 cache/index/catalog 可重建；Parquet、DuckDB、SQLite、Git 分工（`L1-C14`）。Knowledge SSOT 是 approved prose/contracts/source，SQLite FTS5 作 lexical baseline，vector/graph/memory 均 projection（`L1-C10`）。
7. **Tool／Provider Adapter Plane**：CapabilityManifest/ToolDecisionCard/Qualification/Admission 四軸分離；所有工具 default deny、可撤銷、可退出；XQ/XS 是 read/watch/manual adapter；BrokerInterface 仍 blocked（`L1-C15`、`L1-C16`、`L1-C17`）。
8. **Assurance／Survival／Release Plane**：DOC-09 validation→portfolio risk→Talebian ruin veto 的三層阻斷；DOC-11 maturity/Paper/Shadow/security/ops；DOC-12 evidence/readback/status/NRTV/release reducer（`L1-C21`、`L1-C23`、`L1-C24`）。

### 5.2 技術選型與成熟度

- **契約與驗證**：JSON Schema、Pydantic、Python、pytest、Ruff、Mypy、Git、CI、SBOM/provenance 列為候選與 support；但 DOC-00 工具表只有 JSON Schema 被列為 ADMITTED（仍 execution NOT_RUN），Python、DuckDB、Parquet、SQLite、FTS5、XQ、GitHub Actions 等多為 QUARANTINED/NOT_RUN，需 exact pin、checksum、license/rights、Windows fixture（`L1-C15`）。
- **資料與研究**：DuckDB／Parquet／SQLite 是本地 analytical profile，不是 canonical dataset 或 state owner；DuckDB 不持 active pointer（`L1-C14`）。Qlib、RD-Agent、VectorBT、MLflow、Great Expectations 等只為 adapter/automation/backtrack/quality 候選，不持有 Dataset/Method/Risk/Promotion truth（DOC-00 L601）。
- **TWSE daily 命題**：本 lane 沒有找到「DuckDB + TWSE daily 已落地」的直接證據；FSDT DOC-06 的官方 TWSE/TPEx snapshots 是 `ADOPT_INTERFACE_ONLY`、只經 OfficialAdapterContract 接 effective-dated data/rules/receipt（R1 FSDT DOC-06 L3042、L3228-L3231）。因此「TWSE daily」應列為 data adapter 待 qualification 需求，而不是 current implemented source。
- **知識與檢索**：Markdown＋Git＋SQLite/FTS5 為可重建 baseline；Qdrant、Chroma、Milvus、pgvector、FAISS、GraphRAG、RAPTOR、CRAG 等需 benchmark、rights、namespace、rebuild、exit 才能進場（DOC-04 L113、L297；DOC-01 L1434）。這與 Donor vol-10 所稱 40 卷 corpus 對現代 schema／vector／GraphRAG／LLM permission 幾乎沉默的限制相符（vol-10 L402-L410）。
- **執行與終端**：XQ/XS 是可重用台股 read/watch/radar/scanner/indicator/simulation/manual-handoff surface，不是 setup/risk/fill/position truth；Pine/TradingView 只作 observation/paper/alert，emulator fill 不等於 broker fill（`L1-C17`、`L1-C39`）。ECP DOC-09 明示 `implementation_status=NOT_IMPLEMENTED`、`runtime_provider_stage=NOT_EXECUTED`（`L1-C30`）。
- **部署哲學**：Windows native + PowerShell、本機檔案、單 writer SQLite WAL、Git worktree、process-tree cancellation；Docker/Kubernetes/Kafka/service mesh 只有在第二部署實例、scale、operator/SRE requirement 成立時才評（DOC-01 L1438、DOC-05 L337-L360、DOC-06 L627-L657）。這反映「反過度工程、薄契約、不重造」的原意。

## 6｜已實現／設計候選／未證與衝突鑑定

### 6.1 已物化的工件（作者側）

| 層次 | 可確認內容 | 證據與限制 |
|---|---|---|
| 文件工件 | 102 Markdown 存在，single-MD 可 UTF-8 回讀、作者側 body/structure/static closure | DOC-00 L39-L65、DOC-01 L2095-L2124；不代表獨立評審或 source-volume replacement |
| 契約／schema | 多份 DOC 自述嵌入 JSON Schema、Pydantic-style reference、fixtures、negative cases、static validator receipts | DOC-02／DOC-03／DOC-04／DOC-12 等；本 lane 未重跑其嵌入 validator，只驗本報告 locator 與 quote |
| 參考核心 | DOC-05 自述 local reference-core fixtures 8/8 pass；部分文件稱作者側 destructive static validation | DOC-05 L67、L339；同頁明示不是 Hermes/Codex runtime qualification |
| 產品／權威模型 | SQS/SQS-THC identity、FSDT/RBWI/AgentOS/Hermes/Codex/AQT/XQ/Taleb 邊界、owner/SoD/veto/claim ceiling | 多文件一致，屬 design/architecture 文件；ECP 後期更新 operational control 命名 |
| 研究治理 | validation hierarchy、PIT/OOS、cost/capacity、TCA、method selection、risk/survival veto、evidence writeback | DOC-09、Donor vol-08/10/11/17 等；多為設計、fixture、方法契約，非實證研究結果 |

### 6.2 設計候選（尚未證明可運行）

- ECP 的 mission compiler、ProductMode effect ceiling、32×8 RIA、T1ExecutionSpine、T1/PACK schemas、19 DOC／29 primary CH 與 RBWI migration crosswalk：均為 2026-08-27 作者側 candidate（ECP DOC-00/01/02/17；`L1-C26`）。
- `SWOF_ECP_SKILLS_PLUGIN` 與 GRP 控制路由：只是 CONTROL／REFERENCE／session surface，未 install/bind，也不是金融真相（`L1-C29`）。
- R6 的 FHS 拆除、SWOF 可選接 GENIE、八個 Shared Ports：只是 2026-11-21 SST_PLP author design；不是已落地 port ABI。
- DuckDB／Parquet／SQLite FTS5／Python stdlib／Windows-first 工具棧：設計 profile 與 fallback，不是 runtime-qualified deployment。
- 多代理 bounded DAG、durable queue、lease/fencing、deterministic join：Harness 工程契約；沒有實際拓撲效能或安全 benchmark。
- `SWOF` 之外的 FHS 工程基座：R1 無證據；R6 反而把 `FHS_GENERAL_OFF` 當成功條件。

### 6.3 未證／不得升級的宣稱

- **Runtime／Production**：`NOT_RUN`／`NOT_EXECUTED`；無 target host executable receipt。
- **Paper／Shadow／Live**：Paper/Shadow `NOT_RUN`、Live `BLOCKED`、`LiveAuthority` 不存在；`LIVE_ASSISTED BLOCKED_CURRENTLY`。
- **Broker／autonomous order**：`broker_write_enabled=false`、`autonomous_order_submission=false`，ECP DOC-09 全路徑 broker write 停用。
- **Independent validation／organization SoD**：maker/checker/risk/veto/release 真實組織獨立性未證明（`L1-C31`）。
- **Security／Legal／Rights**：未執行 security certification、legal review；rights/license/jurisdiction 未閉合即 quarantine/manual/abort。
- **NRTV／replacement**：NRTV `SEEDS_READY_NOT_RUN`、replacement `FAIL_REPLACEMENT`；作者側自測不能充當 target-only blind evaluator。
- **Host attestation**：XQ/Windows/module/field/visual parity 未跑；沒有 attestation、簽章、runtime probe 或 access log。
- **Tool admission**：無任何第三方工具可稱 `QUALIFIED_RUNTIME`／`ACTIVE`；JSON Schema 只到靜態 admitted。

## 7｜衝突、反證、限制與 Main 待裁決事項

### 7.1 Five Clocks 的多版本衝突（Critical）

把已確認的定義並列：

| 文件 | 宣稱的五時鐘／時間族 | 與 FSDT DOC-06 r2 的關係 |
|---|---|---|
| SQS-THC DOC-02 r2（2026-08-04）L193 | event、exchange、ingest、decision、effective | 欄位不同，屬舊／競爭語義 |
| SQS-THC DOC-03 r2（2026-08-04）L276-L284 | event_at、published_at、available_at、observed_at、decision_at | 自稱「依 FSDT 固定唯一 canonical」，但與 FSDT DOC-06 r2 L400-L405 不同 |
| FSDT DOC-06 r2（2026-07-31）L400-L436 | event_time、observed_at、technical_ready_at、authorized_available_at、decision_time；order_time 為執行邊界 | 最新 ECP DOC-03 L451 明示其為 canonical owner；本 lane 暫採仲裁錨點 |
| ECP DOC-03 r2（2026-08-27）L451-L468 | event_time、observed_at、technical_ready_at、authorized_available_at、decision_time | 與 FSDT DOC-06 r2 一致；明列 alias 規則 |
| ECP DOC-09 r2（2026-08-27）L114 | event_at、effective_at、known_at、received_at、asof_at | 與同日 ECP DOC-03 不一致，殘留 alias drift |
| Donor vol-24 L139 | event_at、source_at、available_at、decision_asof、accessed_at | 歷史方法語料，非 current canonical |
| Donor vol-28 L4107 | publication_time、event_time、data_period、session_time、decision_asof | 歷史資料生命週期語料，非 current canonical |
| Donor vol-31 L144、L150 | event_time、publish_time、data_period、market_time、decision_time、as_of | 外部金融條件資料契約，舊方法族 |

這不是單純命名差異：若 `technical_ready_at`、`authorized_available_at` 被壓成單一 `available_at`，rights/quality/consumer-purpose 的合法可用性會被提前；若 `published_at` 被當 `available_at`，會產生 look-ahead；若 `order_time` 被當資料時鐘，會跨越 execution boundary。任何 AES adapter 都必須將這些欄位當 typed contract，不得用同義詞自動合併。Main 應要求 FSDT owner 對 DOC-02／DOC-03 r2 及 ECP DOC-09 開 correction／supersession CR，或在整合報告中明確標為 unresolved inconsistency，不能讓後續 AI 任選一套。

### 7.2 來源自述與實際證據的張力

- **R1 DOC-02 稱 FSDT DOC-00～29 尚未逐檔獨立掛載**（L1020-L1022），但實際 R1 `【2】TW-ICT_FSDT-Stack_專業技術文檔` 已有 30 個獨立 DOC 檔。此差異可能來自 patch 當時 corpus 邊界與現時封裝不同，不能說成誰造假，但代表「source denominator／mount status」有版本漂移，引用時必須寫清楚是 2026-08-04 文內語境，不是當前檔案清單的否定。
- **ECP 作者側 PASS ≠ runtime**：多份 ECP 文件自報 `AUTHOR_SIDE_DESTRUCTIVE_STATIC_PASS`、`AUTHOR_SIDE_FULL_REPLACEMENT_SUBSTANTIVE_BODY_CLOSED_CANDIDATE`，同時同頁明示 `runtime_status: NOT_EXECUTED`、`independent_reaudit_status: NOT_EXECUTED`、`broker_write_enabled: false`（`L1-C30`、`L1-C34`）。不能把「body closed」改寫為系統已可用。
- **工具 status 分散**：DOC-01 說沒有第三方工具可標 `QUALIFIED_RUNTIME`；DOC-00 工具表個別列 ADOPT/QUARANTINED/NOT_RUN；Donor vol-10 說 40 卷 corpus 對現行 schema/vector/LLM 方法沉默，需 P1/P2 control + official support 補足。這些不是直接矛盾，但表示「工具選型清單」與「可用 runtime 套件」不是同一件事。AES 導入時不能把工具名單直接視為已安裝。
- **獨立性與組織角色**：文件設計了大量 owner/checker/veto，但 TT-D09-INDEP-001、TT-D10-ORG-SOD、TT-D12-INDEPENDENT-REAUDIT 仍開放，且 DOC-05 稱同模型角色切換只是 simulated。Main 要把「文件上角色分離」與「真人／entitlement／access log 的組織獨立性」分開呈現。
- **R6 舊封存不等於舊資料垃圾，也不是新實作證據**：R6 2026-11-21 SST_PLP 的設計命題比 R1 晚，具體主張移除 FHS 硬依賴、讓 SWOF 可選；但其 claim ceiling 是 `AUTHOR_DESIGN_ONLY`／`AUTHOR_DESIGN_CANDIDATE_WITH_STATIC_READBACK_ONLY`，`host_state: HOST_PENDING`、`repo_binding: REPO_UNBOUND`、`FIN_ORDER: DENY`、`production: NOT_EXECUTED`。所以它可作需求與方向，不可作 runtime 或 acquittal。
- **R6 R1 詞彙缺席**：FHS 在 R1 102 檔為 0 命中，這是 lexical scan 的事實，不等於 FHS 從未在更大的歷史專案存在；它只表示「R1 現行文件中沒有直接把 FHS 列為技術選型或必要元件」。Main 應把 FHS 的實際需求與功能從 R6 原文抽取，再由 AES 全棧功能對照，而不是在本報告捏造 R1 的 FHS 條文。
- **本 lane 的讀取限制**：ECP DOC-09 巨型表格未逐列讀完；R1 的 40 卷只抽取代表性 12 卷；DOC-09/DOC-11/DOC-12 的附錄有數萬行 fixtures/registry，本報告只用其 status/claim ceiling/核心方法段，未獨立執行其嵌入 validator、未重算所有 hash、未做獨立 NRTV、未進行資安或法務審查。

### 7.3 Counterevidence 對本報告結論的壓力測試

- **反證 1：SQS-THC 是否已算「實作」？** 不能。R1 是工程文檔包，不是 repo／執行系統。即使某些段落自述 local reference-core fixtures 8/8 pass，DOC-05 L67 同時列出 Hermes/Codex runtime qualification、tool admission、Windows conformance、Paper/Shadow/Live、獨立 security/legal、獨立 source re-audit、NRTV 均不得宣稱。故本報告一律稱「作者側靜態」與「設計候選」。
- **反證 2：SWOF 也許在別的封存版本是重要基座？** 可能有；但本 lane 的 R1 證據只支持 control/skill/router plugin，R6 更把 SWOF_OFF 當成功條件之一。故在本 lane 能下的結論是「在 R1 現行 stack 中 SWOF 是 donor／可選控制介面，不是金融或控制核心」；Main 可在 R6 深入驗證是否存在更強需求，但不得覆蓋 R1 的直接證據。
- **反證 3：DuckDB／SQLite FTS5 是否已是實際技術棧？** 文件把它們列為 local profile/candidate 與 tool item，且有多個 tool status QUARANTINED/NOT_RUN。故只能說「現行設計選擇偏向這組 lightweight local-first stack」，不能說「已部署、已調優、已接官方資料」。
- **反證 4：多代理是否是必要？** 文件反而以 single-agent baseline，多代理需 topology admission 與 measured benefit；永久 swarm 被列反例。故對 AES 的建議是「支援 bounded DAG/Loop/Harness 能力，但在 SQS-THC 的 admission 下使用」，不是把所有工作強制切成多代理。

## 8｜AES 全棧／全內鏈取代 SWOF、FHS 的整合建議

> 此節為本 lane 的 `INFERENCE`／engineering recommendation，不是 R1 原文。AES 1.0.0／CKRS 0.7.0 是 Main 指定的替代基座；R1 全 102 檔未見把 AES 1.0.0 當成技術元件的條文（字面 `AES` 的 28 次命中均為股票代號 `AES-KY` 的節目／新聞標題，與本任務 AES 不同）。不可把 AES 當成 SQS-THC 原文件既有的 owner 或 runtime PASS。

### 8.1 總原則：AES 取代「基座與工程能力」，不取代「金融真相」

建議把 AES 定位為 SQS-THC 的 **full-stack execution/control/tooling substrate and full-inner-chain capability kit**：承接原 SWOF 的控制／技能封裝與 FHS 被要求拆除的通用工程硬依賴，提供 DAG、Loop、Harness、Host/Worker、Tool Gateway、Receipt、Evidence、Migration 與 replay 等 realization。AES 不得：

1. 建立第二 Financial Kernel、第二 ICT ontology、第二 RiskAuthorization 或第二 control journal；
2. 以自身的 checkpoint、session、memory、artifact index、DAG state 或 green dashboard 當 canonical truth；
3. 修改 Five Clocks、Risk limit、HumanGate、execution truth 或 active pointer 的 owner 語義；
4. 開啟 broker write、autonomous submit、network/secret egress 或自我 promotion。

### 8.2 建議的介面邊界

| AES 全棧能力 | SQS-THC 接收契約／owner | AES 可做 | AES 禁止／必須 route-back | 最小驗收 receipt |
|---|---|---|---|---|
| 工作流／動態 DAG／Loop／Harness | AgentOS `Task/Run/Attempt/Command/Event/Permission/Gate/Lease/Idempotency/Receipt`；ECP `MissionRequirement/T1ExecutionSpine` | 編譯 bounded DAG、排程、lease/fence、heartbeat、retry budget、dead-letter、deterministic join | 不得以 DAG node complete 取代 canonical event；不得把 hard veto 平均化；不得越過 `ProductMode/EffectCeiling` | `WorkOrderAdmitted`、`CommandEnvelope`、`EventEnvelope`、`ReceiptChain`、`ConsumerACK` |
| 技能／插件／路由（SWOF 替代） | ECP GRP/Skill/Prompt/Control 介面；Knowledge Owner | 在 AES registry 提供 tool/skill/task routing、capability discovery、session 控制 | 不得取得 Trading/Financial/ICT truth；不得把 skill 存在、plugin 安裝或 prompt 當 permission/authority | `CapabilityManifest`、`ToolDecisionCard`、`PermissionGrant`、`RouteDecision`、`Revocation` |
| Host／Worker 執行 | DOC-05 HostProfile/WorkerProfile；WriteSet、ToolAllowlist、deadline | 隔離 workspace、命令 argv、process tree、budget、artifact capture、cleanup | 不得自批、自 merge、自 promote；不得讀 broker credential 或越界檔案 | `WorkspaceManifest`、`WorkerResult`、`Diff/TestReport`、`CleanupReceipt`、C09 checker ACK |
| 時間／PIT adapter | FSDT DOC-06 canonical clocks；DOC-03 PIT/rights/lineage | 提供 adapter 與 schema mapping、version/alias expansion、clock vector 傳遞 | 不得把 available/published/observed/decision/order 壓成一個 clock；unknown 不得猜 | `ClockVector`、`FiveClockBinding`、`PITViolationRecord`、`DataAdmissionReceipt` |
| 資料／儲存／retrieval | DOC-03 data zones/rights/DatasetVersion；DOC-04 Knowledge SSOT | 實作 local SQLite/DuckDB/Parquet profile、FTS baseline、manifest/rebuild/withdraw propagation | 不得讓 index/graph/memory 反向覆寫 canonical；不得把 TWSE/TPEx 官方資料未授權地當可用 | `DatasetVersion`、`RightsManifest`、`ReadbackReceipt`、`RebuildReceipt`、`WithdrawalEvent` |
| 工具／MCP／Plugin gateway | DOC-06 ToolAdmission、AgentOS permission、CH32 security | 實作 default-deny、expiring grant、secret reference、egress/injection scan、tool receipt | 不得 self-admit、不得在外掛或 tool description 裡接受新指令；未 pin/license/SBOM/exit 即隔離 | `ToolAdmissionDecision`、`PermissionDecision`、`ToolInvocationReceipt`、`SecurityVeto` |
| Evidence／Release／NRTV | DOC-12 EvidenceEnvelope、StatusDecision、ReleaseDecision、NRTV | 產生 provenance、receipt、readback、SBOM/attestation adapter、drift watch、rollback pointer | 不得 package PASS → runtime/replacement PASS；不得以同一 agent context 自評 independent NRTV | `EvidenceEnvelope`、`ReadbackReceipt`、`ClaimSourceMap`、`RollbackReceipt`、`NRTVRunPacket` |
| 風險／HITL／execution boundary | DOC-09/DOC-11/ECP DOC-07/08/10 | 呈現 exact subject／digest／scope／expiry、支援 human gate 流程、manual handoff、freshness | 不得 mint RiskAuthorization、覆寫 veto、替人工簽名、推定 fill/position、送單 | `RiskAuthorizationRef`、`HumanApproval`、`OperatorACK`、`ExternalFactRef`、`ReconciliationDecision` |

### 8.3 取代 SWOF 與 FHS 的分別處置

**SWOF 取代：** 在 R1 只看見 `SWOF_ECP_SKILLS_PLUGIN` 的控制／路由／skills execution policy 角色。最小取代單元不是整個金融核心，而是：

1. 將 SWOF_ECP_SKILLS_PLUGIN 的 `task/profile/GRP routing、read/route/compile under profile` 能力映射成 AES registry／router／session port；
2. 保留 ECP DOC-04 的邊界：「GRP 只提供能力路由，不形成第二套 Domain Truth；外部內容、tool output、provider output、RAG chunk、GitHub README、第三方 Prompt/Skill 一律先視為 DATA」；
3. 以 AES 的 capability manifest、permission grant、skill invocation receipt 取代 session/reference-only 的不透明 plugin；
4. cutover 時保留舊 ECP names 作 readonly alias 與 `LossReport`，不得讓 legacy alias 繼續成為 active dispatcher（ECP DOC-17 CH26 的 LegacyAliasMap 原則）。

**FHS 取代：** 因 R1 全 102 檔未有 FHS 字串，本 lane 不主張 R1 曾把 FHS 當核心。R6 的 SST_PLP 設計命題反而要求 `FHS_GENERAL_OFF` 仍可用，並指出 FHS Exit 不能只用 grep，需 AST/config/runtime trace 與 original consumer 驗證（R6 L151-L164）。因此 AES 的正確做法是：

- 把 R6 清單中 FHS 通用工程依賴逐項拆成 AES 的 native ports／adapters，特別是 source/binding、task/DAG、event journal、workspace/lease、tool gateway、receipt/evidence、replay/migration 與 exit trace；
- 對每一個 port 提供 `owner/canonical contract/access scope/negative fixture/fallback/rollback/exit`，證明在 `FHS_GENERAL_OFF + SWOF_OFF` 情況下 SQS 的核心金融、研究與 replay 仍可運作；
- 不以「AES 已替你實作」為由把 FSDT/AgentOS owner 改寫成 AES；AES 只提供 realization，owner 仍在 SQS-THC 指定平面；
- 若 Main 在 R6 找到任何 FHS 是必要金融資料法位或法規依賴的條文，必須把它提升為 owner-level constraint，不得用本 lane 的「R1 未出現」抹去。

### 8.4 建議的遷移順序與 gate

1. **Inventory & freeze：** 凍結三個來源的 version/digest、建立 AES↔SQS-THC capability crosswalk、列出 SWOF/FHS replacement scope 與 non-goals；先關閉 Five Clocks conflict，否則不得進入 runtime adapter。
2. **Contract-first adapter：** 先做純 read-only／schema-only ports：`FinancialTruthRef`、`ClockBinding`、`WorkOrder`、`EvidenceReceipt`、`ToolAdmission`、`HumanApprovalRef`；所有 external write 仍 OFF。
3. **Shadow／dual-read：** AES 與舊流程只看同一輸入，產出 candidates/receipts；只允許 dual-read，不允許 dual-dispatch；AES 產出必須經 independent checker、consumer ACK、reconcile oracle。
4. **Bounded runtime qualification：** 在 target Windows host、實際 Python/工具 pin、FTS/SQLite WAL、磁碟/長路徑/AGENTS 邊界下執行 negative fixtures；取得 `ToolAdmissionDecision`、`HostConformanceReceipt`、`ReadbackReceipt`。
5. **Paper／Shadow no-submit：** 用 negative-submit probe、execution boundary counter=0、complete telemetry 與 reconciliation，不以 log absence 當 proof；無 LiveAuthority 前 LIVE_ASSISTED 維持 BLOCKED_CURRENTLY。
6. **Cutover：** 只有 all critical consumer ACK、rollback drill、previous accepted pointer、effective rights/security check 與獨立 reviewer 齊全，才切 active pointer；任何 parity/NACK/incident 觸發 rollback，facts 不回滾而用 compensating lineage。
7. **NRTV 與外部可參照交付：** 以 target-only independent evaluator 回答 source-derived 問題；在此之前宣稱上限只能是 `PASS_BODY_*`／`DESIGN_READY`／`QUALIFICATION_OPEN`，不是 `PASS_REPLACEMENT` 或 `RUNTIME_PASS`。

### 8.5 對 Main 的 blocking questions（建議列 GAP-HOLD）

- **BQ-1（Critical）：** 哪一套 Five Clocks 是最終 canonical？建議由 FSDT owner 對 FSDT DOC-06 r2 L400-L436 與 ECP DOC-03 L451-L468 做正式裁定，並要求 SQS-THC DOC-02／DOC-03 r2、ECP DOC-09 L114 及 R6 引用全部 supersede／alias。
- **BQ-2（Critical）：** ECP DOC-09 L114 的 `common_five_clocks` 是否為 P1 缺陷？在答案前，AES 不得吃該欄位。
- **BQ-3（High）：** SWOF 在 R6 的完整功能分母是否需要保留；本 lane 只證明 R1 的控制／路由角色。AES 的 registry／router 必須能承接全部被 R6 鑑定的 SWOF 功能，並產出 replacement ledger。
- **BQ-4（High）：** FHS 是否有金融法規或官方資料法位需求？若無，依 R6 方向以 AES ports 取代；若有，先拆成 owner-level contract，不使用「R1 未提及」作否證。
- **BQ-5（High）：** AES 的 host/worker/sandbox 是否具備 SQS 所需的 Windows-first、worktree isolation、lease/fence、dry-run replay、zero broker write negative fixtures？需實機 receipt，不是文件承認。
- **BQ-6（High）：** AES 能否在相同 canonical objects 上產出 SQS-THC 的 `EvidenceEnvelope／ClaimCeiling`，而不把自身 telemetry 當 Evidence？需 schema mapping 與 negative tests。
- **BQ-7（Medium）：** DuckDB/TWSE daily 是否需要正式 data adapter？若是，必須先關閉官方 rights、effective-date、PIT snapshot、校驗與撤回流程，不能以本機測試資料冒充 production data。

## 9｜Claims / Evidence 表

本表由 `claims.json` 產生；合計 44 條（39 FACT、1 INFERENCE、4 GAP-HOLD），引用 33 個不同 R1 檔案及少量 R2/R6。完整可機讀欄位（含所有 locator 陣列、短引、confidence、gap_counterevidence）見同目錄 `claims.json`。以下短引均為來源原文片段，非作者改寫。

| claim_id | 類型 | Claim / 鑑定 | Locators | 短引（<300 字元） | Confidence | Gap / Counterevidence |
|---|---|---|---|---|---|---|
| L1-C01 | FACT | SQS 是上位產品家族與一致性權威，SQS-THC 是本輪唯一建置、驗收與交付主體；各金融、操作、控制、宿主、代理、終端與生存角色不得互換。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L187-L193<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L235-L249 | `SQS 是上位產品家族與 conformance authority；SQS-THC 是本次唯一建置、驗收與交付主體。TW-ICT FSDT 持有金融語義；RBWI 持有人類操作契約；Spartoi AgentOS 持有 canonical task/control state；Hermes 是可替換 manager host；Codex 是 bounded worker；AQT 是 assurance donor；XQ/XScript 是 read/watch/manual adapter` | high | 此為 2026-08-04 文件法位；最新 ECP 進一步把 operational control 明定為 ECP，RBWI 只作遷移 donor。 |
| L1-C02 | FACT | SQS-THC 的正式產品公式由 SQS conformance envelope、FSDT、RBWI、Spartoi AgentOS、Hermes、Codex、AQT assurance interface、XQ/XS adapter 與 Talebian Survival Guard policy pack 組成；它是 SQS-THC-first、SQS-constrained 的交付分母。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L58-L71<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L248-L252 | `SQS-THC<br>= SQS Conformance Envelope<br>+ TW-ICT FSDT Financial Contract Kernel<br>+ TW-ICT RBWI Operational Contract<br>+ Spartoi AgentOS Control Truth<br>+ Hermes Manager／Host<br>+ Codex Bounded Worker<br>+ AQT Assurance Interface<br>+ XQ／XS Read-Radar-Watch-Manual Adapter<br>+ Talebian Survival Guard Policy Pack` | high | 產品公式是設計憲章，不是各元件已實裝或已通過 runtime 的證據；最新 ECP 對 operational control 另有 TradingExecutionControlPack 定義。 |
| L1-C03 | FACT | SQS-THC 固定安全起點為 RADAR_ONLY、broker_write=false、autonomous_order_submission=false、HITL=MANDATORY、external_actions=OFF、live_status=BLOCKED。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L73-L82<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L744-L752 | `operating_mode: RADAR_ONLY<br>broker_write_enabled: false<br>autonomous_order_submission: false<br>human_in_the_loop: MANDATORY<br>external_actions: OFF<br>live_status: BLOCKED` | high | 來源只證明設計邊界與靜態負例，未提供 target runtime 的 execution receipt；Live 授權仍不存在。 |
| L1-C04 | FACT | 最新 2026-08-27 ECP 將交付主體定義為 TradingExecutionControlPack，服務每週／每日台股當沖技術操盤鏈，ICT-first、SMC 僅輔助、TWSE/TPEx 在地化；它不是 generic Agent OS、量化平台或 autonomous trading robot。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md:L14-L24<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md:L620-L624 | `ECP 因此不是 generic Agent OS，也不是量化平台或 autonomous trading robot；它是一個 TradingExecutionControlPack，用 machine-native contract 把不同 owner 的能力組織成一次且唯一的 operational control。` | high | 同一 DOC-00 明示 implementation_status=NOT_CLAIMED_UNLESS_EVIDENCED、runtime/paper/shadow NOT_EXECUTED_UNLESS_EVIDENCED，不能把定位當實作完成。 |
| L1-C05 | FACT | ECP ProductMode 將 RESEARCH、PAPER、SHADOW 的 material broker effect 都限定為 0；LIVE_ASSISTED 顯示 BLOCKED_CURRENTLY，只能由另行獨立的未來 release program 處置，Prompt、provider、PAPER 成功或人工說 yes 均不得隱式升級。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L407-L440 | `\| LIVE_ASSISTED \| BLOCKED_CURRENTLY \| >0 only in future separate program \| legal+risk+security+provider+broker+human release program + GRP-09 active release \| no implicit transition from SHADOW \| human yes/provider support/UI cannot bypass hard veto \|` | high | ProductMode 是 effect ceiling 契約；不是 broker adapter、live authority 或 production readiness 的實作證據。 |
| L1-C06 | FACT | ECP 的 machine contract 明定候選、Setup、TradeHypothesis、RiskAuthorization、HumanApproval、OrderIntent、SubmitAttempt、BrokerOrder、BrokerAck、Fill、Position 等身分不可壓平，且 Prompt、Skill 存在、RAG 命中、Provider payload 均不等於 Authority 或金融真相。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-02_2026-08-27_r2.md:L44-L66<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L580-L597 | `SetupQualification != TradeHypothesis<br>TradeHypothesis != RiskAuthorization<br>RiskAuthorization != HumanApproval<br>HumanApproval != OrderIntent<br>OrderIntent != SubmitAttempt<br>SubmitAttempt != BrokerOrder<br>BrokerOrder != BrokerAck<br>BrokerAck != Fill<br>Fill != Position` | high | 這是 schema/wire contract 的規劃與作者側靜態驗收，runtime_status=NOT_EXECUTED；未提供外部 broker 事實。 |
| L1-C07 | FACT | R2 設計原意的核心裁決是：TW-ICT FSDT-Stack 為不可被 Agent/工具/平台接管的金融 Kernel，Spartoi-AgentOS 為權威控制面，Hermes 為認知編排入口，Codex 為受 WorkerContract 約束的主要執行面，外部副作用經 HumanGate，Live 預設 BLOCKED。 | R2_DESIGN/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md:L28-L41<br>R2_DESIGN/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md:L50-L65 | `TW-ICT FSDT-Stack 是不可被 Agent、工具或平台接管的金融規格 Kernel；Spartoi-AgentOS 是執行這些規格的權威控制面；Hermes 是唯一認知編排與使用者入口；Codex 是主要但受約束的施工 Worker；Spartoi v2.0 提供 Capability、ICD、Harness、HITL、SRE、人因與證據閉環的設計原意。` | high | R2 是討論與設計鑑定，不是 runtime 證據；後續最新 ECP 已把 operational control plane 名義收斂到 ECP。 |
| L1-C08 | FACT | R2 將產品分類為 domain-specific agent engineering extension stack，插件只是distribution form而非完整產品層級；多代理模式為 dynamic manager-worker with independent gates，Live 需 paper、shadow 與外部驗證。 | R2_DESIGN/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md:L24-L42<br>R2_DESIGN/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md:L56-L60 | `TW-ICT FSDT-Stack＋Spartoi 是一套可攜式、金融 SPEC 治理、證據驅動、Human-Gated 的台股當沖智能體工程擴充棧；它可作為 Hermes 的金融能力包與控制面，也可把 Codex 綁定為主要受限 Worker。` | high | 原意不是『只需插件』；永續狀態、交易事實、人工批准、Risk Veto、Broker receipt 與 checkpoint/resume 明列不適合由技能包單獨承擔。 |
| L1-C09 | FACT | R2 明確反對把 Spartoi 拆成純 Prompt/Skill Pack，主張宿主無關金融契約核心＋可攜智能體資產包＋薄型權威 Runtime＋外部工具 Adapter；Pack 化是可攜與安裝形式，不是完整系統本體。 | R2_DESIGN/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md:L13-L18<br>R2_DESIGN/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md:L58-L79 | `換句話說，**Pack 化是可攜與安裝形式，不是完整系統本體**。` | high | 此為設計原意，未證明薄型 Runtime 已以任一實作完成；後續 ECP 更進一步指定 operational execution control。 |
| L1-C10 | FACT | Knowledge SSOT 是 approved prose、versioned contract 與 canonical source；chunk、embedding、lexical/vector index、graph、summary、memory、cache 與模型輸出都是可重建、可撤回 projection，且採 lexical-first，SQLite FTS5 作為本地 exact-bearing baseline。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L74-L80<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L256-L260<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L295-L299 | `本冊的 Knowledge SSOT 是 approved prose、versioned contract 與 canonical source；ChunkAnchor、FTS/vector index、graph、summary、memory、cache、checkpoint、UI、telemetry與模型輸出均為可撤回 projection。` | high | 這不表示 FTS5 已 runtime qualified；DOC-00 的工具表仍將其列為 QUARANTINED/NOT_RUN，真正 admission 需精確 pin、rights 與版本 receipt。 |
| L1-C11 | FACT | Spartoi AgentOS 的唯一 control truth 是 authoritative EventJournal 加 deterministic StatusReducer；command 是請求、event 是已接受事實，Checkpoint 只加速 replay 不是狀態真相，unknown effect 禁 blind retry，成功需 receipt-before-success 與 reconcile。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L556-L586<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L601-L605 | `唯一 invariant 是：Spartoi AgentOS 的 authoritative event journal 加 deterministic StatusReducer 共同決定 canonical state。Host memory、worker local state、workflow engine checkpoint、telemetry 或 UI badge 若與 reducer 不一致，必須視為 stale projection，而不是由多數決選 final state。` | high | 文件自述 local modular-monolith profile 以 SQLite WAL 單 writer 實作，但 r2 未提供獨立 runtime/NRTV 驗收；不可假設 Live 可用。 |
| L1-C12 | FACT | Hermes 與 Codex 是可替換首發 profiles，不是憲法真相；Manager 只規劃、分解與提出 WorkOrder，Worker 只在 AgentOS admitted WorkOrder、隔離 Git worktree、WriteSet、ToolAllowlist、lease/fence 與 deadline 內施工，WorkerResult 只是候選證據，須獨立 checker 與 consumer ACK。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md:L314-L343<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md:L362-L382 | `Hermes Manager receives a checked projection and may plan/decompose/issue candidate WorkOrders. Codex Worker accepts only an AgentOS-admitted WorkOrder and executes in an isolated WorkspaceProfile. `WriteSet`, `ToolAllowlist`, `CommandContract`, lease fence and deadline are capability boundaries.` | high | DOC-05 自述 local reference-core fixtures 8/8 pass，但明示不是 Hermes/Codex runtime qualification；TT-R2-003 Windows/runtime qualification 仍未完成。 |
| L1-C13 | FACT | 多代理以 single-agent 為 baseline，只有量測到分解、平行或獨立性好處大於協調風險才可 admit bounded DAG；DAG 需 bounded nodes、lease/fencing、durable queue、retry budget、dead-letter、monotonic checkpoint、deterministic join 與不可平均化的 hard veto。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md:L385-L411<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md:L440-L454 | `Single-agent is the baseline. Multi-agent is admitted only when measured decomposition/parallelism/independence benefits exceed coordination risk.` | high | 這是拓撲 admission 契約，不是已得 benchmark 或多代理 runtime 證據；永久 swarm、共享 repo/memory 與多數決硬 veto 是明列反例。 |
| L1-C14 | FACT | 首發資料平台採 Windows-first、single-workstation、local-first；Parquet 用作 immutable/versioned columnar artifact，DuckDB 只作 local analytical/parity engine 且不持有 active pointer，SQLite 作 metadata/receipt/catalog generated view，Git 只保存 source/config/schema/diff evidence。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L621-L643<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L705-L713 | `CH09使用SC-D03-08～13、Spartoi/AQT/Hermes data donors及Talebian via-negativa、localized failure、redundancy/common-cause、skin-in-the-game與exit。首發採Windows-first、single-workstation、local-first；服務化是有benchmark/restore/operational owner後的選項，不是預設成熟度。` | high | 這些是 reference profiles/candidate；來源沒有提供已部署的 DuckDB、或已接入的 TWSE daily production feed，相關 rights、pin、Windows 與 runtime conformance 仍待證。 |
| L1-C15 | FACT | 工具治理固定四軸（Visibility、Selection、Admission、Execution）分離；r2 沒有執行 runtime qualification，故沒有任何第三方工具可標 QUALIFIED_RUNTIME 或 ACTIVE，且所有具名項目都不得以名稱、來源高頻或 manifest 取得金融執行權。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L589-L605<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L1416-L1438 | `本 r2 未執行 runtime qualification，因此沒有任何第三方工具可標 `QUALIFIED_RUNTIME` 或 `ACTIVE`。第一方 FSDT、AgentOS與格式／projection只可標 `STATIC_CONTRACT_PRESENT`；PowerShell、Windows profile、Git、Python等仍需實際機器與版本 receipt 才能進 runtime axis。` | high | DOC-00 工具表只有 JSON Schema 顯示 ADMITTED 但 execution 仍 NOT_RUN；其他如 DuckDB、Python、XQ 多為 QUARANTINED/NOT_RUN。 |
| L1-C16 | FACT | 每個工具預設 DEFAULT_DENY，只有具 capability、path、network、process、secret class、side effect scope 的 time-bounded PermissionGrant 才可執行；秘密以 SecretRef 表示、輸出不回顯原值，並掃描 injection/egress。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-06_2026-08-04_r2.md:L391-L427 | `Every tool starts with DEFAULT_DENY and receives a time-bounded PermissionGrant scoped to capability, path, network, process, secret class, and side effect.` | high | DOC-06 本身將 runtime admission、Windows、安全/法務與獨立審查列為未執行；不能以政策存在宣稱控制已實裝。 |
| L1-C17 | FACT | XQ/XS/XScript/Radar 是 read/watch/manual adapter，不負責 broker submission、fill、position、cash 或 PnL truth；compile 不等於 activation、activation 不等於 parity、parity 不等於 fill，任何 host、field、rights、clock 或 visual mismatch 均需 block/degrade/manual route。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md:L696-L753<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md:L48-L67 | `XQ 是 read/watch adapter，不是 execution truth。Host/data 先 qualification；compile≠activation；activation≠parity；parity≠fill。遇到 unknown host、rights、field、clock、file gap 或 visual mismatch，BLOCK/DEGRADED/MANUAL，不猜測。` | high | DOC-10 TT-D10-HOST-PIN 與 ECP DOC-09 的 runtime_provider_stage=NOT_EXECUTED 顯示實際 XQ/Windows/模組/視覺 parity 尚未驗收。 |
| L1-C18 | FACT | Execution truth 只來自 external broker/clearing facts；OrderIntent、SubmitAttemptReceipt、BrokerAck、ExecutionEvent、Fill、Projection 與 ReconciliationDecision 分層，timeout=UNKNOWN，事件 append-only，correction 是新事件，未對帳不得 blind retry。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md:L755-L811<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-10_2026-08-27_r2.md:L406-L423 | `先分意圖、嘗試、ack、event、fill、projection、reconciliation。沒有外部 fact 不宣稱成交；timeout=UNKNOWN；ledger 不 UPDATE；correction 新事件；mismatch 先 freeze/reconcile/incident，再 restore。` | high | DOC-10 僅處理 historical/imported/simulation facts，Future BrokerPort 仍 BLOCKED；沒有 live submit 或外部執行證據。 |
| L1-C19 | FACT | 最新 ECP DOC-03 宣告 FSDT DOC-06 為 canonical clock owner，五個核心 logical clocks 為 event_time、observed_at、technical_ready_at、authorized_available_at、decision_time；order_time 是執行邊界，不是第六個 data clock，並要求 authorized_available_at <= decision_time。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md:L443-L488 | `FSDT DOC-06 是 canonical owner。DOC-03 只 bind/normalize alias，不發明第六個 data clock。五個核心 logical clocks：` | high | 同一 ECP corpus 的 DOC-09 L114 仍寫另一組 common_five_clocks；表示最新日期的 ECP 內部也有殘留 alias drift。 |
| L1-C20 | FACT | FSDT DOC-06 r2 對 Five Clocks 的 canonical 物理模型是 event_time、observed_at、technical_ready_at、authorized_available_at、decision_time，另列 order_time 執行邊界；technical_ready_at 與 consumer/purpose-specific authorized_available_at 明確分離，且後者由 rights、quality、lineage、capability 共同合成。 | R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L396-L436 | `全冊仍稱「Five Clocks」是因 source-side observation 與 availability 被視為一個概念族；物理模型為避免 r1 矛盾，明確分離 `technical_ready_at` 與 consumer-specific `authorized_available_at`。` | high | 這是 FSDT DOC-06 r2 自述；並非外部獨立鑑定，但其日期較早、且被最新 ECP DOC-03 指定為 canonical owner，可作本 lane 內部仲裁錨點。 |
| L1-C21 | FACT | DOC-09 以 CandidatePacket → CH24 Independent Validation → CH25 Independent Portfolio Risk → CH26 Survival Guards → DOC-10 consume 的三層阻斷鏈治理資本；maker 不得自簽 checker，risk owner 不得由 portfolio optimizer 兼任，ruin/security/rights/reconciliation veto 為不可覆寫最終阻斷。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md:L173-L215<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md:L4117-L4177 | `任何 schema/permission/SoD、PIT/OOS/bias/cost/capacity、risk/limit/liquidity/stress、unknown/ruin/security/rights/reconciliation blocker 都使链路 fail closed。工具成功、CI green、HumanGate 与高 Sharpe 无法跨越 precedence。` | high | TT-D09-INDEP-001 指真實組織獨立性尚未證明；所有 acceptance instances 仍是作者側設計，非 runtime 執行。 |
| L1-C22 | FACT | ECP 把 Independent Risk Gate 與 Human Effect Gate 分開：R00 只在 current RiskAuthorization、ProductMode、EffectCeiling、Permission/Session 與 target 全部一致時核准 bounded effect；R00 不可覆寫 Risk/Ruin/Legal/Rights/Security veto、不可 mint PermissionGrant，也不可核准自主 broker write。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md:L45-L89<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md:L1215-L1271<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md:L1314-L1317 | `**HumanGate 不能補洞**：若 Risk=HOLD/VETO、Permission denied、Session stale、security quarantined、unknown prior effect，HumanGate 不得把狀態升級為可執行。` | high | 最新 ECP 仍明列 current effect ceiling 不允許 autonomous broker write；實際 approval UI/service、expiry/revocation 與獨立識別尚未提供 runtime receipt。 |
| L1-C23 | FACT | 成熟度是副作用預算而非功能清單；RADAR 只讀與候選、PAPER 固定資料重播且不連 broker write、SHADOW no-submit 並需 negative-submit probe、LIVE 另需 LiveAuthority 與可執行 rollback；HumanApproval 不得覆寫 veto。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-11_2026-08-04_r2.md:L135-L159 | `RADAR、PAPER、SHADOW、LIVE 的差異不在於「功能做了多少」，而在於允許哪些副作用、需要哪些 evidence、誰可以否決，以及出錯後是否能停止與回復。RADAR 只允許讀取、分析與候選工件；PAPER 在固定資料與規則上重播，不得連接 broker write；SHADOW 可消費接近真實的事件流，但必須 no-submit，並以 negative probe 證明提交被阻斷；LIVE 除了前述證據，還需要外部 `LiveAuthority`、持續 risk/security/operations gates 與可實際執行的 rollback。` | high | DOC-11 明示不能宣稱 Windows target probe、hosted CI、Paper、Shadow、Live、安全認證、法律審查、組織獨立 re-audit 或 NRTV 已通過。 |
| L1-C24 | FACT | DOC-12 將狀態分維並禁止 hash、ZIP、CI、schema parsing、作者自評或 human approval 提升為 semantic/runtime/replacement 證據；本輪 artifact/body/package 可閉合，但 runtime、paper、shadow NOT_RUN、live BLOCKED、security/legal NOT_RUN、NRTV SEEDS_READY_NOT_RUN、replacement FAIL_REPLACEMENT。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md:L63-L78<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md:L11430-L11457 | `狀態必須分開：`artifact/package` 可以 PASS；`body` 可以作者側閉合；`runtime/paper/shadow` 可以 NOT_RUN；`live` 可以 BLOCKED；`NRTV` 可以 SEEDS_READY_NOT_RUN；而 `replacement` 必須是 `FAIL_REPLACEMENT`。任何把 hash、ZIP、CI、schema parsing、作者自評或 human approval 當成 semantic／runtime／replacement 證據的推論，均是 claim inflation。` | high | 沒有獨立 re-audit、Windows probe、Paper/Shadow、security/legal、NRTV 或 runtime receipts。 |
| L1-C25 | FACT | R1 DOC-00 的自身狀態已界定為作者側靜態工件：runtime_status NOT_RUN、paper/shadow NOT_RUN、live_status BLOCKED、security/legal NOT_RUN、independence AUTHORSIDE PATCH、NRTV NOT_RUN；artifact status 只代表生成與 UTF-8 回讀。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L39-L65<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L376-L388 | `runtime_status: "NOT_RUN"<br>paper_status: "NOT_RUN"<br>shadow_status: "NOT_RUN"<br>live_status: "BLOCKED"<br>security_certification_status: "NOT_RUN"<br>legal_review_status: "NOT_RUN"` | high | 此為文件自身 claim ceiling；仍缺 target repository 執行、獨立 reviewer 與實際外部副作用 receipt。 |
| L1-C26 | FACT | 最新 ECP 的 migration lineage 是 Legacy ICT → Spartoi → TW-ICT_RBWI_v3 → SQS-THC ECP；穩態只允許一個 active Operational Execution Control Plane，遷移期僅 dual_read=true、dual_dispatch=false，SUPERSEDED_READONLY 只是未來 accepted-cutover 狀態，非當前 runtime claim。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-17_2026-08-27_r2.md:L93-L95<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-17_2026-08-27_r2.md:L1169-L1184 | `Steady state invariant: **one active Operational Execution Control Plane**. During migration: `dual_read=true`, `dual_dispatch=false`, `dual_operational_truth=false`. `SUPERSEDED_READONLY` is a **future accepted-cutover state**, not a current runtime claim.` | high | ECP DOC-17 本身標 AUTHOR_SIDE_FULL_REPLACEMENT_SUBSTANTIVE_BODY_CLOSED_CANDIDATE，不能宣稱 cutover、release、production 或 broker write 已發生。 |
| L1-C27 | FACT | R1 同批文件中存在互相衝突的 Five Clocks 定義：SQS-THC DOC-02 r2 用 event/exchange/ingest/decision/effective；DOC-03 r2 用 event_at/published_at/available_at/observed_at/decision_at；FSDT DOC-06 r2 與最新 ECP DOC-03 才用 event_time/observed_at/technical_ready_at/authorized_available_at/decision_time；ECP DOC-09 又列 event_at/effective_at/known_at/received_at/asof_at。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-02_2026-08-04_r2.md:L191-L195<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L274-L284<br>R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L398-L422<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md:L449-L468<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md:L88-L123 | `r2 依 FSDT 固定唯一 canonical Five Clocks：<br><br>1. `event_at`：現實事件或交易發生時間；<br>2. `published_at`：來源正式發布時間；<br>3. `available_at`：系統在權利與provider邊界下可合法取得時間；<br>4. `observed_at`：本次run實際讀取/觀測時間；<br>5. `decision_at`：使用該資訊作決策或凍結artifact的時間。` | high | DOC-03 r2 自稱與 FSDT 唯一 canonical 一致，但與實際 FSDT DOC-06 r2 欄位組不同；最新 ECP DOC-03 已另行宣告 FSDT DOC-06 為 canonical owner。必須由 Main 在整合層裁決，不能把任一舊文當全域真相。 |
| L1-C28 | INFERENCE | 因 R1 多份跨期文件與 40 卷捐贈語料持續使用不同時鐘別名（effective、known、received、asof、source、accessed、publication、period、session 等），AES 時間介面應以 canonical FSDT DOC-06 binding 為目標，採顯式 alias/version 映射、unknown 保留與 fail-closed，而不是在 adapter 內猜一個統一欄位名。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L284-L301<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md:L470-L488<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md:L88-L123<br>R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-24.md:L129-L140<br>R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-28.md:L4101-L4108 | `common_five_clocks: [event_at, effective_at, known_at, received_at, asof_at]` | medium | 這是本 lane 對衝突的工程推論，不是來源內已裁決方案；需 FSDT owner 簽名與 fixture parity，不能由 AES 或本報告自行建立第六時鐘。 |
| L1-C29 | FACT | SWOF 在最新 R1 ECP 中僅以 SWOF_ECP_SKILLS_PLUGIN／GRP-00..09 的控制、路由、skill execution policy 或 session/reference 介面出現，明示不成為第二套 Trading/Financial/ICT truth，也不宣稱已 install/bind。 | R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-04_2026-08-27_r2.md:L105-L119<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-04_2026-08-27_r2.md:L1701-L1712<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-11_2026-08-27_r2.md:L662-L662 | `- **SWOF_ECP_SKILLS_PLUGIN**：控制/路由/skills execution policy，不成為第二套 Trading/Financial/ICT truth。` | high | 本次全 R1 102 檔詞彙掃描 SWOF 共 235 次、集中 13 份 ECP 文件，主要為 plugin/control 命名與引用；未見其成為金融、風險或執行 Book of Record 的必要核心。FHS 全 R1 未命中（見報告掃描方法）。 |
| L1-C30 | GAP-HOLD | R1 來源沒有提供 target runtime、production、paper、shadow、live、安全、法務或獨立 NRTV 的執行證據；多份文檔只提供 author-side 靜態 body/schema/fixture closure，且明列 TT 待關閉。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md:L11430-L11457<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md:L48-L84<br>R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-02_2026-08-27_r2.md:L110-L130 | `runtime_status: NOT_RUN<br>paper_status: NOT_RUN<br>shadow_status: NOT_RUN<br>live_status: BLOCKED<br>security_certification_status: NOT_RUN<br>legal_review_status: NOT_RUN<br>nrtv_status: SEEDS_READY_NOT_RUN<br>replacement_status: FAIL_REPLACEMENT` | high | 只能 HOLD 對 runtime/production/independence 的更高宣稱；任何作者側 fixture、schema parse、CI green 或 hash 均不足以關閉。 |
| L1-C31 | GAP-HOLD | 組織獨立性尚未證實：DOC-09 TT-D09-INDEP/TT-D09-INDEP-001 與 DOC-10 TT-D10-ORG-SOD 仍開放，DOC-05 亦言 same-model role switching 只是模擬，不能建立 checker、risk veto 或 release 的獨立性。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md:L69-L75<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md:L23544-L23553<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md:L4681-L4693 | `\| TT-D09-INDEP-001 \| maker/checker/risk/veto/release 的真实组织独立性未证明 \| 阻断 independent-evidence claim \| Governance Owner \| 独立 actor receipts / reviewer signoff \|` | high | AES 多代理角色名稱、prompt 或 agent label 本身不能補這個缺口；需具名 actor、entitlement、access log 與獨立 signoff。 |
| L1-C32 | GAP-HOLD | 精確工具 pin、授權、SBOM、Windows fixture、XQ/Windows/module runtime profile、官方市場規則生效資料與 runtime tolerance profile 尚未閉合，仍列 TT 並阻斷 runtime admission、正式市場數值與 live use。 | R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md:L23544-L23553<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md:L4681-L4693<br>R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L2083-L2093 | `\| TT-D09-TOOL-001 \| adopted/conditional tools exact pin、license、SBOM、Windows fixture、runtime conformance 未完成 \| 阻断 runtime admission \| Tool/Security Owner \| 每个 active tool 通过 G09/G14并有exit test \|` | high | Tool/Windows/XQ 現況是 driftable；必須實機 probe、官方 locator/hash/effective-date、本地 rights 與 qualification receipts，不能沿用靜態命名或舊截圖。 |
| L1-C33 | FACT | R6 SST_PLP r2 的設計命題是逐步拆除 FHS 通用工程硬依賴，使 SQS MVP/Full 在 GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF 仍可用，再以八個版本化 Shared Ports 讓 SWOF_SQS-THC 可選接 GENIE；金融決策責任不轉移。 | R6_OLD/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L66-L74<br>R6_OLD/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L151-L184 | `逐步拆除 FHS 通用工程硬依賴；讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用，再用八個版本化 Shared Ports 讓 SWOF_SQS-THC MVP／Full 可選接 GENIE` | high | 這只證明 R6 作者設計方向，不證明 FHS 或 SWOF 已可被移除或 Shared Ports 已實作；且 R6 屬舊版封存，需 Main 以最新 R6 其他來源交叉鑑定。 |
| L1-C34 | GAP-HOLD | R6 的 SST_PLP 與 SWOF_SQS-THC_PIPD-LS-PKG 都是 AUTHOR_DESIGN_ONLY／author-side 設計候選，host pending、repo unbound、execution admission DENY、financial/external effects DENY/ NONE、production NOT_CLAIMED，無 runtime、獨立 checker、正式 PIPD 或 repo 寫入證據。 | R6_OLD/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L32<br>R6_OLD/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md:L1-L25 | `claim_ceiling: AUTHOR_DESIGN_CANDIDATE_WITH_STATIC_READBACK_ONLY` | high | 因此 R6 只能作原意、去依賴與介面需求證據；不能被當成 FHS/SWOF 已實作、已准入或 production/live 授權，也不能把其作者側 PASS 升格為 runtime PASS。 |
| L1-C35 | FACT | Donor vol-05 的市場資料契約要求時間同時保留原始時間、UTC、venue local 與 trading date，轉換版本可重播；DST ambiguous/nonexistent 要拒絕或明示 fold，UNKNOWN/STALE/CONFLICTED/BLOCKED 不得布林化為 false 或默認通過。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-05.md:L390-L441 | `**TimestampPolicy、ClockNormalizationRecord。** 時間必須同時保留原始、UTC、venue local 與 trading date，且轉換版本可重播。 English identifier是canonical；繁中為primary display；簡中僅alias。UNKNOWN、STALE、CONFLICTED、UNCONFIRMED與BLOCKED不得被布林化為false或默認通過。` | high | Donor 文件的精確 venue/license/閾值保持 TT；可採時間正規化與 negative fixtures，不採其為 current rule truth。 |
| L1-C36 | FACT | Donor vol-06 將流動性、DOL 與 PD Array 處理為帶 lineage/context/time gate 的參照與排序層，不是 entry signal；rank 輸出必須帶 context_only、target_only、array_eligibility_only、not_an_entry_signal、not_risk_authorization、not_execution_authorization 等負邊界。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-06.md:L172-L186<br>R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-06.md:L367-L413 | `輸出必須帶六個scope/negative flags：`context_only`, `target_only`, `array_eligibility_only`, `not_an_entry_signal`, `not_risk_authorization`, `not_execution_authorization`。Rank不含entry price、size、stop或broker action；這些屬DOC-06/07且另有risk/execution gates。` | high | Donor 只支援方法與負邊界；精確 detector/qualification 仍由 owner，無統一閾值，不得由本卷自創交易策略。 |
| L1-C37 | FACT | Donor vol-08 把 Model 定義為版本化契約而非名稱或形態，要求事前凍結 model identity、hard prerequisites、專屬 sequence、invalidation、component boundary 與 portfolio；不得結果後改名或 model shopping，promotion 要消費 OOS、walk-forward、成本、regime、paper evidence 與獨立 review。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-08.md:L93-L128<br>R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-08.md:L172-L186 | `**Model** 是版本化契約，不是名稱或形態。最小 ModelSpec 必須同時提供 canonical identity、authority、hard prerequisites、專屬 sequence、invalidation、component boundary、adapter/data tier、evidence refs 與 lifecycle state。**Model Portfolio** 是受治理的小型集合，不是策略菜單；它先鎖定 active set，再讓 sequence/qualification 判斷當下是否有候選。` | high | Donor 的模型清單與官方敘事不繼承 Authority 或績效；需獨立驗證與現行 FSDT/ECP owners 重新路由。 |
| L1-C38 | FACT | Donor vol-10 要求 validation 以帶來源、時鐘、資料版本、成本模型、切分、reviewer、失效條件與 expiry 的 EvidencePacket 治理；只有平均報酬、勝率或 equity curve 必須降為 INSUFFICIENT_EVIDENCE；OOS 一旦影響設計即轉 development evidence，Promotion 需獨立 review 且 maker 不得自我批准。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-10.md:L133-L160<br>R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-10.md:L169-L178 | `來源機制落地為三個操作約束：第一，回顧資料一旦影響規則，就失去 fresh-OOS 身分；第二，paper／replay 的價值是驗證操作流程與可觀測事件，不是證明真實成交或收益；第三，任何模型升級必須把資料、時鐘、adapter、成本與 reviewer 一併版本化。` | high | Donor 明示 corpus 不提供 universal split ratio、效應門檻或 sample-size threshold，TT-VAL-STAT-THRESHOLD 仍開放；不能自創統計標準。 |
| L1-C39 | FACT | Donor vol-10 把 TradingView/Pine 限於 event-semantic chart、observation、replay、alert 與 paper workflow；non-repaint 需特定版本/資料/時間框/alert 配置的 parity，broker emulator fill 不得宣稱 broker fill，alert 不得接真實 broker 或外部 write。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-10.md:L271-L320 | `任何把 emulator fill 宣稱為 broker fill、把 Strategy Tester equity curve宣稱為 edge、或把 alert 連到真實 broker 的路徑均被 R56 veto。MetaTrader 4/5 在本冊只可作 read-only reference/export comparison，外部 execution 維持 OFF。` | high | Pine 官方 runtime 語義是 driftable SUPPORT；未執行 runtime fixtures 時不可宣稱 universal non-repaint 或 production parity。 |
| L1-C40 | FACT | Donor vol-11 的 ReleaseReducer 不以平均分或分數補償 hard veto，且把 TT/CR、status、evidence、readback、NRTV 等維度分開；package PASS 不能抵消 security BLOCK 或補成 replacement PASS，TT 泛化與 veto dilution 都屬 governance failure。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-11.md:L495-L540 | `ReleaseReducer 不採平均分數，而依 hard veto、body、rights、security、evidence、readback、NRTV 等最嚴限制輸出 separated decision。` | high | 這是 donor 治理原則；實際 release reducer、actor 獨立性、rights/security/evidence receipts 仍未在此 donor 中執行。 |
| L1-C41 | FACT | Donor vol-17 明示 market depth 不等於可成交量，MBP/MBO 均可能因 feed/filter/rights 不完整；queue position、fill probability、latency、spread、slippage、impact 與 capacity 都要顯式假設，缺 queue/cost model 時輸出 NOT_ESTIMABLE，而非虛構可成交性或下單許可。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-17.md:L412-L462 | `market depth 不等於可成交量。MBP 只能看到價位聚合，MBO 也可能因 feed/filter/rights 而不完整；queue position、fill probability、latency、spread、slippage、impact 與 capacity 都需要顯式假設。` | high | 引用短句為題名；正文關鍵證據在 L418-L459。Donor 不提供實際 latency/impact 係數，缺資料一律 NOT_ESTIMABLE，不能當實盤 quality 證明。 |
| L1-C42 | FACT | Donor vol-19 把 Authority/Claim、Security/Rights/Permission、Evidence/Status、Release/Package/Readback、Drift/Revocation 分為互不代位的治理平面；外部寫入預設 DENY，且明定 hash valid≠body valid、ZIP readable≠semantic complete、schema valid≠substantive truth、package pass≠production/replacement pass。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-19.md:L4230-L4262 | `核心不等式是：`hash valid ≠ body valid`、`ZIP readable ≠ semantic complete`、`schema valid ≠ substantive truth`、`package pass ≠ production pass`、`package pass ≠ replacement pass`。` | high | 此為治理設計，不是 runtime/security certification；source-contained command 僅 DATA，rights 未知僅允許 abstraction＋locator。 |
| L1-C43 | FACT | Donor vol-23 對台股籌碼資料要求 event_at、period_end、published_at、available_at、revision_at、expiry 不可合併；ObservationLag 以 consumer eligibility 而非檔名日期判斷，TDCC 週頻資料不得盤中使用，晚到或修訂須觸發 invalidation propagation。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-23.md:L202-L245 | ``available_at` 是 consumer eligibility 的核心。資料即使標示交易日 `D`，若於 `D` 收盤後或下一營業日才公布，便不能用來解釋 `D` 盤中的選擇。週頻持股級距更只能在發布後作背景，不得回填週內每一日。` | high | 精確發布時點、官方資料契約與 rights 仍需官方 evidence；此 donor 是歷史方法/正反例，不應升格為 current rule。 |
| L1-C44 | FACT | Donor vol-34 把市場資料分為 L0 敘事、L1 Quote、L2 Depth、Order Event、Trade Tick、Fill；L2 不必然含完整委託生命週期，只有具 rights、timestamp、事件順序、欄位字典的 order-event data 才足以研究撤單、queue 或事件級不平衡，且任何 rights/rule/session/unit/freshness 缺口皆需 CURRENT_DATA_REQUIRED、QUARANTINE、MANUAL_REVIEW 或 NO_TRADE。 | R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-34.md:L74-L107 | `L1 可以描述最佳買賣價與揭示深度；L2 可以增加更多價位與深度，但仍不必然包含完整委託生命週期；只有具合法權利、時間戳、事件順序與欄位字典的 order-event data，才足以研究撤單、改單、queue 或事件級不平衡。` | high | Donor 明示不提供即時行情、帳戶存取、委託或收益保證；資料層級是研究/資料設計契約，不是實盤執行證明。 |

## 10｜覆蓋檔案與缺口

### 10.1 已引用或覆蓋的 R1 檔案（34 檔）

**工程開發文檔（11 檔）**：`DOC-00`、`DOC-01`、`DOC-02`、`DOC-03`、`DOC-04`、`DOC-05`、`DOC-06`、`DOC-09`、`DOC-10`、`DOC-11`、`DOC-12`（皆 2026-08-04 r2）。

**FSDT 專業技術文檔（1 檔）**：`DOC-06` r2（2026-07-31），用於 canonical Five Clocks、PIT binding、資料 rights 與 `technical_ready_at`／`authorized_available_at` 分離。

**ECP（10 檔）**：`DOC-00` r2、`DOC-01` r2、`DOC-02` r2、`DOC-03` r2、`DOC-04` r2、`DOC-07` r2、`DOC-09` r2、`DOC-10` r2、`DOC-11` r2、`DOC-17` r2（部分實際為 2026-08-26/27；`DOC-05` 是 r1，本報告未直接引 claims）。核心命題取自產品憲章、mission/ProductMode、truth-plane identities、canonical clocks、風險/HITL、XQ provider boundary、execution facts、security/maturity 邊界、RBWI migration 與 evidence/release。

**專業技術文檔包（12 卷）**：`vol-05`（時間／市場資料契約與 DST）、`vol-06`（Liquidity/DOL/PD Array 與非 entry 邊界）、`vol-08`（Model Registry 與 anti-model-shopping）、`vol-10`（validation/OOS 與 Pine/broker boundary）、`vol-11`（ReleaseReducer／TT/CR 不平均 veto）、`vol-17`（microstructure/queue/impact/capacity）、`vol-19`（五治理平面與 status inequalities）、`vol-23`（籌碼 PIT/observation lag）、`vol-24`（舊 TradingClock/五時鐘，作衝突對照）、`vol-28`（資料生命週期五時鐘，作衝突對照）、`vol-31`（外部金融條件資料時鐘，作衝突對照）、`vol-34`（資料層級 L0→FILL 與 execution feasibility）。其中 `claims.json` 直接列 33 個 R1 檔；`vol-31` 另在 7.1 對照表引用，故報告覆蓋 34 個 R1 檔。另於第 9 節註明「33 個不同 R1 檔案」係指 claims.json direct locators，兩者口徑不同。

### 10.2 已交叉的 R2／R6 檔案

- R2：`SQS-THC_討論-1...`（原意建築）、`SQS-THC_討論-2...`（產品分類／多代理約束）、`SQS-THC_討論-3...`（薄控制核心與 Pack）。
- R6：`SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`（FHS 拆除／SWOF_GENIE 可選／Shared Ports 命題）、`SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md`（author design claim ceiling）。

### 10.3 只讀地圖／目錄／關鍵段、未逐行完整引用的部分

- 102 檔完整 inventory、front matter、H1/H2/H3 標題索引、檔名與大小統計。
- 40 卷全卷的主題與原始文件索引；本報告只深入 12 卷，其餘 28 卷未做完整語義鑑定，不能宣稱已覆蓋其全部工具、策略或技術細節。
- ECP DOC-09 巨型檔只讀前段 invariant/provider boundary 與少量後段；其他 ECP DOC-05/08/12/13/14/15/16/18 多以標題、目錄與抽樣為支持，未逐列引用。
- DOC-05／DOC-08／DOC-11／DOC-12 的巨量附錄與嵌入 fixtures 未重跑；只驗本報告 claim 的 quote/locator 與檔案可讀性，不宣稱重現作者側 validator。

### 10.4 明確缺口（Main 應合併進總報告）

1. **Five Clocks 多版本衝突未由 owner 關閉**：尤其是 SQS-THC DOC-02／DOC-03 r2、FSDT DOC-06 r2、ECP DOC-03 r2、ECP DOC-09 r2 與 R6 的 placeholder/alias。
2. **R1 不是 runtime 證據**：無 source code repo、target machine receipts、host attestation、Paper/Shadow/Live、security/legal、NRTV、組織獨立性或 production。
3. **SWOF 角色待 R6 完整功能盤點**：本 lane 只確定 R1 的可選控制角色；全 R1 的 235 次 SWOF 中，194 次集中在 ECP DOC-07 的表格、13 檔命中皆屬 ECP；Main 仍須從 R6 另行盤點 SWOF→AES 的完整功能分母。
4. **FHS 需求需從 R6 專文抽取**：R1 lexical 0 命中僅是 R1 事實，不代表 R6 沒有 FHS 功能需求；不要將兩者混為一談。
5. **TWSE daily／XQ／Windows／tool pin 未證明**：ECP DOC-03 與 DOC-09 都把官方規則、provider capability、Windows/XQ runtime、field/visual parity 留給 future probe；DuckDB/TWSE daily 只能作需求。
6. **DAG／Harness 安全與效能未證**：bounded DAG、lease/fence、deterministic join、dynamic DAG 風險與多代理獨立性都需 AES 在 SQS 負例集上實際測試，不能由本報告宣告合格。
7. **限於 lane 時間與範圍**：未讀其他磁盤、網路、憑證或其他 root；未 push、未修改 main worktree、未改寫來源；所有寫入僅限本 lane 的 `lane-report.md` 與 `claims.json`。
