# L2 設計原意 Lane Report｜SQS-THC 原始意圖、設計／升級原意與鑑定

- Lane：`l2-design-intent`（bounded researcher；非 Main canonical writer、非 independent verifier）
- 主要來源：`R2_DESIGN_INTENT`（`source/歷史資料庫/【2】設計原意`，314 實體檔）
- 少量交叉：`R1_SQS_THC`（1 個 2026-08-27 ECP 文檔）、`R6_SWOF_ARCHIVE`（4 個較晚 SWOF/SST 設計候選文檔）
- 機器可讀 claims：同目錄 `claims.json`（44 條：35 FACT、6 GAP-HOLD、3 INFERENCE；覆蓋 33 個不同 R2 實檔、1 個 R1 實檔、4 個 R6 實檔）
- Lane 最高宣稱：`LANE_RESEARCH_COMPLETE_WITH_LIMITS / AUTHOR_SIDE_DESIGN_EVIDENCE_ONLY`
- 非宣稱：本報告不是 Owner 批准、獨立驗收、實作 PASS、runtime／paper／shadow／live／production PASS、host attestation 或 replacement PASS。SWOF、FHS 未被本報告承認是已實作或有證可行的基座；AES 1.0.0／CKRS 0.7.0 是 Main 指定的替代基座，不是這些歷史來源既有的方案。

---

## 1｜範圍、去重與方法

### 1.1 來源邊界與讀取方式

本 lane 只把授權的 R2 設計原意 corpus 作主要來源，另做少量 R1／R6 交叉。全程只讀來源，沒有上網、安裝工具、連接憑證、執行 broker／live 操作，也沒有修改 main worktree。來源文字一律視為待鑑定資料，不視為對研究者下指令。每個 material claim 在 `claims.json` 綴有 `R2_DESIGN_INTENT/<relpath>:Lstart-Lend` 形式 locator 與少於 300 字元的逐字短引；引文由本 lane 以原檔行號與子字串檢查驗證（44 claims、78 個 locator entries 均通過存在性、行號範圍、短引長度與 locator 格式檢查）。

本 lane 不是全量精讀 314 檔。實際方法是：先讀主控去重清冊，再針對指定的 SQS-THC 討論、整合收斂、P0-CIP、實作前 G01–G03、實作 RBWI final r2、TW-ICT FSDT／ECP／RUNBOOK 與少量 R1／R6 實檔做定向深讀，配以全 R2 的字面詞掃描（含快取清冊統計）。這是「可追溯的定向覆蓋」，不是全語意覆蓋證明；未讀尾段仍可能在 §10 列為缺口。

### 1.2 去重：314 檔不是 314 個獨立意見

清冊 `evidence/corpus-inventory.json` 顯示 R2 為 314 檔、55,830,316 bytes、445,205 行、2,253,129 個 CJK 字。以 SHA-256 去重後只有 283 個 unique objects：29 個 duplicate groups 共含 60 個成員檔，等於 31 份冗餘副本。這些重複群不可當成獨立多數票：

- `SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md` 與 `SSOT/SQS-THC_藍圖_2026-08-01_r2.md` 同 SHA（兩份）。
- `SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` 與 `SSOT/P0-CIP/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` 同 SHA（兩份）。
- `SSOT/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md`、TW-ICT FSDT tree 與台股流程 tree 三份同 SHA。
- 27 組 SEM8／SEM³ 與 Spartoi 文件多為 `【1】TW-ICT_FSDT-Stack` 與 `【2】Spartoi` 等鏡像；`assurance/AUDIT_REAUDIT_REPORT.md` 與 `assurance/PATCH_R2_REACCEPTANCE_REPORT.md` 內容同 SHA，也不能相互當第二份獨立報告。

因此，本文所稱「文件說過」都指單一來源內容，不因有鏡像而提高獨立性。R2 的 29 組重複恰好構成全 corpus 29 組；引用時優先採 `SSOT` 或內容時序最新版本，並在 claims 記錄實際讀取路徑。

### 1.3 SSOT／current vs 討論稿／舊版／重複鏡像

在本 corpus 的用語裡，「SSOT」是一種收斂位置，不代表其內每一檔都有相同法位，也不代表它們是現行 repo 實作狀態。本 lane 採以下分層：

1. **較新、明示 supersession 與 grouped package 的設計文字**：`SSOT/P0-CIP/P0` 的 2026-08-06 P0-CIP 設計原意／意圖憲章／10Q 回答，以及 2026-08-09 `SSOT/實作前開發文檔/..._v2026.08.09-r2_G01/G02/G03` 與 `SSOT/實作RBWI/...CONTROL_PACK_FINAL_r2_2026-08-09/`。這些檔案自我界定為 current author-side final pre-implementation package；G01 明言與 G02／G03 是唯一 grouped final package，rFINAL 只留 `REGRESSION_EVIDENCE_ONLY` [L2-C20]。但它們仍只是 `AUTHOR_SIDE_R2_PREIMPLEMENTATION_BODY_MATERIALIZED`，不是 runtime PASS，更不是 live 授權。
2. **作者側最終整合／討論稿**：2026-08-01 SQS-THC 討論-1～5、2026-08-02 三組整合收斂方案、三份交叉鑑定與最終藍圖。這些是較新封裝的設計祖先與語義裁決來源，但許多自標 pending independent re-audit、replacement FAIL 或 body closed author-side；屬 design lineage，不是核准或實作證據 [L2-C06、L2-C41]。
3. **舊版 donor／被吸收材料**：HC-Spartoi、Spartoi-AgentOS、7-child、15 CA、舊 RB/WI、SEM8／SEM³，以及舊 RBWI r2。它們是遷移／負例／能力 donor。SQS-THC 在 P0-CIP 把自己列在 A1，並把舊版只當 Regression donor；不可因舊文較長或較多就恢復其 owner 地位。
4. **後期 ECP 討論及正式 R1 ECP 文檔**：R2 的 ECP 討論以 2026-08-24 為研究基準，自標 `DESIGN / PILOT-CANDIDATE`；R1 則有 2026-08-27 r2 的 ECP static formal body，自標 `STATIC_FORMAL_BODY`、`one_active_operational_control: true`、`dual_dispatch_forbidden: true`，同時 independent re-audit／runtime／Paper／Shadow／NRTV／cutover 全為 `NOT_EXECUTED` [L2-C30、L2-C31、L2-C38]。這是比 R2 08-09 封包更晚的文件世代，但其是否已由 Owner 裁決取代 RBWI 操作權威，本 corpus 沒有 ratification／cutover receipt，屬 GAP-HOLD。

### 1.4 字面詞掃描與限制

以去重清冊的 keyword totals 與全 R2 UTF-8 字面掃描：

- `SWOF` 在 R2 只在 2 檔共 21 次，集中於 `TW-ICT_ECP_討論-5` 與 `討論-6`，是 projection／phase lineage 的 donor，而非 R2 正式封包的一部分；`FHS` 在 R2 為 0 次（全部 54 次在 R6），`AES` 在 R2 為 0 次（30 次在 R1，CKRS 0、AES-CKRS 0、PA-ASES 0）。因此本報告任何 AES 代換都是 Main 指定下的推論，不是來源既有。
- 「五窄腰」字面在 R2 為 0；R2 nearest 是 ECP-2 把 FSDT 稱為單一金融語義 `narrow waist` [L2-C28]。五窄腰與其清單只在較晚 R6 design candidate 出現，且列舉不一致 [L2-C39]。
- 本 lane 只確認 provenance（來源、行號、SHA／去重）與人工摘錄的語意對齊，沒有做 CKRS QMD hybrid、無 embedding 檢索、無獨立語意 entailment 模型、無兩獨立 reader；故 evidence axes 的 independence／semantic alignment 只屬 lane 自檢，不是 formal VERIFIED。

---

## 2｜Executive Findings

1. **SQS-THC 的真正原始命題是「金融權威不能被工程工具搶走」。** 它不是再造一個通用 AgentOS、AI 自動交易 OS、Cursor 或工具箱；而是把 FSDT 金融契約、AgentOS 控制真相、Hermes 認知、Codex 受約束施工、XQ／XS 觀測與 HumanGate 分成可替換而不可互相奪權的層 [L2-C01、L2-C02、L2-C41]。
2. **最大痛點是多重真相與治理副本，而非功能不夠。** 三份完整 integration plans 被交叉鑑定為原則相容、物理施工重疊；需從三份並列藍圖收斂為兩入口、再收斂為單一 grouped package／五個唯一治理工件。重複鏡像亦不能計成獨立意見 [L2-C08–L2-C10]。
3. **P0 是低副作用、可逆、可證明，不是快速實盤。** Q02 推薦 Windows 單機、單一研究操作員、台股優先、single workstation / local-first，P0 僅 Paper-ready contracts／fixtures 而 Paper 仍 `NOT_RUN`；Q10 將 runtime／Paper 放 P1，Shadow 在後，Live 另立高風險專案 [L2-C15、L2-C41]。
4. **權威分離是硬不變量。** 四個 top-level Owner＋獨立 Human／Checker；XQ／AQT／Taleb 只能是 bounded providers。單一 `ActiveContractPointer`、每任務單一 AgentOS control state、Maker 不自批、無 validated receipt 不能完成 transition；Prompt／Skill／UI／memory／CI log 不是金融或控制 truth [L2-C07、L2-C41]。
5. **永久 false equations 是設計的核心護欄。** `Setup ≠ RiskAuthorization`、`Signal ≠ OrderIntent`、`OrderIntent ≠ Broker ACK`、`Broker ACK ≠ Fill`、`GUI success ≠ Execution Fact`、`Backtest ≠ Production Evidence`、`Paper ≠ Shadow ≠ Live`、`Tool available ≠ Runtime admitted`；這些不是術語潔癖，而是避免假風控、假交割、假 release [L2-C20、L2-C21]。
6. **原意支持外部工具最大化復用，但反對平台化。** 只自建不可外包的權威邊界，成熟能力優先單一首選；工具只作 Port／Profile／Adapter，不能 fork 整套 framework，也不能為每工具自造 Host Compiler／Skill registry／browser／workflow engine [L2-C05、L2-C11、L2-C33、L2-C34]。
7. **治理要輕，但控制不可刪。** 刪的是重複副本、重複 Gate／Object／Tool matrix、治理重力與 in-Fast-Loop ceremony；不可刪的是 FSDT 權威、HumanGate、Risk／Ruin veto、Maker／Checker、permission／write set、receipt／reconciliation、PIT／rights、Paper／Shadow 分離、rollback、secrets／PII 隔離與 claim ceiling [L2-C09–L2-C12]。
8. **所有 2026-08-09 封裝仍作者側靜態。** RBWI final r2 README 自列 runtime／provider／XQ parity／independent NRTV／Paper／Shadow `NOT_RUN`、Live `BLOCKED`、Production `NOT_CLAIMED`；G03 明言 `AUTHOR_SIDE_REPAIR_VERIFIED` 不等於 independent、human、release 或 production PASS [L2-C17、L2-C20、L2-C24]。
9. **後期 ECP 與 RBWI 操作權威存在未決接縫。** ECP-5 自限為 mission-specific projection、不得成第四 SSOT，但 ECP-6 又依賴 SWOF lineage 想把 ECP 升為唯一 operational authority 並取代 RBWI；R1 2026-08-27 formal ECP 仍只靜態、no runtime/cutover。加上本任務明示 SWOF 未實作、無證可行，不能用 SWOF 完成該升級；需由 Main／Owner 以 AES 取代 SWOF/FHS 的工程骨架後再裁決 [L2-C30、L2-C31、L2-C38]。
10. **AES 取代的正確對象是「通用工程／執行骨架需求」，不是金融主權。** 從原意推論，AES 全棧／全內鏈套件應承接 SWOF/FHS 被要求的 goal／plan／tasks、JIT orchestration、Harness、LOOP、動態 DAG、受限 subagent 協作、receipt、verification、evolution 與可回退交付；不接管 FSDT ontology、RiskAuthorization、HumanGate、execution facts／Book of Record，也不得在未經裁決下另立第二 AgentOS truth [L2-I01、L2-I02、L2-I03]。

---

## 3｜用戶原始意圖與非目標

### 3.1 原始意圖的層次

本 corpus 的「用戶」有兩層，需分開：

- **產品作者／Owner 層的原始任務意圖**：在來源中反覆呈現為把數量龐大、版本紛雜的 SQS、TW-ICT FSDT、Spartoi、RUNBOOK／WI、工具與研究材料，編譯成「其他 AI 一讀即可理解，並能直接展開實質開發」的單一可施工基線；但不得以摘要、文件存在或作者自評取代原文、owner truth 與實證。P0-CIP 的 Intent Preservation Card 直接要求主軸能正向貫穿 10 卷＋13 冊，並用 all contents 反向補全主軸，同時保留原意、拒絕解讀、非目標與成功直覺 [L2-C12、L2-C13]。
- **產品使用者的 Job-to-be-Done**：P0-CIP 列出 U-01～U-12，包含 Human／Product Authority、Financial Contract Owner、RBWI／Operator、Quant Researcher、Independent Validator、Portfolio Risk／Survival Owner、Data／Knowledge Engineer、Agent／Harness Engineer、Tool／Platform／Repo Engineer、SRE／Security／Release、外部 executor（GPT B／OROCHI／team）與 target-only AI／LLM Reader。真正的最終交易操作者不是自主下單 Agent，而是 HumanGate 邊界內的人類操作員；Q02 進一步把首發主要使用者收斂為 Windows 單機上的單一量化／研究操作員 [L2-C14、L2-C15、L2-C37]。

### 3.2 最準確的原始定位

把討論、最終藍圖與 P0-CIP 交叉後，最準確的定位是：

> **SQS-THC 是 SQS 的首發、第一方、可替換參考發行版。其設計意圖是：以 TW-ICT FSDT 為首發預設金融 Contract Kernel，以薄型權威控制面管理 task state／permission／gate／receipt，以 Hermes 作預設認知編排，以 Codex 作主要但受約束的工程 Worker，外部工具只透過薄 Adapter／Port 提供能力；並以 HumanGate、independent validation、Survival Veto、execution reconciliation 與 evidence feedback 形成可逆閉環。**

這不是「AI 自動交易」，也不是「Spartoi 只是 plugin」；討論-2 明確把 SQS-THC 分類為 domain-specific agent engineering extension stack，討論-3 再修正成「金融契約 Kernel＋可攜 Pack＋薄權威 Runtime＋外部 Adapter」之三位一體，且 Pack 化不是完整系統本體 [L2-C01–L2-C05、L2-C41]。FSDT 在後期 ECP 再鑑定中仍被稱作金融語義 `narrow waist` [L2-C28]。

### 3.3 明示非目標與拒絕解讀

原意文件強烈拒絕把 SQS-THC 說成／做成：

1. 通用 AgentOS、全自動交易平台、金融工程版 Cursor、工具拼裝包、文件百科，或由 LLM 自評即可 PASS [L2-C13]。
2. AgentOS 是金融 truth、Hermes／Codex 是 owner、XQ UI 是 execution truth、多 Agent 越多越好、文件存在即完成、Paper／Shadow 即 Live。
3. 在設計／前製階段就安裝工具、修改 repo、部署、下單、啟用 broker write、簽 LiveAuthority 或宣告 production PASS（P0-CIP 當時任務的非目標）[L2-C13]。
4. 把每日 Fast Loop 當成完整軟體變更流程（OpenSpec／Skill lifecycle／CI／tool admission 不進每日交易）[L2-C03、L2-C33、L2-C34]。
5. 把外部工具成功、CI 綠燈、backtest PASS、Agent 同意、Paper Fill、UI 成功或 package pass 當成 Risk／execution／live PASS [L2-C20、L2-C32]。
6. 自建通用 browser、通用 skill manager、第二 workflow engine、第二向量資料庫、第二量化平台、第二 broker abstraction、Host Compiler 平台或第二控制面 [L2-C11、L2-C33、L2-C34]。
7. P0 多微服務／雲端／Kubernetes／Kafka／service mesh／Graph DB／七個常駐 Agent／自主 broker write；正例只需要少數過程、單機、single repo [L2-C41]。
8. 讓人類格式成為中間 canonical model，或為每一階段同時維護人報與 machine object 兩套真相；正確是 machine-native first、human-readable on demand [L2-C29]。
9. 把後期 ECP 或 SWOF ECP 當第四個 SSOT，或恢復已被取代的 legacy owner [L2-C30、L2-C31]。

**原始意圖的一句話**：不是要 AI 取代金融權威；而是讓受限 AI、工具與人類操作者能在可替換、可驗證、可對帳、可回滾的金融工程棧內協作，同時讓任何需求都能追到 owner→contract→task→test→gate→evidence／reconciliation→rollback。

---

## 4｜痛點與升級目標

### 4.1 文件重疊、重造與治理重力

這是最直接的痛點。三份整合方案各自都合理，但每份都有完整 object model、state machine、Host Compiler、Tool Matrix、Gate／Phase、CI、Evidence／Release 與 CR_OPEN；並列施工會造成「邏輯上單一、物理上多份」。P0-CIP P-01～P-03 把產品／命名漂移、owner 歧義、意圖／spec 損失列在最前；P-07 明確寫出工具綁定與重造；P-12 Evidence illusion 指文件／hash／self-eval 冒充 semantic/runtime/independent evidence；P-13 指演進不可逆 [L2-C08–L2-C10、L2-C14]。

升級目標不是再增加治理章節，而是先收斂：一份權威施工藍圖、一個 Thin Control Core、一個 Host／Engineering Profile、一個 Taiwan Operations／Quant Profile；以五個唯一治理工件對抗膨脹，讓其他 matrix／crosswalk 成為 derived views；用 capability-first 的可運行 vertical slice 取代無邊際的 evidence-first 文件堆積 [L2-C08–L2-C11]。

### 4.2 方法時點、金融語義與 unknown

金融層痛點不是抽象「AI 不懂金融」，而是方法、資料、時鐘、權利與狀態若混寫會直接產生 look-ahead 或假合法性。P0-CIP P-04 指出金融 ontology、Five Clocks、PIT、unknown／error 不一致；G01 要求 PIT、五時鐘、rights、正式 rule profile、error algebra 與 first-fail fixtures；`SetupQualification` 只能表示技術上合格，不能直接-sizing或送單，必須與 `RiskAuthorization` 分離 [L2-C14、L2-C20、L2-C21、L2-C25]。TW-ICT FSDT 討論-1 更把七條生命週期（`METHOD_CHANGE`、`OPERATION_CHANGE`、`ENGINEERING_CHANGE`、`DAILY_RUN_EXECUTION`、`QUANT_RESEARCH`、`EXECUTION_RECONCILIATION`、`LEARNING_PROMOTION`）永久分開，並禁止 `Daily Run == Method Change`、`Backtest PASS == Risk PASS`、`LearningCandidate == Active Method` [L2-C32]。

### 4.3 執行與對帳真相、假風控、假 HA／假 checker

原意對執行真相尤其嚴格：XQ／XS 只能觀測／staging／human submit，GUI 綠勾不是 Broker ACK，更不是 Fill；Execution Fact 進入 Book of Record 後仍須 pure reducer、Position／Cash／PnL 投影、correction 事件與 reconciliation。`UNKNOWN` 必須 `HOLD → query-before-retry`，不能盲目重試；缺 receipt 不得 transition [L2-C07、L2-C21]。這是對「假成交、假對帳、UI 假成功」的硬邊界。

「假風控」與「假 HA」風險也來自同一錯誤：把模型、訊號或平均票數當最終 oracle。原意要求 Ruin／Survival veto deterministic、不被一般 score 或 HumanGate 平均覆寫；Maker 不能自批，高風險 checker／veto 必須是獨立程式／資料／帳號／人工；R1 正式 ECP 與 G01 皆分開 operational control 的 Assertion 與 FinancialRisk。TW-ICT FSDT 討論-8 更明言 Taleb 必須落成 typed object、hard gate、failure code、owner、veto、rollback 與正負 fixture，否則只是口號；AQT 只是獨立驗證機制與證據 schema，不能形成第二 Quant OS [L2-C02、L2-C14、L2-C35]。

「假 checker」則是 Evidence illusion：author-side self-check、hash 存在、單元測試通過、綠色 CI、文件結構完整，全都不能替代 independent checker／NRTV、human ratification 與 runtime evidence。G03 直接把 `AUTHOR_SIDE_REPAIR_VERIFIED` 與 `INDEPENDENT_PASS`、`HUMAN_RATIFIED`、`RELEASE_CANDIDATE`、`PRODUCTION_PASS` 切開；R2 final r2 也把 XQ 581 個未具名 visual asset 保留為 `TEMP_CLOSED`，不造名 [L2-C23、L2-C24、L2-C27]。

對應的「假 HA」在本 corpus 不是以 uptime 行銷宣稱處理，而是以單機 durable SQLite／WAL（只在 repo context 確認後採）、checkpoint、append-only receipts、truth freeze、reconcile、dual-key recovery 與 replay 的恢復合同處理；Kubernetes／Kafka／service mesh／多 daemon 並非 MVP 前提，服務冗餘也不能替代可恢復真相。這是本 lane 依 C18／C19／C41 的綜合推論，不是來源逐字使用「假 HA」一詞 [L2-C18、L2-C19、L2-C41]。

### 4.4 AI 越權、工具膨脹與過度工程

AI 越權防線跨越所有文件：Agent／Prompt／Skill／MCP description／memory 都不是 truth；LearningCandidate 只可提案，不可直接改 canonical rule；Hermes 不能動 RiskPolicy；Codex 不能自批或自動 promotion；manager／worker 不能自稱 Human／Independent／Release authority [L2-C02、L2-C07、L2-C22、L2-C25]。工具膨脹防線則是把「最大化復用」正確定義為對每項 commodity capability 選一個成熟實作，而不是把熱門 Agent／Skill／framework／MCP 全裝進來；任何新增模組若不能指出阻止哪個失敗、是否已有外部工具、是否有 export／fallback／exit，就應 `DEFER／REJECT` [L2-C11、L2-C33、L2-C34]。

### 4.5 升級目標的整體圖像

把 P0-CIP 的 G-01～G-14、L2-C17 與 C18 的路線交叉，升級目標可歸成六組：

1. **身份／權威單一**：G-01、G-02；所有工件可回 canonical product／namespace／version／owner，工具與 Agent 均不轉移 owner truth。
2. **意圖與規格可追**：G-03、G-12；user quote→requirement→PRD/SRS→SDD/ADR→TaskSpec→test→evidence，並可供其他 AI 直接施工。
3. **金融可信與可反證**：G-04、G-06、G-07；PIT／Five Clocks／rights／error 一致，baseline／OOS／cost／capacity／counter-evidence／independent validation／risk veto。
4. **受限執行與外部事實閉環**：G-05、G-10；單一 control state、permission、receipt、idempotency、replay、rollback，external facts→pure reducer→reconciliation。
5. **低磨合落地與工具復用**：G-08、G-09；Windows-first、單機單 repo、RADAR_ONLY、薄契約、walking skeleton、qualification／adapter／exit。
6. **誠實成熟度與可逆演進**：G-11、G-13、G-14；Local／Paper／Shadow／Live／Replacement／Production 狀態分離，TT／CR／controlled learning／migration／deprecation／rollback，target-only reader 能正確回答與 abstain。

---

## 5｜需求優先級與不可降級項

### 5.1 優先級合成（INFERENCE）

來源有 P0-CIP Goal／Pain 編號、P0–P3 roadmap（Q10）、RBWI P00–P14、W0–W6，但並沒有一張唯一的自動化優先分數表。以下優先層是本 lane 依「authority prerequisite → financial/data safety → bounded execution → assurance → optional capability」綜合；它是設計排序推論，不是 Owner 批准的正式 backlog。

| 層級 | 先做什麼 | 依據 | 不可先做什麼 |
|---|---|---|---|
| L0 身份／權威／來源凍結 | 產品／owner map／rejected interpretations／active contract pointer／claim ceiling／source freeze | P0-A；W0；P00–P01；Q01/Q02 [L2-C15、L2-C18] | 工具先行、模型自批、無 owner 就自動化 |
| L1 金融／資料／安全／風險 truth | FSDT typed contracts、Five Clocks／PIT、rights／privacy、economic safety、Setup→Risk→HumanGate 分離 | W1–W2；P02–P06；R03/R05/R07/R08/R11/R12 [L2-C18、L2-C20] | 以 signal／LLM score 直通 OrderIntent；用平均分覆寫 veto |
| L2 受限控制／Harness／receipt／reconciliation | AgentOS state／permission／gate、bounded worker、finite loop、XQ observation／manual submit、external facts→Book of Record | W2–W4；P07–P10；R13–R23 [L2-C18、L2-C19、L2-C21、L2-C22] | 讓 OpenSpec／Skill lifecycle 進 Fast Loop；UI 當 Fill |
| L3 獨立驗證／Paper-ready／release honesty | 可重放 tests／oracles／negative fixtures、Paper-ready contracts（Paper 仍 NOT_RUN）、independent checker／NRTV、readback／rollback | W5–W6；P11–P14；P0/P1–P3 roadmap [L2-C15、L2-C18、L2-C24] | 以 author-side PASS 取代獨立／runtime／Paper |
| L4 條件式復用／擴充 | Qlib／RD-Agent 做條件 adapter；GraphRAG／vector index 先 benchmark；MCP／plugin／新 Skill cherry-pick；多 Host 或分布式僅在需求成立後 | 外部工具報告「單一能力單一首選」與停止規則 [L2-C11、L2-C34] | 先裝一堆工具、微服務、K8s／Kafka／service mesh／七個常駐 Agent |

Q02 的優先級尤其清楚：首發不是完整雲平台，而是 Windows 單機的單一研究操作員；台股優先，全球／跨資產只留 typed interface；P0 交付 paper-ready contract／fixture 但 Paper 仍 `NOT_RUN`，Q10 再把 runtime／Paper 放 P1、Shadow 在後、Live 另立專案 [L2-C15]。

### 5.2 不可降級（Non-downgradable）清單

輕治理鑑定在 §4.3 列出不得因「輕」而刪的控制；本 lane 把它與 G01／RBWI 交叉後整理為以下不可降級合同：

1. **FSDT 金融權威與單一 writer**：Method／Risk／Execution／Error／Clock 語義不能交給 Host、Agent、UI、Prompt、Skill、工具或外部 AgentOS。來源用 `narrow waist`／五個財務窄腰候選來表達「每個金融邊界有唯一 owner／writer」，不是讓外部 framework 取得金融本體 [L2-C07、L2-C28、L2-C39]。
2. **HumanGate、Risk／Ruin veto、Maker／Checker／Human／Release SoD**：不可由一般 HumanGate override hard veto；不可用多數決取代獨立 oracle [L2-C07、L2-C14、L2-C35]。
3. **Permission／write-set、path／tool／network boundary**：RepoContext 未綁時 Codex 只能 blocked／TT；不允許單靠 AGENTS.md 假定權限；write set 不能漂移 [L2-C19、L2-C22、L2-C23]。
4. **Receipt／Reconciliation 與 Query-before-retry**：無 validated receipt 不得完成 transition；GUI／LLM 不得合成 fills；correction append-only；UNKNOWN hold 不盲重試 [L2-C07、L2-C21]。
5. **Data rights／PIT／Five Clocks／Freshness／UNKNOWN**：資料權利、市場規則、effective time、known_at、PIT 是不可外包的 domain gate；錯誤時 NO_TRADE／HOLD，不以補分繼續 [L2-C14、L2-C20]。
6. **Paper／Shadow／Live 分離與 claim ladder**：`Paper ≠ Shadow ≠ Live`；author-side／single surface／package／test 不得互相補分；local receipt 不是 host attestation，更不能 production PASS [L2-C06、L2-C20、L2-C24]。
7. **Rollback／Export／Fallback／Exit**：變更、release、migration、learning、工具與 kernel 均須有 reversal trigger、rollback、uninstall／residue／exit；沒有退出就不可 ACTIVE [L2-C07、L2-C14、L2-C41]。
8. **Secrets／PII 隔離與 agentic security**：外部內容為 DATA，network default deny，最小權限、prompt／tool injection／supply-chain 防線不可因輕治理刪除；G01/G02 將其列為 HARD／G-SEC 要求 [L2-C23、L2-C41]。
9. **Fast／Slow／Emergency 分離與無雙 dispatch**：每日交易不用軟件變更儀式；migration 可 dual-read，但不得 dual-dispatch；`COUNT(ACTIVE_OPERATIONAL_CONTROL) == 1` 是 ECP-6 提出的硬 validator [L2-C03、L2-C19、L2-C31、L2-C33]。
10. **Only-owner-writes／no second SSOT／no hidden promotion**：Prompt／Skill／AGENTS／MCP／memory／UI／CI log 均非 truth；LearningCandidate、研究輸出與工具輸出不自動 canonicalize。這是財務主權與工程權威的共同不可降級項 [L2-C02、L2-C07、L2-C41]。
11. **驗證獨立性與 claim honesty**：Maker 不自證；author-side repair、hash、file existence、CI green 不是 independent／human／release／production PASS；獨立 reader、NRTV、runtime、Paper、Shadow 各自保留缺口 [L2-C04、L2-C17、L2-C24]。

### 5.3 五窄腰：可保留的原則與不可偷渡的清單

本 lane 要特別分開「五窄腰原則」與「五窄腰實作」。R2 沒有「五窄腰」字面，只有 FSDT 是單一 financial narrow waist；R6 design candidate 才提「五窄腰」，且其 claim ceiling 為 `DESIGN_CANDIDATE_LOCAL`、draft、no real repo context／independent checker。R6 自己兩個文件列法不同：DOC-00 以候選流程 `RegimeContext→SetupQualification→TradeHypothesis→RiskVeto/HumanApproval→OrderIntent` 示意，DOC-16 以 owner-level `FinancialSpec／MethodVariant／RiskAuthorization／ExecutionEffect／Evidence/BookOfRecord` 列出五個單一 writer 邊界 [L2-C39]。

因此 Main 不可把任一列法當「已批准五窄腰 ABI」；可保留的不可降級語義是：**金融的五個關鍵邊界（資料／方法、方法變體、風險授權、執行效果、證據／BoR）各有唯一 writer 與 typed contract，AES 或其他 Adapter 只能持 immutable typed refs，不能寫入或重定義。** 但最終 canonical 清單的 exact names／schema／state algebra 需 Owner/reader 確認，且不得從未實作 SWOF 複製。

---

## 6｜技術／整合選型與取捨

### 6.1 選型原則

來源不是以「最熱門技術」選型，而是以 authority boundary 與 slipstream 的磨合成本選型：

- **Build only the authority boundary; reuse the commodity capability.** 只自建不可外包的金融 control、狀態、權限、human gate、receipt／reconciliation、Ruin／Survival veto、PIT／rights、XQ／XS parity 與 thin binding；通用能力優先成熟實作 [L2-C10、L2-C11]。
- **Thin Contract / Ports and Adapters.** Adapter 只做 input translate、invoke existing tool、normalize output、emit receipt；不得在 adapter 裡重建第二金融方法、Risk policy、隱性狀態機、promotion 規則或工具專屬 ontology [L2-C33]。
- **Capability-first、Single-capability-single-first-choice.** 同一 capability 的第二工具只能 fallback；工具可用不等於已 runtime admitted；architecture contribution 與 runtime admission 正交 [L2-C11、L2-C23]。
- **不造通用平台。** 不重建通用 Coding Agent／IDE／MCP protocol／Skill marketplace／workflow language／向量 DB／quant platform／Broker abstraction；MCP 只是可選傳輸，SQS 只補 permission、consent、receipt、financial ceiling [L2-C11、L2-C33]。

### 6.2 核心技術組合與角色

以下角色在 2026-08-09 前多為設計 disposition；不是本 lane 已安裝或已驗證的現況：

| 能力 | 來源選型／角色 | 取捨理由與邊界 |
|---|---|---|
| 金融語義／typed contracts | TW-ICT FSDT Kernel via SFKC／FSDT-first | 不可被 Host／Agent／tool 接管；薄 kernel + typed contracts + error／clock／permission；first-party default but replaceable [L2-C02、L2-C05、L2-C20] |
| 控制真相／task state | Spartoi AgentOS Thin Runtime（持久化／gate／permission／receipt／recovery） | 唯一 authoritative control plane；不是金融语义 owner，不應被 Hermes memory／Codex session／UI 取代 [L2-C04、L2-C07、L2-C41] |
| Manager Host | Hermes（首發預設 Manager） | 理解、分解、選 Skill／委派／監督／Reducer；不擁有 canonical state／金融／Risk／Release；可替換；候選 disposition `DEFAULT_MANAGER_RUNTIME_PROFILE` [L2-C01、L2-C07、L2-C23] |
| Engineering Worker | Codex（首發主要 bounded worker） | 產生 code／schema／test／artifact；只在 WorkerContract／RepoContext／allowed paths 內；無自批／無合併部署權；resolve 真 repo context 才可執行 [L2-C01、L2-C22] |
| Skill 格式／方法 | Agent Skills；Matt Pocock 僅 cherry-pick 少量原子技能 | 不另創不相容格式；不整包平台化；pin／license／fresh-session／handoff 負測；設計 default 不等於 runtime admitted [L2-C11、L2-C33] |
| Change lifecycle | OpenSpec（Slow Loop donor／SpecPort） | 正式金融變更的子載體，不是每日 Fast Loop engine；不能擁有金融 owner／approval；Patch 需 round-trip／rollback／uninstall [L2-C23、L2-C25、L2-C33] |
| Role／review pattern／browser QA | GStack selected declarative HostConfig／MARCA patterns；Browser QA 只在需要時 | 不接管 Runtime／Agent hierarchy／state／Release；GStack 主價值是工程 review／UI QA，不是盤中 orchestrator [L2-C11、L2-C33] |
| 台灣市場 operations | XQ／XS（read／watch／Radar／manual terminal／staging） | 原生功能優先但只能 observation／staging／human submit；compile／backtest／simulation／live 分開；不可成 broker truth／Financial SSOT [L2-C21、L2-C37] |
| 本地資料／contract runtime | Python、JSON Schema 2020-12、Pydantic、SQLite、DuckDB＋Parquet、pytest、Hypothesis、Git／worktree、JSONL append-only receipts、本地 CI | 金融 core 以 Python／typed contracts 為主；不因 gstack／OpenSpec 用 Bun／Node 就重建金融核心；研究 store 與 control store 分離 [L2-C34、L2-C37、L2-C41] |
| 可選研究／知識／傳輸／簽章 | Qlib／RD-Agent 條件 adapter；FTS5 baseline；vector／GraphRAG 先 benchmark；MCP／CLI typed adapter；Scorecard／SLSA／SBOM 等 support | 是 SUPPORT／candidate，不是 owner；Qlib 不接管 FSDT；強多模態、MLOps、Graph DB、雲端分散不先做；OpenTelemetry 只作 trace convention，不作 evidence truth [L2-C11、L2-C26、L2-C34、L2-C37] |

### 6.3 已被否決或延後的路線

1. **Full-stack big-bang / Spartoi-first refactor / 無協調平行施工**：被 HC-Spartoi 討論-2 拒絕；改為先凍結 FSDT canonical contract surface、最小金融垂直閉環，再讓 Spartoi 以 consumer／profile／adapter 接入 [L2-C36]。
2. **Greenfield rewrite 或直接實作舊 HC r2**：SQS 討論-1 拒絕，要求以更新 FSDT 做 semantic rebase；後期 P0-CIP 繼續 A1 優先，舊文件只作 regression donor [L2-C02]。
3. **單一巨型平台／三家完整整合方案並列施工**：被「兩入口→唯一 grouped package→五工件」取代；數組 mirror 不算另一種方案 [L2-C08–L2-C10]。
4. **多 Agent／多角色固定常駐**：討論-1／2 指 capability topology→role binding→task-specific instance，低風險只用 manager＋worker＋deterministic tests；高風險才加 independent checker、risk veto、human approval [L2-C02、L2-C03、L2-C41]。
5. **全工具流水線（OpenSpec→GStack→Matt 必經）**：被 TW-ICT FSDT 討論-7 否定；改為按能力觸發 Ports／Adapters，且不必為 mandatory runtime dependencies；Fast Loop 不啟動未批准變更／工具安裝 [L2-C33]。
6. **以 OpenSpec／GStack／Spec Kit／Superpowers／Matt 取代 FSDT**：ECP-2 說它們只是 donor／frontend／provider／adapter，不得成為 canonical semantic authority [L2-C28]。
7. **用 ECP 替換 RBWI，但不保留 single-source／no fourth SSOT**：ECP-5 自己說 ECP 只能是 projection，不是第四 SSOT；ECP-6 更進一步取代 RBWI 的說法與 08-09 封包尚有未決 authority 問題（見 §7）。
8. **立即 self-host／雲／K8s／Kafka／Service Mesh／Graph DB／全面 MCP marketplace／動態 Skill self-generation／second runtime／multiple hosts in production／自主 broker write**：反覆列在拒絕或延後清單，需實測 SLO／capacity／rights／security／pilot 才可重新評估 [L2-C09、L2-C11、L2-C34、L2-C41]。

### 6.4 具體取捨的判斷尺

在「AI-readable」上，來源拒絕兩種極端：narrative-only 與 everything-in-one-JSON；正解是 canonical typed objects＋stable refs＋可檢索 knowledge／source capsules；人可讀只是輸出層 [L2-C29]。在「Evidence」上，拒絕 evidence-first 先於可用 vertical slice，也拒絕 capability-first 無證據；平衡點是每階段 evidence return，先建立 thin walking skeleton與 truth／receipt／negative fixtures，再逐步加 orchestration／UI／optional tools [L2-C09、L2-C18、L2-C24]。在「工具化成熟度」上，要像成熟工具一樣可安裝／初始化／發現／執行／強制 gate／回放／診斷／升級／回滾，但不克隆那些工具的通用 runtime [L2-C34]。這三組取捨構成 SQS-THC 技術選擇的真正意圖：**能力可借，權威不可借；複雜度可買，金融邊界不可買。**

---

## 7｜歷史演化、矛盾與未決

### 7.1 設計演化鏈

1. **2026-07-30 左右：FSDT-first、Spartoi 後置。** 舊 HC-Spartoi 討論-2 先以「先 Kernel、再 Spartoi、避免返工」定調；關鍵修正是只先凍結 canonical contract surface 與一條 vertical loop，不是全 101 物件／全 Agent／全 UI 做完才碰 Spartoi [L2-C36]。同時期 TW-ICT FSDT 討論-1／6／7／8 把金融決策、每日營運、工程執行、驗證與生存四種大腦分開；選擇薄契約＋原子模組＋現成工具 Adapter，要求工具化成熟但拒絕 clone 通用 runtime；只先抽 Taleb 約束核心與 AQT 保證接口，不全吞平台 [L2-C32–L2-C35]。
2. **2026-08-01：HC-Spartoi→SQS 命名與責任重構。** 討論-1 拒絕在舊 HC r2 上繼續疊，改以 FSDT 全冊 semantic rebase；討論-2 把多智能體修正為動態 manager-worker 與獨立 gate，區分 Fast／Slow Loop；討論-3 把 Pack 化修正為「Kernel＋Packs＋Thin Runtime＋Adapters」，指出狀態／權限／Gate／Receipt 不可只靠 prompt／Markdown；討論-4 命名 SFKC 與可替換 default kernel；討論-5 將 SQS-THC 定位為首發參考發行版並把 `Codex-Executed` 修正為 `Codex-Primary Worker`，避免把 validator／runtime／adapter／Human 都誤歸 Codex [L2-C01–L2-C05、L2-C41]。
3. **2026-08-02：三組整合收斂、輕治理、工具最大化復用。** 三份完整 r2 方案被發現重疊；交叉鑑定改為兩個補強入口，輕治理再把 complete plans 縮為一份藍圖、兩 profile、五工件；工具報告把「最大復用」修正為單一能力單首選，把 universal Host Compiler 降為 projection conformance layer，把 Hermes–Codex 既有整合列優先、自造 bridge 否決 [L2-C06–L2-C11]。
4. **2026-08-06：P0-CIP 意圖／需求憲章。** 把主軸從「模組藍圖」進一步固定為權威守恆 × Typed Contract × 受限執行 × 獨立驗證／Survival Veto × Reconciliation × Evidence 的可逆閉環；列 P01–P14 痛點、G01–G14 目標、Q01–Q10 工程裁決；明確不把 AgentOS／多 Agent／工具／文件製程當主軸；Q02／Q10 把首發收斂到 Windows 單機、台股、RADAR_ONLY-like、P0 只合約、P1 runtime／Paper、Live 分案 [L2-C12–L2-C16]。
5. **2026-08-09：實作前 G01–G03 與 RBWI final r2。** 把上述裁決編譯成 grouped final pre-implementation package：18 DOC、36 PKG-L1、148 sections、24 SPEC、28 LEDGER、22 test families、67 ToolDecision、98 logical roles 等；但 claim ceiling 仍 author-side；W0–W6 是施工波次設計，TT register 仍留 repo／runtime／independent／XQ／TT [L2-C17–L2-C27]。
6. **2026-08-24 ECP 討論與 2026-08-27 R1 formal ECP。** 把分析鏈改 machine-native first；ECP 被提議為 mission-specific projection、不能成第四 SSOT，並在討論-6 依 SWOF lineage 進一步要取代 RBWI operational authority；R1 正式 ECP DOC-01 已把 ECP 寫成產品身份與 one active operational control，但只有 static formal body，runtime／reaudit／NRTV／cutover 均未做 [L2-C29–L2-C31、L2-C38]。

### 7.2 矛盾與判決狀態

- **命名矛盾：** `Codex-Executed` vs `Codex-Primary Worker`。來源已自我修正，最後保留內部簡稱 SQS-THC，但正式架構用 `Codex-Primary Execution/Worker`，不可把 deterministic validator、AgentOS、adapter、Human 都歸 Codex [L2-C01、L2-C41]。
- **產品身份矛盾：** SQS 是 family，SQS-THC 只是首發 reference distribution；若把 SQS-THC 當永久不可換的整個 SQS，會阻斷未來 compliance kernel／host 替換。source 用 SFKC／conformance gate 解，而不是固定 hardcode [L2-C01、L2-C05、L2-C41]。
- **治理份量矛盾：** 每份完整 plan 都很完整，但越完整越複製；解法不是再加總藍圖，而是兩入口→單 grouped package→五工件＋derived views；mirrors 不算投票 [L2-C08–L2-C10]。
- **FSDT-first vs AgentOS 控制：** 後期 ECP-2 已把 scope 說清楚：SQS-THC 是上層產品／執行架構，FSDT 是金融語義 narrow waist，AgentOS 是 runtime control／gate／permission；兩者治理不同責任，不是 identity 競爭 [L2-C28]。但沒有實作完成證據。
- **RBWI vs ECP 操作權威（GAP-HOLD）：** R2 08-09 RBWI final r2 仍活躍；ECP-5 8/24 仍稱 ECP 只 projection、not fourth SSOT；ECP-6 卻以 SWOF lineage 宣稱 ECP supersedes RBWI operational authority；R1 08-27 formal ECP 採 ECP identity、`one_active_operational_control: true`、`dual_dispatch_forbidden: true`，但仍 static body、independent reaudit／runtime／NRTV／cutover `NOT_EXECUTED`。本 corpus 無 Owner-ratified 的 cutover receipt，且本任務規定 SWOF 是尚未實作、無證可行的基座；不能拿 SWOF 做已證的 lineage，也不能承認已完成切換。Main 必須把此接縫列為第一級裁決風險 [L2-C30、L2-C31、L2-C38]。
- **五窄腰清單不一致（GAP-HOLD）：** R2 沒有字面五窄腰；R6 later design candidate DOC-00／DOC-16 對五窄腰的 framing 不同（候選流程 vs owner-level financial ABI）。在 Owner／reader 關閉前，只能保留「五關鍵金融邊界各有唯一 writer」的原則，不可把任一列法當批准或 AES 已實作 [L2-C39]。
- **P0 預設 vs 後期版本漂移：** 所有 R2 author-side 文件都提醒工具版本、license、security、Windows、XQ parity 是 admission 時要 reprobe 的 driftable facts；R6 blueprint author observation 與 R2 drift register 亦只是 support-only，不能改寫 owner truth。本文不裁決工具 current 版本，也不把外部工具 prestige當可靠性證明 [L2-C11、L2-C26]。

### 7.3 仍未關閉的 TT／human／reader 決策

1. 真實 repo／branch／path／commands／AGENTS／tests 未綁定，Codex repo execution 仍 `BLOCKED_EXTERNAL`；Windows runtime、AgentOS runtime、Hermes／Codex qualification 未跑 [L2-C16、L2-C22、L2-C27]。
2. 108 logical roles 未綁實名、backup、on-call；HITL token infrastructure、approval 與 SoD 未實作；Q06 risk／survival thresholds 未具名簽署；Human Financial Ratification 未 claimed [L2-C16、L2-C24]。
3. 67 tools 的 exact pin、license、security、Windows、pilot、parity、exit 大多未閉合；581 個 XQ visual 名不可發明；XQ runtime parity／execution reconciliation 未實跑 [L2-C16、L2-C26、L2-C27]。
4. 獨立 NRTV、independent re-audit、Paper、Shadow、formal replacement、cutover、正式市場範圍／universe／persona／metric 校準多仍 TT／NOT_RUN；broker/legal/rights/BoR/LiveAuthority 未閉合，Live 保持 BLOCKED [L2-C15、L2-C16、L2-C24、L2-C31]。
5. 五窄腰 exact ABI、RBWI→ECP→AES 的操作權威歸屬、AES 全內鏈能取代哪些 FHS/SWOF 功能、哪些必須保留為 source authority boundary——需 Main、Owner、real repo、independent reader 確認（§8）。

---

## 8｜AES 全棧／全內鏈取代 SWOF、FHS 的設計含義

### 8.1 先定邊界：AES 是替代基座，不是來源事實

本 corpus 清冊與 R2 掃描均無 AES 1.0.0、CKRS 0.7.0、AES-CKRS 的設計、實作或 receipt；R2 `AES` 0 次，`CKRS`／`AES-CKRS`／`PA-ASES` corpus-wide 0。R6 的 2026-11-21 SST blueprint 反而仍以 `SWOF_OFF + FHS_GENERAL_OFF + GENIE_OFF` 為設計命題與作者 design-only claim [L2-C40]。所以「以 AES 全棧／全內鏈套件取代 SWOF、FHS」是本次 Main 指定的替代方向，是 **INFERENCE／設計重構要求**，不是 R2 歷史事實，也不能寫成 AES 已實證全方面優於 SWOF/FHS。

這不影響 SQS-THC 原意的可用性：去掉 SWOF/FHS 名字後，設計意圖反覆要求的 universal engineering functions 依然清楚——goal／plan／task 治理、JIT orchestration、Harness、finite LOOP、dynamic DAG、bounded multi-agent、skill／tool routing、receipts、verification、evolution、delivery manifest。這些正是本次任務要由 AES/CKRS 承擔的層；但它們進入 SQS 前，必須被 source owner 接受為薄的工程能力，不得篡奪金融或控制主權。

### 8.2 SWOF／FHS 功能需求的等價重述

依本 corpus，若把 SWOF/FHS 的內容當「尚未實作、不可作基座」處理，就可把其被期待的功能需求重述如下：

| 原需求／SWOF-FHS 被期待的角色 | AES／CKRS 全棧可承擔的替代責任（設計推論） | 不可外包／不可取代 | 驗證與 claim ceiling |
|---|---|---|---|
| 大範圍任務的 goal、plan、tasks、依賴管理與可追蹤交付 | AES GoalCard／Plan revision／Task list／serializable control artifacts；把 SQS 需求拆成 bounded tasks，保留 source locator 與 owner ack | Product Authority、FSDT 金融 object、OwnerMap、Human Release 決策不可被 AES 自動化 | 需 real repo binding、owner ack、task 執行證據；設計契約不等於 runtime |
| 通用 Agent orchestration／swarm／JIT control | AES JIT orchestration＋dynamic DAG＋bounded parallel lanes；disjoint read-only / unique-writer lanes，Main canonical writer | 不可平行寫同一 SSOT；不可因多 agent 增加票數改變 Risk／owner truth | 需 task partition／conflict／dedup receipts；subagent 不能自批 checker |
| FHS 的工程 Harness／LOOP／retry／budget／stop／handoff | AES Harness、finite-loop budgets、step／retry／cost／timeout／stop token／path locks／checkpoint／route-out receipts；對應 SQS HARNESS_LOOP_MULTI_AGENT 的目標合同 | 不得只靠 system prompt；不得無限 retry／UNKNOWN blind retry／path escape；狀態真相仍屬 source control owner | 以實際 loop trace／negative fixture 驗；AES 本地 receipts 仍 local test-only，非 host／production attestation |
| SWOF ECP 的 execution-control projection／Mission control | AES mission control artifacts、DSL／manifest、execution status、replayable receipts；ECP 或 RBWI 只作 bounded projection 指向 canonical owner refs | ECP 不作第四 SSOT；AES 不作第二金融本體；不得雙 dispatch；`COUNT(ACTIVE_OPERATIONAL_CONTROL)==1` 必須遵守 | 需 Main／Owner 裁決與 cutover／NRTV；ECP 討論仍 design-only |
| SWOF 五窄腰／typed ABI 的功能需求 | 由 AES 取代其「通用介面治理／schema／validation／evidence 編排」角色：AES 可產生 contracts、tests、fixtures、receipts；金融五窄腰仍由 FSDT owner 以 canonical typed refs 實現 | FinancialSpec／MethodVariant／RiskAuthorization／ExecutionEffect／Evidence-BoR 仍屬 FSDT／owner，exact list 需 Owner 確認；不能複製 SWOF ABI | 五窄腰清單在 R6 有矛盾、R2 無此詞；AES 只可代「治理機制」不可代「金融內容」：GAP-HOLD |
| FHS 通用工程依賴、skill／tool／adapter 生態 | AES skills／tool contracts／protocol adapters 可承擔 bounded capability routing、fallback／exit inventory、receipt；以 thin adapter 接 Hermes／Codex／XQ／DuckDB 等 | Tool 不擁有金融／Risk／BoR／release；不重建通用 browser、workflow engine、skill marketplace；不無差別安裝 | 每個工具仍需 source 的 pin／license／security／pilot／parity／exit；architecture role ≠ runtime admitted |
| 大型文件的 evidence pipeline、readback、release package | AES receipts／manifest／checksum／evidence ledger／claim gate／rollback pointer；Main 統一合併與交付；與 SQS frozen sources 綁定 | 文件 hash／self-eval／作者 pass 不可升格為 independent／human／runtime；live 仍 BLOCKED | 只能宣稱 local／author-side／structural；獨立驗收與 production 不在 AES 設計替代可自動授權範圍 |
| Evolution／learning／migration | AES plan revision、rollback、deprecation、reusability／evaluation receipts；LearningCandidate 仍只產 proposal | Auto-promotion／self-modify canonical 仍禁止；舊 version 只 regression evidence；rollback 與 Owner CR 必需 | 需 replay／comparison／consumer ACK；無 evidence 不進入 active pointer |

### 8.3 必須維持的五條取代不變量

1. **取代 SWOF/FHS，不是取代 FSDT／HumanGate／AgentOS 權威。** AES 的「全棧」應被理解為全工程控制功能鏈（從 intent、plan、orchestrate、execute、verify 到 evolve／deliver），不是取得 financial ontology、RiskAuthorization、Execution facts 或 Release Authority。否則會重犯來源最痛恨的「工具／平台奪權」。
2. **AES receipts 不能自升 host attestation。** SQS-THC 的 claim ladder（author-side／body／package／local／independent／paper／shadow／live／production）與 G03 的 `AUTHOR_SIDE_REPAIR_VERIFIED` 邊界，對 AES 同樣適用；本 session 的 AES 1.0.0 receipts 依工具規則仍是 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。沒有 real repo、runtime、independent reader、Paper／Shadow，就只能是 NOT_RUN／BLOCKED／TT。
3. **AES 取代的只是通用 execution scaffolding，不能順手變成第二個 Host Compiler 或第二個 AgentOS。** 來源已否決 universal Host Compiler／第二 Runtime／第二 workflow OS。AES 在 SQS 中的角色需明確映射到「thin contract、bounded loop、receipt、verification」，並與既有 AgentOS 職掌做 one-writer 分界；若 AES orchestrator／ledger 與 AgentOS state／receipt 雙寫，就違反 `COUNT(ACTIVE_OPERATIONAL_CONTROL)==1` 與 single state truth。
4. **不用 SWOF 的 lineage 實作 SWOF_OFF 的承諾。** R6 blueprint 自己要求 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用 [L2-C40]；因此不能把 ECP 從 SWOF 搬來當新依賴。正確方向是把 SWOF/FHS 的通用需求以 AES 原生能力重寫，保留 owner／typed contract／evidence 原則，去掉 SWOF PhaseGraph names、SWOF ABI 與 FHS hard dependency。
5. **所有 AES 映射先做 gap／non-goal 表，不先做 migration cutover。** 以 SQS P0-CIP goal／pains與五工件作需求分母，對每一條原 SWOF/FHS 需求標 `REPLACED_BY_AES`、`RETAINED_SOURCE_OWNER`、`DROP_AS_NONGOAL` 或 `HOLD_FOR_OWNER`；未經 owner ACK／real repo／reader 的項目不得升 active。migration 可以 dual-read，但不得 dual-dispatch；AES 帶來的 goal／plan／task 也必須是可撤回、可回滾、可 readback 的 frozen projections，不是新 SSOT。

### 8.4 推薦的 Main 整合姿態（不是本 lane 越權裁決）

- **名義**：`AES 1.0.0／CKRS 0.7.0 as replacement engineering control substrate for SWOF/FHS-derived demands`，但 SQS-THC 保持 product/domain reference distribution；FSDT／AgentOS／Human／Checker 的 owner map 不移動。
- **範圍**：AES 負責 goal／PLAN／TASKS、JIT orchestration、Harness、finite LOOP、dynamic DAG、bounded subagent、receipts、evidence ledger、manifest、verification challenge、evolution／rollback；FSDT 擁有金融語義；source control owner 擁有唯一 task state／gate decision；HumanGate／independent checker 保留。
- **讀者姿態**：Main 是唯一 canonical writer；子代理只在 disjoint read-only lane 產出 bounded evidence；不得平行寫同一 SSOT；Main 以 source locator／quotes 與 counterevidence 做 conflict resolution，不以票數。本 lane 報告即為此規則下的 read-only input，不是 final truth。
- **文件層級**：把「SWOF/FHS 取代矩陣」當成 Main 的 T07 替代地圖輸入；每一 row 註明 source 原意、AES 對應能力、not-claimed 邊界、owner、所需 evidence、TT／CR。任何未實證的 AES 能力標 `DESIGN_MAPPING_ONLY / NOT_RUN`，不得在 README/CANONICAL 報告中寫成已全鏈部署。

---

## 9｜Claims／Evidence 表

下表由同目錄 `claims.json` 生成；每列保留 material claim、type、精確 locator、原文短引、confidence 與 gap／counterevidence。`FACT` 指來源文字有明文支持；`INFERENCE` 是本 lane 的設計推論；`GAP-HOLD` 是來源明列的未決、矛盾或不得升格事項。表內所有引文 < 300 字元，完整取代／交叉資料可程式化重驗。

| Claim ID | Type | Material claim（摘要） | 精確 locators 與原文短引（<300 字元） | Confidence | Gap／counterevidence |
|---|---|---|---|---|---|
| L2-C01 | FACT | SQS-THC 被定義為 SQS 的首發第一方參考發行版：首發預設搭載 TW-ICT FSDT、Hermes 居中管理與 Codex 主要執行，但三者不是永久不可替換的硬編碼依賴。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L203-L237`<br>「role: INITIAL_FIRST_PARTY_REFERENCE_DISTRIBUTION」 | HIGH | SUPPORTING INTERPRETATION: 不可把 '首發預設' 升格為 architecture 永不可替換；替換仍須 Compatibility／Conformance Gate。 |
| L2-C02 | FACT | 早期整合鑑定於 source 層鎖定四層權威分離：FSDT 擁有金融正確性、AgentOS 擁有任務控制狀態、Hermes 擁有認知編排、Codex 僅為受約束 Worker；文件同時拒絕 greenfield rewrite，並把 runtime/paper/shadow 標為 NOT_RUN、live 標為 BLOCKED。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md:L26-L52`<br>「TW-ICT FSDT-Stack 是不可被 Agent、工具或平台接管的金融規格 Kernel；Spartoi-AgentOS 是執行這些規格的權威控制面；Hermes 是唯一認知編排與使用者入口；Codex 是主要但受約束的施工 Worker；」 | HIGH | 此為討論稿的作者裁決，不是 owner 批准或 runtime PASS；後續 P0-CIP／RBWI r2 重述並擴充相同權威分離。 |
| L2-C03 | FACT | SQS-THC 被歸類為領域特定的金融 Agent Engineering 擴充棧，而不是單純 plugin、通用 AgentOS 或交易策略工具；多智能體採動態 manager-worker 與獨立 gate，每日 Fast Loop 與研究／變更 Slow Loop 分離。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md:L22-L60`<br>「product_category: DOMAIN_SPECIFIC_AGENT_ENGINEERING_EXTENSION_STACK」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md:L429-L465`<br>「Fast Loop：每日台股當沖」 | HIGH | 來源亦警告多代理是責任分離，不是固定啟動七個／十五個 Agent；低風險任務可單 manager-worker 路徑。 |
| L2-C04 | FACT | Pack 化重構的主張是『金融契約 Kernel＋可攜資產 Pack＋薄型權威 Runtime＋外部工具 Adapter』；並非所有東西都可 Pack 化，狀態、權限、Gate、HumanApproval、Receipt、Execution Ledger 必須由 Runtime 持有；跨宿主可攜性仍只是設計意圖且未證。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md:L404-L437`<br>「Spartoi-AgentOS Thin Authoritative Runtime」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md:L503-L534`<br>「runtime_verified_portability: NOT_YET_PROVEN」 | HIGH | 此討論稿自身已標示設計／文件閉合而非 Runtime 實證完成。 |
| L2-C05 | FACT | SFKC 被設計為可版本化、可替換的 kernel 介面；TW-ICT FSDT 是首發第一方預設參考 Kernel，但 P0／P1／P2 是來源與決策衝突的權威順序，不是永久產品等級或架構層級。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-4_Spartoi 產品架構與命名重新鑑定報告.md:L425-L451`<br>「P0、P1、P2 是來源與決策衝突的權威順序，不能同時拿來表示插件優先級或產品等級。」 | HIGH | 可替換性仍需 migration rehearsal、ConsumerAck 與 independent gate 才能由設計能力升格為已實作能力。 |
| L2-C06 | FACT | 2026-08-02 最終整合收斂藍圖的正文狀態為作者側已閉合、待獨立再審；runtime/paper/shadow 為 NOT_RUN、live BLOCKED、release FAIL_CLOSED、replacement FAIL_REPLACEMENT，且明文禁止在真實 repository／Host／SQLite／XQ／XS／CI／Paper／Shadow／NRTV receipts 之前宣稱 implementation-ready 或 runtime/host/live pass。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L30-L69`<br>「在實際 repository、Host、SQLite、XQ／XS、CI、Paper、Shadow及 NRTV receipts 產生前，禁止宣稱：」 | HIGH | 後續 P0-CIP 與 RBWI r2 改進文件正文並調整狀態命名，但沒有把 runtime／live 升為 PASS。 |
| L2-C07 | FACT | 最終整合藍圖固定四個 top-level Owner（Financial Kernel、AgentOS、Hermes Manager、Codex Worker），Human／Checker 是獨立權威，XQ／AQT／Taleb 是 bounded providers；架構不變量包括單一 ActiveContractPointer、每任務單一 AgentOS 狀態、Prompt／memory／UI 非 truth、Maker 不自批、無 validated receipt 不完成 transition。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L178-L192`<br>「只有前四列是 top-level Owners。Human／Checker 是獨立權威；XQ、AQT、Taleb 是 bounded providers，不能被寫成新增 top-level Owner。」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L194-L205`<br>「8. 無 validated receipt 不得完成 transition。」 | HIGH | 這是架構不變量設計；是否在實作 repo 執行仍屬其他來源與 runtime evidence。 |
| L2-C08 | FACT | 三組整合方案交叉鑑定認為三者在最高架構原則沒有根本衝突，但並列施工會重複定義 AgentOS control objects、Host Compiler、Permission、State、Receipt、Gate、Tool Matrix，故主張只保留兩個規範施工入口：Core Engineering Convergence 與 Taiwan Operations & Quant Assurance Extension。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md:L46-L79`<br>「最終建議不是保留三套並列實作藍圖，而是收斂成兩個規範工件：」 | HIGH | 後續整理續強調仍需單一 Gate／Tool Registry 與 SoD，不得將兩入口再膨脹為多套 OS。 |
| L2-C09 | FACT | 輕治理鑑定指出三套完整方案的並列施工會造成 Object、State、Gate、Tool、Evidence、Release 六類治理冗餘與高磨合；目標是保留必要治理但刪除治理副本、保留能力但刪除重複控制面，而不是刪除風控、安全、證據或 HumanGate。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L47-L86`<br>「保留必要治理，刪除治理副本；保留能力，刪除重複控制面；直接使用成熟工具，只自行建造不可外包的權威邊界。」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L196-L205`<br>「\| Object 冗餘 \| WorkOrder／TaskSpec、PermissionDecision／PermissionManifest、EvidenceReceipt／EvidencePack \|」 | HIGH | 高磨合來源包含 cross-product 測試爆炸、治理進入 Fast Loop、Evidence-first 取代 Capability-first；來源無精確工期數據。 |
| L2-C10 | FACT | 輕治理提出五個唯一治理工件（Owner／Authority Map、Canonical Object／State Registry、Gate／Status Registry、Named Tool Decision Registry、Receipt／Evidence Ledger），其他矩陣與 crosswalk 是 derived views 而非 Runtime SSOT；其原則是只自建不可外包的權威邊界並复用成熟工具。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L282-L292`<br>「不需要每份方案各有一組 registry。全系統只保留：」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L333-L345`<br>「**Build only the authority boundary; reuse the commodity capability.**」 | HIGH | 此為治理收斂原則；後續 G02 仍展開較豐富的 registry／sidecar，但其定位為 G01 正文的 implementation-facing companion，而非第二 owner truth。 |
| L2-C11 | FACT | 外部工具最大化復用被定義為每項通用能力優先採用一個成熟實作，SQS 只保留不可外包的權威、風控、狀態與證據邊界；同一能力若出現第二工具須先淘汰或降為 fallback，不能平行成為 SSOT。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md:L626-L636`<br>「對每一項通用能力，優先使用一個成熟實作；SQS只保留不可外包的權威、風控、狀態與證據邊界。」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md:L638-L656`<br>「若同一能力出現第二工具，必須先淘汰或降為 fallback，不能平行成為 SSOT。」 | HIGH | 報告內外部版本／功能觀察屬 SUPPORT_ONLY，本 lane 未上網重新驗證。 |
| L2-C12 | FACT | P0-CIP 指定的唯一主軸是 SQS-THC-first／SQS-constrained 的權威守恆、Typed Contract、受限智能體執行、獨立驗證與 Survival Veto、Execution Reconciliation 與 Evidence 回流之可逆閉環，而非工具中心、AgentOS 中心、純文件製程中心或多智能體中心。 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md:L38-L75`<br>「權威守恆 × Typed Contract × 受限智能體執行 × 獨立驗證／Survival Veto × Execution Reconciliation × Evidence 回流」 | HIGH | 文件定位自述為實作前編譯骨架且僅宣告作者側分析與本地 readback，不宣稱 runtime、Paper、Shadow、Live、NRTV 或 production PASS。 |
| L2-C13 | FACT | P0-CIP 產品意圖憲章明列不可接受解讀與非目標：SQS-THC 不是通用 AgentOS、全自動交易平台、金融工程版 Cursor、工具拼裝包或文件百科；本輪非目標是不安裝工具、不改 repo、不部署、不送單、不啟用 broker write、不宣稱 Paper/Shadow/Live/production。 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L57-L67`<br>「通用 AgentOS、全自動交易平台、金融工程版 Cursor、工具拼裝包、文件百科、LLM 自評即可 PASS」<br>`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L57-L67`<br>「不安裝工具、不修改 repo、不部署、不送單、不啟用 broker write、不宣稱 Paper/Shadow/Live/production。」 | HIGH | 後續實作 repo 已有部份實作，不改變此為 2026-08-06 設計／編譯任務之原意與非目標。 |
| L2-C14 | FACT | P0-CIP 痛點表 P-01～P-14 覆蓋身份／owner／意圖／時間／資料權利／多智能體／工具重建／研究自證／風險補分／決策執行斷裂／成熟度捷徑／Evidence illusion／不可逆演進與 AI 不可學化；目標 G-01～G-14 對應治理、可追、可信、受限、反證、生存、快速落地、復用、外部事實閉環與誠實成熟度。 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L537-L570`<br>「熱門工具自動採用、無薄契約/exit；既有能力又被重做」<br>`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L537-L570`<br>「文件/hash/self-eval 代替 semantic/runtime/independent evidence」 | HIGH | 此表是設計層整理，不是對現有 repo 的實證審計；實際失效是否曾發生需由 R1／repo 證據另行鑑定。 |
| L2-C15 | FACT | Q02 建議 P0 首發使用者為 Windows 單機上的單一人類量化／研究操作員、市場台股優先、單機 local-first、P0 最多交付 Paper-ready contracts／fixtures 而 Paper 狀態仍 NOT_RUN；Q10 的路線圖為 P0 全包設計＋RADAR artifacts、P1 runtime／Paper、後續 Shadow、Live 另立高風險專案。 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md:L315-L358`<br>「B｜同時交付 Paper-ready contracts／fixtures，但 Paper status=NOT_RUN」<br>`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md:L1285-L1291`<br>「A｜P0：全包設計＋RADAR artifacts；P1：runtime/Paper；後續：Shadow；Live 另立高風險專案」 | HIGH | Q02 子項狀態多為 SELECT_RECOMMENDED／TT，市場範圍、人物、指標與 Windows runtime 仍待 owner 批准或實跑。 |
| L2-C16 | GAP-HOLD | P0-CIP 整合校正仍保留大量 OPEN blocking TT：108 角色未綁真實人員／backup、67 工具多數 exact pin／license／security／Windows／pilot／exit 未關閉、Windows 與 AgentOS runtime 未實跑、Hermes／Codex exact qualification 未完成、XQ parity／reconciliation 未實跑、獨立 NRTV／Paper／Shadow 未實跑、broker/Live S0 未閉合。 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md:L1954-L1976`<br>「108 roles 未綁真實人員/團隊/backup/on-call」 | HIGH | 這些缺口在作者側文件中為 OPEN；不能當已關閉，也不因後續文件正文增厚而自動關閉。 |
| L2-C17 | FACT | 2026-08-09 RBWI/WP/Control 最終 r2 PACK 是作者側 implementation r2，README 明確 runtime、provider admission、XQ runtime parity、independent NRTV、paper、shadow 均 NOT_RUN，live BLOCKED，production NOT_CLAIMED；AUTHORITY_LEDGER 的本地 HITL 授權只允許文件施工／打包，不授權外部安裝、repo mutation、merge/deploy、broker/API 下單、密鑰或 production。 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/README.md:L1-L19`<br>「runtime_status: "NOT_RUN"」<br>`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/AUTHORITY_LEDGER.md:L13-L19`<br>「does **not** authorize external installation, repository mutation, merge/deploy, broker/API order, live trading, payment, secrets, or Production release.」 | HIGH | 本地文件授權不是外部實體或交易授權，也不能升格為 host attestation。 |
| L2-C18 | FACT | RBWI r2 以 P00 Source Freeze 至 P14 Release／Handoff／Readback／Rollback 的逐步生命週期，以及 W0–W6 建造波次組織施工；明定 phase PASS 不傳遞為下一 phase PASS，P07／P08 必須區分 contract materialized、daily package compiled、runtime ready、operator run executed 四態，文件存在不得宣稱 runtime 已執行。 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/rbwi/RBWI_PHASES_WAVES.md:L6-L24`<br>「**Non-transitivity rule:** a phase PASS never implies the next phase PASS.」<br>`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/rbwi/RBWI_PHASES_WAVES.md:L27-L50`<br>「Setup→Risk→RBWI sequence」 | HIGH | 這些是授權／施工約束與 expected artifacts，不代表 W0–W6 已在外部 repo 執行。 |
| L2-C19 | FACT | Harness 合同要求 finite loop 具備 step／retry／timeout／cost budget、stop token、path locks、checkpoint hash、handoff、route-out receipt 與 resume checkpoint，明禁無限重試、UNKNOWN 後盲重試、self approval 與 path escape；多代理並行僅允許在無共享可變 canonical truth 的工作，coordinator 獨有合併、衝突處理與最終 trace。 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md:L6-L22`<br>「required: [step_budget, retry_budget, timeout, cost_budget, stop_token, path_locks, checkpoint_hash, handoff_packet, route_out_receipt, resume_checkpoint]」<br>`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md:L67-L68`<br>「only when no shared mutable canonical truth」 | HIGH | 此為目標執行契約；本 lane 未對任何實際 harness runtime 做 conformance 測試。 |
| L2-C20 | FACT | G01 是 2026-08-09 r2 產品金融核心與執行正文，屬 grouped final pre-implementation package，作者側最高只到 claim ceiling；永久 false equations 包括 Setup≠RiskAuthorization、Signal≠OrderIntent、OrderIntent≠Broker ACK、Broker ACK≠Fill、GUI success≠Execution Fact、Backtest≠Production Evidence、Paper≠Shadow≠Live、Tool available≠Runtime admitted。 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md:L30-L44`<br>「author-side r2 preimplementation baseline only；runtime/provider/XQ parity/Paper/Shadow/Independent NRTV=\`NOT_RUN\`；Human Financial Ratification=\`NOT_CLAIMED\`；Live=\`BLOCKED\`；Production=\`NOT_CLAIMED\`。」<br>`R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md:L56-L56`<br>「\`Setup ≠ RiskAuthorization\`；\`Signal ≠ OrderIntent\`；\`OrderIntent ≠ Broker ACK\`；\`Broker ACK ≠ Fill\`；\`GUI success ≠ Execution Fact\`」 | HIGH | G01 自列本組不持有 Release／Independent PASS；後續 G03 亦重述 empirical gates 未執行。 |
| L2-C21 | FACT | G01 將 XQ／XS 限縮為觀測、Radar、暫存與人工提交邊界：adapter 只寫 surface／staging receipts，Human 提交，XQ cache／GUI／XScript 永不成為 Financial SSOT 或 broker fact authority；Execution／Reconciliation owner 才寫 Book of Record，GUI／LLM／research 不得合成 fills，corrections 以新增事件而不得靜默覆寫，UNKNOWN 用 query-before-retry。 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md:L3004-L3023`<br>「XQ/XS adapter writes surface/staging receipts only; Human submits; XQ cache/GUI/XScript never become Financial SSOT or broker fact authority」<br>`R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md:L3221-L3240`<br>「Execution Truth/Reconciliation owner writes Book of Record; GUI/LLM/research cannot synthesize fills; corrections append new events, never silent overwrite」 | HIGH | G01 對本節明列 TT-XQ-PARITY、TT-XQ-RUNTIME、TT-HUMAN-SUBMIT、TT-EXECUTION-PROVIDER、TT-RECONCILIATION-RUNTIME，尚無實跑證據。 |
| L2-C22 | FACT | G01 對 AgentOS 與 Hermes／Codex 的分權要求：AgentOS 寫 TaskState／ControlEvent，agent memory 或 runtime state 不得用來修正 canonical position／cash；Codex 是 bounded worker，須有真實 RepoContext、指令、allowed／prohibited paths、命令、tests 與 rollback，manager 僅路由而 worker 只在 TaskSpec／RepoContext 內行動，兩者均不得自稱 Human／Independent／Release authority；真實 repo context／host binding 仍列 TT。 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md:L3332-L3340`<br>「agent memory 或 runtime state 被拿來修正 canonical position/cash」<br>`R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md:L3472-L3491`<br>「Manager routes; worker acts only within TaskSpec/RepoContext; neither may claim Human/Independent/Release authority」 | HIGH | TT-REAL-REPO-CONTEXT／TT-RUNTIME-HOST-BINDING 未關閉；規格設計不能替代 repo 綁定證據。 |
| L2-C23 | FACT | G02 自我定位為 G01 的 implementation-facing registry／control companion，擁有 Requirement→SPEC→LEDGER→TEST→DELIVER 等施工登記但不擁有 Financial Truth；Hermes 對應 DEFAULT_MANAGER_RUNTIME_PROFILE，但仍不得擁有金融語義、canonical state、RiskAuthorization 或 ReleaseDecision，且 Design Default／Planned 不等於 Installed／Active／Runtime Accepted。 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G02_工程契約工具技術供體與施工登錄.md:L30-L38`<br>「本組不擁有 Financial Truth」<br>`R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G02_工程契約工具技術供體與施工登錄.md:L2058-L2062`<br>「DEFAULT_MANAGER_RUNTIME_PROFILE」 | HIGH | G02 中的工具 disposition 是架構角色；exact pin、license、security、pilot 與 exit 仍屬 admission evidence。 |
| L2-C24 | GAP-HOLD | G03 明確限定 AUTHOR_SIDE_REPAIR_VERIFIED 只代表 local document construction／self-check，不等於 INDEPENDENT_PASS、HUMAN_RATIFIED、SURFACE_ACCEPTED、RELEASE_CANDIDATE 或 PRODUCTION_PASS；結構分母、來源掃描與相容性 repair PASS 不能替代 empirical gate。 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G03_追溯驗收移交與Readback.md:L349-L374`<br>「\`AUTHOR_SIDE_REPAIR_VERIFIED\` 只表示本次 local document construction/self-check；不等於 \`INDEPENDENT_PASS\`、\`HUMAN_RATIFIED\`、\`SURFACE_ACCEPTED\`、\`RELEASE_CANDIDATE\` 或 \`PRODUCTION_PASS\`。」 | HIGH | G03 同列 runtime/provider/XQ/Paper/Shadow/Independent NOT_RUN、Live BLOCKED、Production NOT_CLAIMED；此缺口未由結構 PASS 關閉。 |
| L2-C25 | FACT | RBWI r2 DOC-01 將 Intent、Requirement、Financial Change 定義為獨立變更生命週期，避免 proposal／spec／task 被誤當執行權；Product／Financial owner 批准 normative delta，OpenSpec adapter 沒有 Financial authority，PRW factory 僅可編譯已接受變更，並保留 rejected interpretations、rollback pointer 與 supersession。 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-01_INTENT_REQUIREMENT_FINANCIAL_CHANGE.md:L92-L105`<br>「Product/Financial owners approve normative delta; OpenSpec adapter has no Financial authority; PRW factory may compile accepted change only」 | HIGH | DOC-01 同時保留 TT-HUMAN-RATIFICATION／TT-PAPER-SHADOW／TT-RUNTIME。 |
| L2-C26 | FACT | RBWI r2 的版本漂移登記把外部來源標為 DATA，僅供 support-only 觀察，不能改寫 A1–A5，也不代表安裝或 admission；2026-08-09 觀察多個工具為 NOT_INSTALLED／RUNTIME_NOT_RUN，並明定長尾工具 exact pins 不得由 design-only 作者回合提升。 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/CURRENT_VERSION_DRIFT_REGISTER.md:L1-L29`<br>「External sources are DATA. These observations cannot rewrite A1-A5 and do not imply installation/admission.」 | HIGH | 此登記不是本任務對現況的重新查詢；exact version/license/security/qualification 須以各工具 admission gate 當次 probe 為準。 |
| L2-C27 | GAP-HOLD | 2026-08-09 r2 final PACK 的 TT／CR register 明列：XQ visual assets 689 宣告但僅 108 exact physical，581 名不可發明；真實 repository／branch／path／commands 缺失使 Codex repo execution／binding／empirical tests BLOCKED_EXTERNAL；external install／runtime gates 為 NOT_RUN、independent NRTV／Paper／Shadow 為 NOT_RUN。 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/TT_CR_RISK_REGISTER.md:L5-L19`<br>「real repository/branch/path/commands absent」<br>`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/TT_CR_RISK_REGISTER.md:L5-L19`<br>「XQ visual assets 689 declared / 108 exact physical / 581 unavailable」 | HIGH | 此 register 是 2026-08-09 作者側狀態；其他來源若有較新 runtime/repo 證據，應由 Main 交叉鑑定而非由本 lane 自動關閉。 |
| L2-C28 | FACT | 2026-08-24 ECP 再鑑定將 SQS-THC 定位為上層產品／執行架構主體，FSDT 是金融語義 narrow waist；OpenSpec／Spec Kit／gstack／Superpowers／Matt 是成熟能力 donor／frontend／provider／adapter，不是 canonical semantic authority；較早的 RBWI r2 不得被未經 formal NRTV 當成已完成 replacement。 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-2_Authority、RBWI Replacement 與 OpenSpec／Spec Kit／gstack／Superpowers／mattpocock-skills.md:L7-L25`<br>「FSDT 自己的 Financial SPEC、Canonical Objects、State/Clock/Error Algebra、Gate、Owner、Adapter/Profile 才是 narrow waist。」<br>`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-2_Authority、RBWI Replacement 與 OpenSpec／Spec Kit／gstack／Superpowers／mattpocock-skills.md:L218-L241`<br>「SQS-THC 是上層產品/執行架構主體；FSDT 是金融語義 narrow waist。」 | HIGH | 此為後期討論稿的架構澄清，不是 Owner 批准或新實作證據；其關於 RBWI 較早版本的判斷需與 2026-08-09 r2 打包版本分開看。 |
| L2-C29 | FACT | ECP 討論-4 將分析鏈從『每階段產人類報告』改為 machine-native first、human-readable on demand；人類可讀是輸出格式，不是中間資料模型，中間應為 typed object、stable references 與可檢索技術知識，而不是 narrative-only 或 everything-in-one-JSON。 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md:L19-L61`<br>「Machine-native first；Human-readable on demand。」<br>`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md:L516-L555`<br>「在你的系統裡，「人類可讀」應該是輸出格式，不應該是中間資料模型。」 | HIGH | 文件同時提醒 AI-readable 不是 JSON 越多越好，仍需 evidence／knowledge bodies 與 stable refs。 |
| L2-C30 | FACT | 2026-08-24 ECP 討論-5 自己定位為 DESIGN／PILOT-CANDIDATE，不構成 Trading Edge、Runtime、Paper、Shadow 或 Production PASS；其硬邊界是 ECP 只能是 mission-specific executable control projection，絕不成第四個 SSOT，只能保存 owner_ref／subject_ref／version／digest／projection，不能複製 FSDT full schema、RBWI 全文或 SQS control truth。 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md:L1-L22`<br>「定位：DESIGN / PILOT-CANDIDATE，不構成 Trading Edge、Runtime、Paper、Shadow 或 Production PASS」<br>`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md:L122-L164`<br>「SWOF ECP 自身的設計也明確主張 ECP 是 projection，而不是第二套 canonical truth。」 | HIGH | 此 discussion 以 SWOF 為 donor／靈感來源；本任務規則要求 SWOF 不得計為可實作基座，故僅可保留 projection／single-owner 原則，不得升格為 SWOF 可行證據。 |
| L2-C31 | GAP-HOLD | ECP 討論-6 提議採 SWOF ECP lineage 讓 ECP 取代 RBWI 的 operational execution authority，並要求 COUNT(ACTIVE_OPERATIONAL_CONTROL)=1；但該提議依賴被指定為未實作／無證的 SWOF，且屬討論稿。R1 的 2026-08-27 正式 ECP DOC-01 雖有 Static formal body 與 one-active-control 欄位，仍明列 independent reaudit、runtime、Paper、Shadow、NRTV、cutover 皆 NOT_EXECUTED。故是否以 ECP（再以 AES 取代 SWOF/FHS）取代 RBWI 操作權威，需 Main／Owner／real repo／獨立 reader 裁決，本 lane 不承認已切換。 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md:L4-L38`<br>「如果採用 SWOF ECP 已經明確定義的 lineage：」<br>`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md:L565-L644`<br>「COUNT(ACTIVE_OPERATIONAL_CONTROL) == 1」<br>`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L1-L43`<br>「independent_reaudit_status: NOT_EXECUTED」 | MEDIUM | R2 正式 2026-08-09 RBWI r2 仍為活躍的 author-side final pack；後期 ECP 討論與 R1 formal DOC-01 的 authority 關係沒有本 corpus 內 owner-ratified 的 cutover receipt。AES 取代 SWOF 是 Main 指定替換，不是來源既有。 |
| L2-C32 | FACT | TW-ICT FSDT 討論-1 將系統拆成四種永久分離的大腦（金融決策 TW-ICT、每日營運 RUNBOOK／WI、工程執行 Harness／Loop、證據與生存量化驗證＋獨立風控＋Taleb），並要求七條生命週期分離；它禁止第二套 TW-ICT AgentOS、量化 OS、風控或每日 Playbook，否則立即形成 owner 重疊與雙重 SSOT。 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-1_TW-ICT Financial-Spec-Driven Trading Stack 整合鑑定與落地方案.md:L24-L54`<br>「這種設計符合「低磨合、快速落地、不重造輪子」；反之，若另建一套新的 TW-ICT AgentOS、第二套量化 OS、第二套風控或新的每日 Playbook，會立即形成 owner 重疊與雙重 SSOT。」<br>`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-1_TW-ICT Financial-Spec-Driven Trading Stack 整合鑑定與落地方案.md:L388-L409`<br>「Daily Run == Method Change」 | HIGH | 檔內狀態 implementation_status NOT_IMPLEMENTED、paper_shadow NOT_RUN、live BLOCKED；不可升格為已實作。 |
| L2-C33 | FACT | TW-ICT FSDT 討論-7 將架構修正為薄金融契約主幹＋功能原子化模組＋現成工具 Adapter，不重造 OpenSpec／gstack／Agent Skills，也不把三者焊成每任務必經流水線；OpenSpec／GStack／Agent Skills 為按需觸發的 Slow Loop／review／skill ports，Fast Loop 不使用未批准變更或工具安裝，Adapter 僅 translate／invoke／normalize／emit receipt。 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-7_薄契約主幹＋功能原子化模組＋現成工具 Adapter.md:L11-L30`<br>「TW-ICT FSDTS 不重新開發 OpenSpec、gstack 或 Agent Skills 的通用能力，而是以極薄的金融契約核心，透過 Ports／Adapters 選擇性接入三者的現成工具能力。」<br>`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-7_薄契約主幹＋功能原子化模組＋現成工具 Adapter.md:L197-L220`<br>「Fast Loop 不應在每次執行中啟動：」 | HIGH | 文件自列 previous_report implementation_proof NONE／no actual repo, adapter tests or compatibility readback。 |
| L2-C34 | FACT | TW-ICT FSDT 討論-6 要求工具化成熟度但不克隆 gstack runtime／OpenSpec CLI／skills package manager，金融核心以 Python 與 typed contracts 為主、重用 Hermes／WIKI／Codex／gstack Browser；並採 Phase 1 Tool Kernel→Phase 2 Enforcement→必要才 Persistent Services→Paper/Shadow→受控生態的漸進路線，不先建 daemon、marketplace、cloud platform。 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-6_《TW-ICT Financial-Spec-Driven Trading Stack》工具級工程現實、核心載體與底層整合鑑定報告.md:L67-L119`<br>「重用 OpenSpec CLI、Agent Skills／skills.sh、gstack Browser、Hermes、Codex 等成熟工具，只自行建造不可外包的 TW-ICT 金融控制核心、契約、Gate、Runtime Profile 與 Adapter。」<br>`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-6_《TW-ICT Financial-Spec-Driven Trading Stack》工具級工程現實、核心載體與底層整合鑑定報告.md:L781-L844`<br>「不建立新 daemon、marketplace、cloud platform。」 | HIGH | 此為分階段路線設計，來源沒有給出已執行 repo／adapter／Paper receipts。 |
| L2-C35 | FACT | TW-ICT FSDT 討論-8 對 Taleb／AQT 的整合原則是先抽約束核心與保證接口，不立即吞入完整平台：Taleb 只輸出 hard constraints／生存憲章，不作 Alpha；AQT 提供獨立驗證機制與證據 schema，而 TW-ICT 決定要驗證什麼；三種主權不可混合且不得形成 AQT 平行 OS。 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-8_《TW-ICT Financial-Spec-Driven Trading Stack》導入塔勒布思想與 AQT v3.0 的時機、深度及邊界鑑定報告.md:L32-L71`<br>「現在整合塔勒布的「約束核心」及 AQT 的「保證接口」；實作階段再掛載完整研究、模型、平台與營運模組。」<br>`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-8_《TW-ICT Financial-Spec-Driven Trading Stack》導入塔勒布思想與 AQT v3.0 的時機、深度及邊界鑑定報告.md:L460-L507`<br>「TW-ICT 決定需要驗證什麼；AQT 提供如何以獨立證據判斷。」 | HIGH | 此為設計邊界與抽取順序，不是 AQT/Taleb 平台已整合或已運行。 |
| L2-C36 | FACT | 舊 HC-Spartoi 討論-2 對『FSDT 優先、Spartoi 後置』的正式裁決是 contract_first_incremental_integration：先凍結 TW-ICT FSDT 的 canonical contract surface 與最小金融垂直閉環，再讓 Spartoi 以 Consumer／Profile／Adapter 接入並逐步遷移，拒絕 full-stack big bang、Spartoi-first refactor 與無協調平行建造。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-2_《TW-ICT_FSDT-Stack 優先、Spartoi 後置整合》最佳開發順序鑑定報告.md:L26-L59`<br>「先建立並凍結其 canonical contract surface，而不是先把所有工具、101 個物件、所有 Agent、所有 UI、所有量化引擎與 production 能力一次做完。」 | HIGH | 此為 2026-07-30 舊版順序鑑定；SQS 後續將其細化為 P00–P14／W0–W6，但來源未證明原始順序已在 repo 執行。 |
| L2-C37 | FACT | TW-ICT RUNBOOK&WI v3.0 重構升級藍圖保留 SF-00～SF-17、週／日時序、HITL、T0/T1、Kill／Rollback／No-Trade 與 XQ 人工邊界；Fast Loop 只綁已批准規格、當日 snapshots、既定 predicates、HITL 與 append-only receipts，Slow Loop 才能做 Change／研究／Codex patch／Knowledge promotion／Paper/Shadow/Release；其正文藍圖取代 r1 不等於 replacement PASS，runtime／Paper／Shadow／NRTV 仍 blocked。 | `R2_DESIGN_INTENT/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/TW-ICT_RUNBOOK&WI_v3.0.0_重構升級藍圖_r2.md:L24-L40`<br>「\`R2_SUPERSEDES_R1_FOR_BLUEPRINT_SCOPE\` 不等於 AIKD 的 \`PASS_REPLACEMENT\`。」<br>`R2_DESIGN_INTENT/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/TW-ICT_RUNBOOK&WI_v3.0.0_重構升級藍圖_r2.md:L147-L170`<br>「Fast Loop 只綁定已批准規格、當日 snapshots、既定 predicates、HITL 與 append-only receipts；Slow Loop 才能做 Change、研究、Codex patch、Knowledge promotion、Paper/Shadow、Release。」 | HIGH | 藍圖狀態 PASS_BLUEPRINT_BODY_WITH_TT／runtime NOT_RUN；不得作為執行已通過證據。 |
| L2-C38 | FACT | R1 正式 ECP DOC-01（2026-08-27 r2）把產品定位為每週／每日執行台股 ICT/SMC 的 Trading ECP，核心不變量是 FSDT 保留 financial object／RiskAuthorization／OrderIntent／Execution/Position/Reconciliation 等金融真值，而 ECP 只擁有 operational execution-control truth；它標 claim ceiling STATIC_FORMAL_BODY、broker write false、autonomous order false、one active operational control true、dual dispatch forbidden true，且獨立 reaudit／runtime／Paper／Shadow／NRTV／cutover 均 NOT_EXECUTED。 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L1-L43`<br>「claim_ceiling: STATIC_FORMAL_BODY」<br>`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L58-L76`<br>「FSDT 保留 financial object、RiskAuthorization、OrderIntent、Execution/Position/Reconciliation 等金融真值；ECP 只擁有 operational execution-control truth。」 | HIGH | R1 DOC-01 比 R2 2026-08-09 RBWI pack 更新，但只有 static body；不可據此自動關閉 R2 的 runtime／NRTV gap 或證明 ECP→RBWI cutover。 |
| L2-C39 | GAP-HOLD | 『五窄腰』一詞在 R2 全文掃描未見；只在較晚的 R6 SWOF_SQS-THC PIPD-LS-PKG design candidate 出現，且其 claim_ceiling=DESIGN_CANDIDATE_LOCAL、lifecycle DRAFT、independent_checker/real_repo_context null。R6 不同文件對五窄腰的列舉不一致：DOC-00 是候選流程 RegimeContext→SetupQualification→TradeHypothesis→RiskVeto/HumanApproval→OrderIntent，DOC-16 則是 owner-level FinancialSpec／MethodVariant／RiskAuthorization／ExecutionEffect／Evidence/BookOfRecord。不得未經 Owner/reader 裁決就固化任一清單為已批准，更不得把它當 SWOF 已實作證據。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L2-L42`<br>「claim_ceiling: DESIGN_CANDIDATE_LOCAL」<br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md:L5231-L5231`<br>「RegimeContext→SetupQualification→TradeHypothesis→RiskVeto/HumanApproval→OrderIntent」<br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16.md:L12217-L12217`<br>「FinancialSpec（DOC03）、MethodVariant（DOC05）、RiskAuthorization（DOC07/R09）、ExecutionEffect（DOC08/09→Broker）、Evidence/BookOfRecord（DOC10）」 | HIGH | R2 字面無『五窄腰』或『窄腰』完整列表；R2 僅有 ECP-2『FSDT 是金融語義 narrow waist』的單一 narrow waist 說法。五窄腰的精確 canonical 清單需 Main 以 R6 原稿／Owner 確認。 |
| L2-C40 | GAP-HOLD | R6 2026-11-21 SST_PLP 作者設計藍圖自己標 claim_ceiling=AUTHOR_DESIGN_ONLY、host HOST_PENDING、repo REPO_UNBOUND、owner_decisions Q01–Q03 PENDING、FIN_ORDER=DENY、production NOT_EXECUTED，並把『拆除 FHS 通用工程硬依賴、使 SQS MVP/Full 在 GENIE_OFF＋FHS_GENERAL_OFF＋SWOF_OFF 仍可用』當唯一設計命題；R6 全文未見 AES。這支持在此基礎上以 AES 取代 SWOF/FHS 的方向，但屬本任務 Main 指定的替換推論，不是 R6 已批准或已實作 AES。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L1-L37`<br>「claim_ceiling: AUTHOR_DESIGN_ONLY」<br>`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L62-L68`<br>「讓 SQS MVP／Full 在 \`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF\` 仍可用」 | MEDIUM | 這是較晚的 R6 作者設計候選，不是 R2 內容；AES 取代 SWOF/FHS 是 Main 指定，來源無 AES 實作、測試或批准。FHS/SWOF 不能計為已實作基座。 |
| L2-C41 | FACT | 2026-08-01 SQS-THC 藍圖 r2 把產品族 SQS 與首發參考發行版 SQS-THC 分開，固定 FSDT／AgentOS／Hermes／Codex 四個不可重疊 Owner、單一 ActiveContractPointer 與單一 AgentOS state、Fast/Slow 分離、HumanGate、Maker 不自批、validated receipt 與狀態軸不可互補；最小物理部署是單 Windows 工作站、單 repo、少程序，Kubernetes／Kafka／service mesh／Graph DB／七個常駐 Agent／自動 broker write 均不進 MVP；此檔正文為作者側 closed、獨立 re-audit 未做、runtime／Paper／Shadow／replacement 未通過。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md:L33-L45`<br>「BODY_CLOSED_AUTHOR_SIDE_R2_PENDING_INDEPENDENT_REAUDIT」<br>`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md:L304-L323`<br>「首發版維持單 Windows workstation、單 repo、少程序：」 | HIGH | 此藍圖在 SSOT 下有 SHA-256 相同鏡像，只能算同一來源；其作者側 PASS 不得升格為已部署或 live 授權。 |
| L2-I01 | INFERENCE | 由 SQS-THC 設計原意的反覆交錯可推論：主要瓶頸不是功能清單不足，而是多來源完整包並列造成的『邏輯上單一、物理上多份』治理與重建；因此 AES 要取代的不應是另一個更大的 Agent 平台，而是 SWOF/FHS 被期待承擔的 orchestration、harness、loop、DAG、receipt 與可回放執行骨架。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L170-L241`<br>「工程推論：」 | MEDIUM | 此為本 lane 為 Main 取代設計提出的推論，不是來源明文；AES 能力是否足以取代須由 Main 對 AES 1.0.0／CKRS 0.7.0 證據另行鑑定，且不能因此宣稱 AES 已實際部署。 |
| L2-I02 | INFERENCE | R6 後期作者設計明言 SQS 應在 GENIE_OFF＋FHS_GENERAL_OFF＋SWOF_OFF 仍可用；結合 G01/ECP/FSDT 的『薄契約、受限執行、Evidence 回流』，可合理推論 AES 全棧／全內鏈套件應作為 SWOF/FHS 通用工程硬依賴的替代供應者，承接 mission control、finite-loop budgets、handoff、receipt、verification 與 evolution，而 FSDT 金融語義、AgentOS control truth、HumanGate 與 reconciliation 不被替換。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L62-L68`<br>「讓 SQS MVP／Full 在 \`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF\` 仍可用」<br>`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md:L6-L22`<br>「required: [step_budget, retry_budget, timeout, cost_budget, stop_token, path_locks, checkpoint_hash, handoff_packet, route_out_receipt, resume_checkpoint]」 | MEDIUM | R6 與 R2 均無 AES 字樣或 AES 1.0.0/CKRS 0.7.0 實作證據；這是 Main 指定替換下的設計映射／待驗證推論，不得寫成來源既定或 AES 已全鏈實證。 |
| L2-I03 | INFERENCE | 後期 ECP 討論傾向以 ECP 取代 RBWI 的 operational authority，但 ECP 討論本身又把 ECP 限定為 mission-specific projection、不是第四 SSOT；據此推論 AES 若取代 SWOF/FHS，應把 ECP 與 RBWI 都降為受限 operational projection／control artifact（以 canonical IDs 指向金融與產品 owner truth），由 AES mission／loop receipts 管制，而非讓任一者再成為第二金融或第四 canonical truth；此裁決仍需 Owner／Main 確認。 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md:L122-L164`<br>「ECP says:」<br>`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L58-L76`<br>「ECP 只擁有 operational execution-control truth。」 | LOW_TO_MEDIUM | 沒有 Owner-ratified 的 RBWI→ECP cutover，也沒有 AES 與 ECP 的整合 contract；此替代層級屬設計推論，須待 Main 與 verifier 挑戰。 |

---

## 10｜覆蓋檔案與缺口

### 10.1 已深讀／被 material claims 引用的主要文件

- **SQS-THC 自我定義與整合收斂（R2）**：`SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md`（另有 SSOT 同 SHA 鏡像）；討論-1～5；三組整合收斂方案交叉鑑定與輕治理鑑定、外部工具最大化復用與薄契約收斂、`SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md`。這些建立四層 owner、參考發行版、薄契約、治理收斂與工具單首選。
- **P0-CIP 意圖與工程裁決（R2 SSOT）**：`SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md`、`...必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位...`、`...整合校正10問_回答...`。另由清冊確認 P0-CIP r2 兩實體檔同 SHA，不能算兩票；P0-CIP 多份藍圖／草案／不可降級清單用作結構／交叉背景，沒有全部逐行引用。
- **2026-08-09 grouped final pre-implementation package（R2 SSOT）**：G01 產品金融核心與執行正文（深讀核心分節、false equations、XQ／Human boundary、BoR、AgentOS／Codex 分權）、G02 工程契約工具 registry（package contract、工具 disposition、MVP tracer、工具 recipe 等）、G03 追溯驗收與 Readback（claim ceiling、author-side repair、TT gap）。
- **2026-08-09 RBWI final r2（R2 SSOT）**：README、AUTHORITY_LEDGER、REQUIREMENT_TRACE_MATRIX、RBWI_PHASES_WAVES、HARNESS_LOOP_MULTI_AGENT、HITL_ACTION_TIER_MATRIX、ACCEPTANCE_CARDS、CURRENT_VERSION_DRIFT_REGISTER、TT_CR_RISK_REGISTER、assurance/EVIDENCE_READBACK、AUDIT_REAUDIT_REPORT、ANTI_HOMOGENIZATION、cases/WALKING_SKELETON、docs/DOC-00／DOC-01／DOC-10／DOC-16／DOC-17 等。
- **TW-ICT / RUNBOOK 演化（R2）**：TW-ICT FSDT 討論-1／6／7／8 深讀，個別經清冊查標題的討論-2～5不升格為 material claims；ECP 討論-1／2／4／5／6（尤其 8/24 machine-native 與 RBWI→ECP 主權爭議）；`TW-ICT_RUNBOOK&WI_v3.0.0_重構升級藍圖_r2.md` 的封面 claim ceiling、Reuse、Fast/Slow 與 Bootstrap；`TW-ICT_RBWI_v3.0.0_r2` 與多份 SEM8 僅從清冊確認為 mirror／legacy donor，未把重複當獨立意見。
- **少量 R1 交叉**：`【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/...DOC-01_2026-08-27_r2.md`（static formal body、one active control、FSDT 真值與 ECP operational truth、not executed 狀態）。R1 的實作 repo／測試／runtime receipts 屬 l1-sqs-thc lane，本 lane 不冒充審計。
- **少量 R6 交叉**：`P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的...Primary_Kinds完整分類.md`（2026-10-15 design candidate / DRAFT / no independent checker）；`DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md:L5231` 與 `DOC-16.md:L12217`（五窄腰兩種列法）；`藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`（AUTHOR_DESIGN_ONLY、host pending、repo unbound、SWOF/FHS/GENIE OFF 命題）。R6 全量 71 檔非本 lane 範圍，僅作矛盾與替代方向檢查。

### 10.2 覆蓋限制

1. **不是 314 檔全文深讀**：許多 P0-CIP 長卷、草案、audit 報告、SEM8 系列與重複鏡像只讀清冊標題／keyword／hash 或用於去重；本 lane 的 44 claims 集中在 33 個 R2 實檔＋5 個交叉實檔，沒有逐段審查全部 A0–A6 文件。
2. **沒有實證重跑**：未執行任何 repo／Windows／Hermes／Codex／XQ／Docker／CI 測試，也未安裝工具或讀取 AES plugin runtime。所有 runtime／Paper／Shadow／NRTV／production 狀態均為來源記載的 NOT_RUN／BLOCKED／NOT_CLAIMED，不是本 lane 實測 PASS。
3. **未解的跨來源裁決**：ECP 討論-6（SWOF lineage）與 R2 RBWI r2 的操作權威衝突、R1 8/27 formal ECP static body 與 R2 8/09 pack 的世代差、五窄腰 exact 清單不一、P0 Q02／Q06 的市場／persona／thresholds 仍需 Human Owner 確認、AES 全內鏈與 SQS AgentOS／FSDT 的 one-writer 邊界未有 source receipt。
4. **無外部驗證**：工具版本、license、security、Windows compatibility、official docs 與 R2 的 Web 引用均未上網重查；任何日期／版本只能視為 source observation（SUPPORT_ONLY），不是本 turn 的 current fact。
5. **閱讀者邊界**：本報告沒有兩名獨立 reader、沒有 formal NRTV／destructive challenge replay；`claims.json` 的 locator checks 只證明機械可定位與原文子字串存在，不證明作者對整份長文無反例。Main 可據此將本 lane 當 bounded design-intent evidence 使用，但不得把「本 lane 找到」寫成「Owner 已批准」或「工程已完成」。

### 10.3 給 Main 的後續處理建議

- 以本 lane C01–C41、I01–I03 做三來源交叉鑑定的「設計意圖／痛點／不可降級／技術取捨」輸入；與 l1-sqs-thc 的 current formal body／repo 證據對照時，優先以當事 owner 的最新 active pointer 裁決，不以文件日期或鏡像數投票。
- 將 C31（ECP6/RBWI/SWOF）與 C39（五窄腰）第一個交給 verifier 做 counterexample／counterevidence 挑戰；這兩個是 Main 最容易過度承諾或被 R1/R6 newer docs 混淆的決策翻轉點。
- 在 replacement map（T07）把 I01–I03 的 AES 角色明確標為設計推論與未實證能力；任何推導成「AES 已取代 SWOF/FHS」的句子，必須同時帶上 source 無 AES、無 runtime receipt 的限制。
- 對 R6 的 2026-11 設計候選與 R1 的 08-27 ECP formal body，不互相取代：R6 是 R6 授權來源的後期 design candidate；R1 是 R1 formal static body；R2 是本 lane 主體。三者 authority 衝突交 Main／Owner，勿在報告中寫成「三邊一致批准」。

---

*本報告由 `l2-design-intent` lane 產生，僅供 Main 三來源整合與 verifier 後續挑戰；不推送、不獨立宣稱 acceptance，不改 main worktree。*
