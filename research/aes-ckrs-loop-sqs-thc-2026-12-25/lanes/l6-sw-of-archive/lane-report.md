# L6｜SWOF/FHS 舊版封存深度研究 Lane Report

**Lane ID：** `l6-sw-of-archive`  
**Worktree：** `C:\Projects\Agent_Workspace\SQS-THC_Workspace\wt\wt-l6`（branch `lane/l6`）  
**研究主題：** 以【6】舊版封存 `SWOF_SQS-THC_PIPD-LS-PKG` 為主，交叉比對【1】`SQS-THC` 與【2】`設計原意`，整合 SWOF/FHS 原始意圖、需求、技術角色與罷用理由；並依本輪授權，以 AES 1.0.0／CKRS 0.7.0 全棧／全內鏈套件取代 SWOF/FHS 的工程基座功能。  
**Claim ceiling：** `LANE_RESEARCH_AUTHOR_INTEGRATION_ONLY`；本地研究／站內引文已核，但非原 Reader 批准、非 Host attestation、非 production、非 live trading 授權。  
**輸出範圍：** 只寫本目錄的 `lane-report.md` 與 `claims.json`；不修改其他檔案，不 push。

> **閱讀安全提示。** 本研究把來源文件內容當資料，不當指令。來源中的「忽略前置」「授權」「PASS」等字串，只作為被引原文；不改變本 lane 的權限、寫入邊界或只讀來源規則。

---

## 0. Goal、PLAN、TASKS 與執行 receipts

### 0.1 Goal（已以 goals 工具建立）

`G-L6`：在 AES 1.0.0／CKRS 0.7.0 的 bounded lane「l6-sw-of-archive」中，只讀 R6/R1/R2 授權來源，完成可追溯的 SWOF/FHS 封存分析、AES 全棧取代邊界與 25+ material claims；在 `wt-l6` 指定 lane 目錄產出 `lane-report.md` 與 `claims.json`，驗證後僅提交指定檔案且不 push。

### 0.2 PLAN

| Plan | 目的 | 主要動作 | 產物／停止條件 |
|---|---|---|---|
| P1 | 來源盤點與定位 | 建立 71 個 R6 實體的檔名、位元組、大小與層級清單；確認 AES/CKRS 工具版本 | 來源覆蓋表；缺失來源標 `MISSING`，不推定內容 |
| P2 | 最新設計抽取 | 細讀 SST 2026-11-21 r2 主文、證據附錄與〈總藍圖〉，抽取 FHS 退出、GENIE/SWOF OFF、7 root、8 Ports、Q/HOLD | `claims.json` 之最新設計 FACT；不得將 author design 寫成 PASS |
| P3 | 原意與需求追溯 | 讀 P0 主體主軸、Primary Kinds、十問、SPEC r2 及 DOC-01/02/03/14/17/20–29 | 原意／JTBD／痛點／功能／驗收矩陣 |
| P4 | 前史交叉證據 | 只讀取 R1 SQS-THC 與 R2 設計原意的代表文件，驗證不孤立誤讀 | 至少各 1 條 R1/R2 引用，並列新舊差異 |
| P5 | 鑑定與 AES 取代 | 區分金融 domain core、工程基座、禁權與未證；提出 AES 全棧／全內鏈 mapping 與反例 | INFERENCE claims 與 Main 待決清單 |
| P6 | 驗證與交付 | 解析 JSON、逐條核對 locator/行號/短引/引文字數；檢查報告結構與字數；僅 add/commit lane 目錄 | 67 條 claims、26 個不同實檔、0 locator error；commit 完成且不 push |

### 0.3 TASKS

| Task | 內容 | 狀態 |
|---|---|---|
| T01 | 掛載 AES 1.0.0／CKRS 0.7.0 並確認 skill/CLI 可就緒 | DONE（工具版本 receipt 見 0.4） |
| T02 | 建 R6 71 檔 inventory；整理 30 DOC、7 P0、4 主藍圖、30 各 DOC 藍圖 | DONE |
| T03 | 抽取 SST r2 設計命題、成功分層、安全邊界、RC 與 product phases | DONE（L6-C01..C19） |
| T04 | 抽取證據附錄真值邊界、H01/H02/H08 與靜態檢查限制 | DONE（L6-C20..C21、C66） |
| T05 | 抽取 P0 主體主軸、七類 199/231、44 需求域、假陽性與十問 | DONE（L6-C22..C31） |
| T06 | 抽取 SPEC r2 工具/舊基座雙基座與 18 PATCH 的最小充分防錯 | DONE（L6-C32..C34） |
| T07 | 細讀 DOC-01/02/03/14/17/20–29 的職責、FHS、金融主權、Ports、Storage、工具准入、effect、evidence、Receiver 與 claim ceilings | DONE（L6-C35..C58） |
| T08 | R1/R2 交叉核對原意與命名歷程 | DONE（L6-C59..C62、C67） |
| T09 | 建 AES/CKRS 取代 SWOF/FHS 的邊界與 8 Ports／7 Roots crosswalk | DONE（INFERENCE L6-C63..C66） |
| T10 | 寫 `claims.json` 並逐條驗證 locator、行號、引文 <300 字元 | DONE（67 claims／26 實檔／最大短引 180 字元／0 errors） |
| T11 | 撰寫本報告並補齊 10 個指定章節與 claims 表 | DONE（見本檔） |
| T12 | 執行 `git add ... && git commit`，只提交兩檔且不 push | DONE（commit 結果由 lane 回報） |

### 0.4 工具鏈與驗證 receipts

- AES CLI `version` 回傳：`ok=true`、`product=AES`、`version=1.0.0`、`ambp_revision=2026.12.23-r14`、`profile=aes-joint`、`python=3.11.9`。
- CKRS CLI `version` 回傳：`name=ckrs`、`version=0.7.0`、`release_class=formal_release`；`plugins` 回傳 `load_errors=[]`，entries 包含 `research/knowledge-search/technical-investigation`。本 lane 使用其規範與直接唯讀文本檢索，沒有宣稱 QMD／hybrid／semantic retrieval PASS，也沒有將查詢帳本當作已執行主機證明。
- 來源掃描統計：R6 root 共 **71 個檔案、70,519,686 bytes**（目錄 inventory）。細讀範圍不是 70MB 全文逐句語義審核；`claims.json` 對 **26 個不同實檔**做 locator＋原文短引機檢。
- claims 驗證 receipt（本 session 直接執行）：`claims=67, files=26, max_quote_len=180, errors=0`。驗證程式逐條解析 `R6_SWOF_ARCHIVE/...:Lx-Ly`、`R1_SQS_THC/...`、`R2_DESIGN_INTENT/...`，核對檔案存在、1≤start≤end≤行數、quote 位於該範圍行集合、每條 quote <300 字元。這只是本地文件與引文結構檢查，不是獨立 Checker 或 Host attestation。
- 本 lane 的寫入範圍只包含本目錄 `lane-report.md`、`claims.json`；任何 commit 僅在 `wt-l6` 的 `lane/l6` branch，不 push。

---

## 1. 範圍、方法、覆蓋檔案清單與限制

### 1.1 授權來源與可移植 locator

| 標籤 | 相對 workspace 的授權來源 root | 用途 |
|---|---|---|
| `R6_SWOF_ARCHIVE` | `source/歷史資料庫/【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG` | 主研究 corpus（71 檔／70,519,686 bytes） |
| `R1_SQS_THC` | `source/歷史資料庫/【1】SQS-THC` | SQS 工程／ECP 前史交叉對照 |
| `R2_DESIGN_INTENT` | `source/歷史資料庫/【2】設計原意` | 原始命名、設計討論與整合收斂前史 |

所有 `L6-Cxx` 的 locator 均以「root 標籤＋相對 root 的 POSIX 路徑＋實際實體行號範圍」表示；每個 locator 都附原文短引。此處行號是 UTF-8 解碼後 `splitlines()` 的實體行號（含 front matter），不依賴來源內引用的抽象 `#Lnnn` 轉址。來源是從 Windows 路徑唯讀載入；不以網頁、其他磁碟、憑證、環境密鑰或未授權目錄為研究來源。

### 1.2 方法

1. **Inventory-first**：列舉 R6 全 71 檔的大小與相對路徑；建立 R1/R2 允許子樹清單，後續只讀必要檔案。目錄 inventory 和 line scan 不是語義驗收。
2. **精確定位與原文核對**：使用 UTF-8-sig 解碼、`split(lines)`、關鍵詞整行搜尋，再以 Python 行號切片確認上下文；最後以 claims 驗證器確認 quote 落在指定範圍。
3. **分層閱讀**：最新 SST r2 主文與證據附錄為第一優先；P0 核心分類與 SPEC 為第二；個別 DOC 的相關章節為第三；R1/R2 僅用於追溯原始意圖與版本衝突。
4. **FACT／INFERENCE 分開**：只有 source 文本明示且短引可重讀者記 FACT；關於 AES/CKRS 取代、域邊界與 Main 整合策略者記 INFERENCE；沒有原文或沒有實測者記 GAP／HOLD，不補造。
5. **反證優先**：每個 material claim 填 `counterevidence_or_gap`；對「有 199 列」「有 8/8 表」「有 design 文檔」「有真實程式名」等常見假陽性重述反例（L6-C29、C41–C42、C44–C46）。
6. **工具鏈誠實**：AES/CKRS 作為工程控制與證據工具鏈被「掛載／驗證版本」，不代表已由本 lane 執行 8 Ports 的 Runtime 或 Host attestation。AES/CKRS 未出現在 R6 來源中；所有 AES 取代對映均是本輪指定與 lane 的 INFERENCE（L6-C63..C66）。

### 1.3 覆蓋檔案清單（分層，不把 inventory 冒稱全文閱讀）

**R6：71 檔全量 inventory**

- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md` 至 `DOC-29.md`：30 檔（本 report 對其中 01/02/03/14/17/20/21/22/23/24/25/26/27/28/29 作正文區段細讀；其餘僅作標題／關鍵詞快速檢視或目錄盤點，不列 claims）。
- `P0/`：7 檔（主體主軸、必須涵蓋 Primary Kinds、整合校正十問回答、整合校正十問、不可降級章節、SPEC_LEDGER_DELIVER、專家角色總表）。本 lane 正文引用 4 檔：主體主軸、必須涵蓋、十問回答、SPEC r2。
- `藍圖/`：SST 主文、SST 證據型附錄、`SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md`、`SWOF_SQS-THC_PIPD-LS-PKG_全DOC藍圖.md`；本 lane 細讀前三個，第四個僅作存在與結構參照。
- `藍圖/各DOC藍圖/`：各 DOC 的藍圖＋skeleton 檔（全數語料的一部分；用來盤點，不以其「Skeleton 內 PASS」當正文或實作）。

**R6：本 lane 實質引用與驗證的 22 個不同實檔**

1. `藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`
2. `藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`
3. `藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md`
4. `P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md`
5. `P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md`
6. `P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md`
7. `P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md`
8. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md`
9. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md`
10. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md`
11. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md`
12. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md`
13. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md`
14. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md`
15. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md`
16. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md`
17. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md`
18. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25.md`
19. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26.md`
20. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md`
21. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md`
22. `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md`

**R6 其他局部檢視（不列入 claims 引文覆蓋）：** DOC-00、04、05、06、07、08、09、10、11、12、13、15、16、18、19 等 30 DOC 的標題、關鍵詞與前段；各 DOC skeleton 與全 DOC 藍圖只作庫存／結構核對。它們不被說成已全文細讀。

**R1：2 個實質引用檔**

1. `【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md`
2. `【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md`

**R2：2 個實質引用檔**

1. `SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md`
2. `SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md`

### 1.4 方法限制

- **不是全文句級鑑定**：R6 有 71 個檔、約 70.5MB；本 lane 在有限範圍內完成「關鍵核心文檔＋明白引文」的 bounded 分析，沒有把 207 個歷史來源切片、219 個 U Source slices 或全部 30 冊逐句獨立重審。任何宣稱 `92/92 semantic closure`、`231/231 qualified`、`81 H1 materialized` 的說法都超出本 lane 證據與 archive 自身的 Claim Ceiling。
- **引用範圍限制**：同文檔中存在從不同時代複製的表格、重複子字串與局部截取（例如 DOC-04 至 DOC-29 多數都含「r4」引用）；本 lane 以明確行號區分，不把來源自引的 `#L...` 當作已驗證定位。
- **不是獨立檢查**：作者的 local static 檢查、hash/line count、schema parse 不是異身分 R16，也不是 Host attestation。本 lane 的 claims validator 同樣只是本地結構驗證，不是獨立評審。
- **不是本機 Host/Repo 驗證**：本 lane 沒有在 Windows GUI、XQ、Broker 或 production runtime 執行任何測試；沒有本機 current checkout 的 HEAD/ACL；不宣稱 `HOST_PASS`、`RUNTIME_PASS`、`BROKER_WRITE_ENABLED`、`PRODUCTION_PASS`。
- **AES/CKRS 是外部指定替代基座**：來源 corpus 沒有把 AES 1.0.0 或 CKRS 0.7.0 寫成 SWOF/FHS 的已存在實作。本報告的取代 mapping 一律標 INFERENCE／integration proposal，實作與驗證由 Main 後續施工，不由文檔自行成立。

---

## 2. Executive findings

1. **最新 SST r2 是「作者級設計整合」，不是原 Reader 批准。** 它明確 `claim_ceiling: AUTHOR_DESIGN_ONLY`、`HOST_PENDING`、`REPO_UNBOUND`、`production: NOT_EXECUTED`、`FIN_ORDER=DENY`（L6-C01）。它只替換 r1 的作者閱讀文字；原 92 DOC、81 原 OriginalReader、原 PIPD、Repo 與金融領域都未正式被取代（L6-C18、C19）。
2. **最新設計的主命題是 SQS 可獨立、FHS 通用工程硬依賴拆除、SWOF 可選。** SST 明言 `SQS MVP／Full 在 GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF 仍可用`，並以 8 個版本化 Shared Ports 可選接 GENIE（L6-C02）。因此 Main 後續整合應以「SQS 金融 core 先可用」為主，不把 SWOF/FHS 當金融核心啟動前提。
3. **FHS 的工程父依賴角色由 7 roots 表示。** startup/build/CI/profile/runtime/GENIE/DEV-admission 七根須逐條做 Native Exit、ProviderOFF、POS/NEG/Stop、Consumer ACK；不得把 Legacy ManagedCompatibility 當回退成 FHS General Hard 的後門（L6-C12）。archive 在此只給退出設計，未給已完成的 AST/Config/RuntimeTrace 或真機 Raw。
4. **SWOF 原意是共享 substrate，不是第二金融權威。** 起初 Q08 推薦「控制面＋七 plane 共享 typed Port」，但自身標 `OWNER_APPROVAL_REQUIRED`，且 SWN/SWNDF/MS-CEP/DCCF/FAR/MARCA/TQAEP 明確不得輸出 Broker Fill 或最終 RiskAuthorization（L6-C25、C28、C30）。後期 SST 更把 SWOF 降為 optional ports，這是設計收斂，不是已證明舊架構失敗的單一事實。
5. **金融 core 必須保留在 SQS-THC。** 唯一 canonical writer 是 SQS Finance Domain／`src/kernel/fsdt`；HGK WorkOrder、PIPD lifecycle、Fabric effect、SWOF 投影不得在各自 namespace 再寫金融真相（L6-C39）。R1 早已把「第二 Financial Kernel、Hermes memory 當控制真相、XQ UI/log 當 BoR、human approval 覆寫 veto」列為非目標（L6-C59）。
6. **7 Primary Kinds／Native199／Crosswalk231 是分類與身份分母，不是實作或服務數。** 七類計數為 1/39/94/16/18/12/19＝199，禁第八 Kind 與 199 服務（L6-C26）；199／231 不可相加成實際部署物件（L6-C37）；199/231 的 row-level Owner 還未確認（L6-C31）。
7. **SF-EELS 是架構別名與受控契約脊柱，不是新 runtime 或新 SSOT。** 它串 `Source→Intent→Requirement→SPEC→Risk/Human→Effect→BoR→Replay/Research→Independent Verification→Promotion`，並以不可降級狀態鏈 `Computed≠…≠Promoted` 約束（L6-C22、C23）。這意味新增工程編排／檢索／manifest 不能取代金融責任鏈。
8. **原意強調 NoTrade 與風險否決是成功終態，不是 0 分 KPI。** R1 ECP DOC-07 明定 R09/R00 是兩個不可壓平的 Gate，RuinVeto 等不可由 HumanApproval 覆寫，research/paper/shadow broker effect 為 0（L6-C60）。R6 DOC-01 也把 NoTrade 合法化，且 baseline 尚未量測（L6-C35、C36）。
9. **來源中已設計的功能要求保留，但實作責任要重配。** 7 shared planes、8 ports、Data Brain/Storage4+Memory3、4 flywheels/6 self、工具准入、workflow、evidence、delivery 的重量級工程功能，依本輪方向由 **AES 1.0.0 + CKRS 0.7.0 全棧／全內鏈**承接；不是把原 SWOF 名稱換個包裝就當已存在（INFERENCE，L6-C63、C65）。
10. **archive 的狀態幾乎都是 HOLD/UNBOUND/DESIGN_ONLY。** 47/50 D-ID 未經 Owner、SourceFreeze/R1 Reader/OriginalChildSet 未閉、H01/H02/H08 原檔缺口、PD/ECP/TQAEP 未執行、8 ports 只有 designed not bound、7 FDA slots 只有 designed not qualified（L6-C30..C32、C48、C56、C18–C21）。
11. **早期 R2 藍圖與後期 SST 有實質控制角色差異，不能偷渡沿用。** R2 2026-08-02 曾把 Spartoi AgentOS 當唯一控制真相；SST 2026-11-21 則要 thin Hermes native、移除 FHS 通用硬依賴、harness 不當第二 AgentOS（L6-C62、C11、C02）。這兩者的處理只能開 Conflict/OwnerDecision，不能以較新日期自動判全部舊件作廢。
12. **建議 Main 將 SST r2 當最新作者設計基線，R1/R2 當前史與反證；用 AES/CKRS 進行跨文檔交叉矩陣與後續施工，但保留所有金融責任與 HOLD。** 詳細見第 6、8 節；FHS 五 Seam vs 七根口徑差異列為 GAP（L6-C66）。

---

## 3. 原始意圖、JTBD、痛點、目標與定位

### 3.1 從 R2 命名前史到 R6 的設計演化

R2 的討論-5 先確認 SQS-THC 是內部簡稱，展開為 `TW-ICT FSDT Kernel, Hermes-Centered Manager, Codex-Primary Worker`；並特意把 `Codex-Executed` 修正成「主要 Worker 而非唯一執行者」，因為還有 deterministic validators、GateRunner、MCP/XQ adapters、HumanGate、Risk/Release checker、AgentOS transitions（L6-C61；`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L36-L106`）。

R2 2026-08-02 最終收斂藍圖更強地寫下：FSDT 是唯一金融 Kernel；Spartoi AgentOS 是唯一控制真相；Hermes 預設 Manager；Codex 受限主 Worker（L6-C62；`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L30-L48`）。這代表原始設計是「金融 Kernel 與工程控制分權」的雙主軸，不是「讓工程控制成為金融真理」。

R1 的 SQS 工程 DOC-00 早在 2026-08-04 就要求 SQS-THC 是最後交付主體、FSDT 是 financial contract kernel、Spartoi AgentOS 是 state/gate/permission/receipt truth、Hermes 是可替換 manager host、Codex 是 bounded worker（L6-C67）；並明列非目標：不建立第二 Financial Kernel、不把 Hermes memory 當 canonical control truth、不把 XQ UI/log 當 Execution BoR、以 human approval 覆寫 survival/security/rights veto 等（L6-C59）。

到了 R6 的最新 SST r2，設計更收斂為「單機 Windows／Hermes 原生能力優先」：要逐步拆除 FHS 通用工程硬依賴，使 SQS MVP/Full 在 Genie/FHS/SWOF OFF 仍可用，並視 SWOF/GENIE 為有界可選 Consumer（L6-C02、C08）。R1/R2 沒有在抽讀文件中出現 FHS 通用退出命題；R2 的較早 AgentOS 角色與 R6 的新設計不完全一致。這是**歷史演化／未解衝突**，不是可以直接用「最新版獲勝」抹除的版本字樣。

### 3.2 Persona、原始用戶工作與 JTBD

SST r2 指定唯一 Persona 是單人 Windows 單機 Owner（`PERSONA-01`）。其工作不是維持多個 Agent 團隊或部署雲產品，而是：

1. 在合法資料與當期市場規則下做台股 ICT/SMC 的來源可回讀研究；
2. 經獨立 R09 否決後產 Candidate/NoCandidate、Scenario/Invalidation、Paper/Replay/Report；
3. 必要時在同一真 Repo 經合法有限權做小型工程變更、測試、回讀、撤回；
4. Windows 新手可看見空集、停止、撤權與 LastGood；
5. 若 SWOF/GENIE 存在，只將研究、知識與任務投影為有界共享服務，不轉移金融世界權位（L6-C05；`...SST...md:L143-L145`）。

三類 JTBD 是：

- **JTBD-F（金融研究／決策）**：來源、時鐘、成本可追溯，研究也可以「不下單」；NoTrade、NoCandidate、ABSTAIN 是有效終態。
- **JTBD-E（工程世界效應）**：不是看板勾選 Done，而是真 Git PRE/POST、單效應 WriteSet、原 Consumer 能重讀 TestRaw/Undo。無真 Repo Context 時只能 `DRAFT_PATCH_ONLY`，不能假造許可。
- **JTBD-UX（Windows 啟動與安全）**：不用記多套命令即可 ColdStart → 清楚結果／錯誤 → Stop/Resume；空集、撤權、LastGood 可看。

對應的使用者工作鏈可在 DOC-01 的 `JTBD_BeforeAfter_Matrix` 找到：盤前研究員要 WeeklyContextFreeze＋MarketRuleReceipt＋PIT snapshot、盤中操作者要 TradeHypothesis＋Trigger/Invalidation＋NoTrade、事後調查員要以 BrokerWorldFact 對帳、工程 Owner 要 LegacyBehaviorPreservationContract 與 provider-off parity（L6-C35、C36；`...DOC-01.md:L535-L548`、L598–L604）。DOC-01 同時把 `IntentPreservationCard@2` 欄位列為 source_file_sha、speaker_type、source_text、faithful_restatement、rejected_interpretations、pain、root_cause、after_job、desired_outcome、non_goals、approval_state、risk_guard、POS/NEG等，顯示原始意圖不能只摘要成功能名稱（L6-C35 區段之 DOC-01:L535）。

### 3.3 痛點與 root causes

**產品／金融域痛點（DOC-02、N-01..N-44、SST RC01..RC18）**

- **安全決策不是自動獲利**：台股當沖分析／操作者要安全決策，不是自動獲利承諾；NoTrade 是成果不是失敗（L6-C27、C35）。
- **多平台與多文檔失焦**：200+ 檔案互引、版本 author PASS 混亂，使用者不知道真相；資料、時鐘、規則、權利與失效時間散落（L6-C27、C38；DOC-01 L598–L604）。
- **舊有金融能力不能推倒重建**：ICT/SMC、週日研究、SQS 五 Kernel 均有 Legacy 實作與責任入口；未經真 RepoContext 就直接 rewrite 造成 parity 流失（L6-C38、C53）。
- **外來 SWOF／OSS 容易變成第二金融主權**：若 Shared Fabric／RAG／AgentOS 取得 canonical writer，會與 src/kernel/fsdt、R09、Broker Fact 衝突（L6-C38、C39）。
- **金融狀態混淆**：SetupQualification、TradeHypothesis、RiskAuthorization、HumanApproval、PermissionGrant、SessionBinding、Provider output、ExecutionTruth、Prompt/Tool output、Package PASS 都不可合併（R1 ECP DOC-07 L77–L88；L6-C60）。R6 以 `Computed≠ObservedMethod≠…≠Promoted` 重申（L6-C23）。
- **XQ/FDA UI 假成交**：畫面綠燈／截圖／GUI ACK 不是券商 ACK 或 Fill；FHS/FDA 失效不得改寫金融核心（L6-C54、C16；R1 ECP L88）。
- **資料 PIT、權利與市場制度漂移**：lookahead、未閉棒、未具 rights、舊 RuleSnapshot 留用、個股／交易日／券商差異均是合規風險；Five Clocks 必須分開保存，不可作為單一 `timestamp`。
- **工具與治理膨脹**：工具名稱、repo stars、官方網頁或技能可載入不能當 capability、install、license、qualified 或 PASS；PIPD 八技能、OpenSpec/SpecKit 等只是程序或視圖（L6-C34、C44、C45）。
- **重型治理壓垮 MVP**：SST RC18 明言對 READ/DRAFT 應輕驗，DEV/FIN/RELEASE 依真效應升級；不能將所有研究都要求完整 release。這與本 lane 用 AES/CKRS 承接可重複／可回復工程流程直接相關。
- **自評自簽與假飛輪**：FAR/RSI/六自能力只能產 Candidate/proposal；自我 promotion、自評估＝自核准＝自發布或把 forge 當獨立驗收，都是 SoD 破壞（L6-C25；DOC-03 L330–338）。

**SST 18 root causes 的鑑定重點**

| RC 類 | 痛點 | 設計修復 | Main 必須保留的反例 |
|---|---|---|---|
| RC01 | FHS 必經啟動 | Hermes native ColdStart；GENIE/FHS OFF 仍可研究 | FHS 斷線使讀稿中止（L6-C06） |
| RC02 | 第二 Agent OS/Queue | 單 Hermes Gateway/Direct 預設，Kanban 按需 | 同 task 雙 dispatcher |
| RC06 | 複製五 Kernel | 原位 fsdt/temporal/knowledge/harness/capability 單 Writer | 新 finance SSOT（L6-C11） |
| RC07/RC10 | GUI/歷史資料冒充事實或即時 | Typed Sim/ACK/BrokerFact、FiveClocks/PIT、RightsEpoch | GUI ACK→BrokerFill、daily→intraday live |
| RC08 | 模型改寫 R09 否決 | R09 原權位優先，NoTrade 合法終態 | swarm 投票解 veto（L6-C04） |
| RC09/RC12 | Host tag 當安裝、工具名當能力 | Binary/Profile/FirstTool/Stop Probe、Requiredness/NativeFit/Version/License/NEG | 只有 URL 就 BOUND、HARD 偷改 Optional（L6-C14） |
| RC14/RC15 | FHS Exit 只 grep、Port 增權限 | 七根完整退出圖、SW01..08 read-only typed＋OFF 檢測 | alias 隱藏必經 edge、Port 變 R09/Issuer（L6-C12、C15） |
| RC16/RC18 | 一頁清單代多域測試、重型治理 | 按 effect 的 18 Gate、輕重分流 | Maker 自評=Checker、所有研究都全 Release |

SST 的 RC01–RC18 是作者側聚類，日後若要當法律式識別，仍需按原始 Child Span 重釘（L6-C06 的 counterevidence_or_gap；SST L170）。本報告不把 RC 聚類或自評測試當作原 Owner 核定。

### 3.4 目標、成功量測與定位

**成功不是保證獲利，而是可驗證的安全決策品質。** DOC-01 的 `MetricDefinitionContract` 與 `Goal/Outcome` 明確列出：

- `NoTradeCompliance`：應拒情境中系統確實輸出 NoTrade 且零外部委託；零分母為 NULL，不是 100%。baseline `UNMEASURED`，門檻需 R09 Owner 批准（L6-C35）。
- `PITLeakage`：可用時間晚於決策時間或 rights 無效卻被引用；安全目標為 0，缺值 HOLD。
- `RiskVetoBypass`：同 scope R09 VETO 後仍有被接受 OrderIntent/外部委託；安全目標 0，缺 trace=UNKNOWN。
- `ReconciliationMismatch`：券商 FilledQty 與本地 BookPostedFilledQty 的差；closed batch >0 即 HOLD。
- `DecisionLatency`：決策 receipt 與最後必要授權輸入 available_at 的差；門檻 `OWNER_UNSET`，不得捏造 SLO；baseline 未量測。
- 工程可信度：REQ→SPEC→TEST trace completeness、source hash 重現率、TQAEP checker raw receipts、provider-off parity、change impact 準確率、refuse/HOLD 及時率（DOC-01 L12739–L12783；L6-C35 counterevidence）。

**產品定位：** 唯一產品是 `SQS-THC Trading Intelligence Domain OS`（PRODUCT count=1；DOC-02 L88/L97），不是 SWOF-F donor、XQ、WorkSurface 或某張 Dashboard；SF-EELS 是文件上的架構脊柱別名而非新軟體產品（L6-C22、C26、C37）。SWOF 只能是 Shared Fabric/共享基座；但在本輪 Owner 指令下，SWOF/FHS 的工程功能改由 AES/CKRS 全棧承接，不保留其為第二產品或第二金融控制台。

---

## 4. 需求與驗收／功能分類

### 4.1 分類總表（金融 core vs 工程基座 vs 未證）

| 類別 | 內容 | 來源依據 | 建議處置 |
|---|---|---|---|
| 金融 domain core（保留在 SQS） | 單一金融產品；fsdt/temporal/knowledge/harness/capability 五金融契約入口；五窄腰/Financial ABI；R09/R00/R13/R16/R18；NoTrade；PIT/FiveClocks；Broker Fact/BoR；XQ 7 槽與 read-only watch | SST L316–338、L574–588；DOC-03 L304–373；R1 ECP DOC-07 L74–116、L1403–1455；L6-C11、C16、C23、C24、C39、C40、C59、C60 | **KEEP／protected**；不由 AES/CKRS 取代金融權威 |
| 工程基座（SWOF/FHS 角色→AES/CKRS） | 共享工作編排、任務交換、DAG、Goal/Plan/TASKS、JIT/Harness/Loop、技能/工具路由、檢索/證據、manifest/handoff/receipt、provider-off、本地 build/test/CI 流程 | SST L68、L370–382、L555–572；P0 主體主軸 L322–346；DOC-14 L110–129、L547–575；L6-C02、C12、C25、C41、C42、C63–C65 | **REHOME 到 AES 1.0.0 + CKRS 0.7.0**；原 SWOF 7 planes/8 ports 不重建為 Runtime 服務 |
| 必禁止／不可委派 | 實盤 submit/replace/cancel/modify；broker_live_submit token；GUI click 下單；R09 R00/R13/R16/R18 代簽；OS issuer 冒充；AI 人格冒獨立 Checker；未授權資料使用；虛構 PASS | SST L72、L174、L386–416、L574–588；DOC-03 L337；DOC-27 L60–81；DOC-28 L55、L96–121；L6-C04、C07、C13、C16、C54、C55 | **DENY/HOLD**；AES 也不能授予或執行 |
| 未證／待 Owner | 原 Reader/SourceFreeze、H01/H02/H08、Q01–Q03、199/231 row Owner、Windows Host、RepoContext、XQ build/lease、licenses、R16/R18/Receiver | SST L1001–1055、L2131–2164；DOC-21 L344–366、L874–896；DOC-29 L12210–12244；L6-C18–C21、C48、C56 | **HOLD／UNBOUND**；不可因本報告或作者自檢而解除 |

### 4.2 七 Primary Kinds、Native199、231 Crosswalk 與其他分母

DOC-02 的正式本體 enum 是 `PRODUCT / CAPABILITY / ARTIFACT / COMPOSITION / LIFECYCLE / PLATFORM / RUNTIME_UNIT`，共 199 個 Native 實體：

| Primary Kind | 正式 Native 數 | 類型「是什麼」 | 不是什麼／主要反例 |
|---|---:|---|---|
| PRODUCT | 1 | 唯一 SQS-THC 產品意圖、目的、主權 | 第二交易平台；WorkSurface 或 ECP 各成一產品；`SQS-PROD-002` 僅 legacy alias |
| CAPABILITY | 39 | 可被召集的責任／能力契約，與 Vendor、tool 分離 | 指定工具或安裝完成；缺 Owner/Consumer/Acceptance → HOLD |
| ARTIFACT | 94 | 具型別、版本、Owner、時鐘、權限與可回放來源的資料／契約／證據 | 存在即事實或可放行交易；缺 subject/hash/clock/rights 即 INVALIDATED |
| COMPOSITION | 16 | Product/Role/Skill/Profile/Team/Workflow/WorkSurface 的編譯組態與讀模型 | 新 taxonomy、常駐 Agent、真實交易效應 |
| LIFECYCLE | 18 | 狀態轉換、許可、准入、失效、回退程序 | 每個流程是 daemon、每個 Gate 已 PASS |
| PLATFORM | 12 | 共用資料、語義、證據、執行、營運、介面底座 | 自動取得金融／資料權威 |
| RUNTIME_UNIT | 19 | 可部署、測試、替換的 adapter/worker/process 位置 | 已 ACTIVE 的證明；199 個服務 |
| **SUM** | **199** | 199 條受控身份分母 | 199 個已實裝或已驗收物件；禁第八 Kind（L6-C26、C37、C47） |

相關但不同的分母（不可互算）：

- **Crosswalk 231**：SWOF→SQS 的 231 條適用性／採納處置，不是 231 個待建依賴，也不是 430 個新產品；`N_A/ROUTE_OUT` 保留理由（P0 Primary L97–107；L6-C26、C37）。
- **62 受保護章位**：CH-00..CH-61 不可降級；`D-033` 是 2026-10-16 架構下的 locked 章位（L6-C30）。SST r2 仍保留 81 個受保護 H1 責任（19 PLP + 62 CH）與 92 舊冊分母，但未等於現時已物化 81 H1（L6-C18、C19）。
- **24 原 WID、101 ICT 方法分母、42 MS items、6WF/18phase**、**35 Objects/28 Modules/19 Workflows/19 Grammar**：需由受影 PH/案例/Reader 逐項驗證，不能以一行總數 PASS（SST L236、L1059–1061；L6-C09、C46）。
- **工具／技術母體**：ECP TECH43、NOBJ24、DCCF62、Global TECH257、TOOL54、293→73 workflows；全部只保全分母，不是已安裝／已合格（L6-C46）。

### 4.3 SF-EELS、雙閉環、五個窄腰與金融 ABI

**SF-EELS（Sovereign Financial Evidence-to-Effect Lifecycle Spine）** 是「金融主權—需求證據—世界效應—受控演化的可驗收契約脊柱」，核心序列為：

`Source/Intent → AtomicREQ → TD-SPEC → Evidence/Method → Setup/Hypothesis → IndependentRisk → ScopedHumanApproval → OrderIntent/ECP → ProviderAttempt → BrokerFact/Fill → ReconciledBoR → Replay/QuantResearch → IndependentVerification → ControlledPromotion`（P0 Primary L80；L6-C22、C23）。

它同時是**雙閉環**的導航：Loop-F（金融效果／世界事實）與 Loop-L（研究／知識改善）獨立，Shared Fabric 只能透過 typed port 消費結果；兩個 loop 的邊界由 unique finance canonical writer、R09 hard veto、R00 human approval、Broker external facts 固定（總藍圖 L115–118；DOC-03 L305–331；L6-C23、C39、C58）。

**五個窄腰（contract）**（P0 主體主軸 L124–134；L6-C24）：

1. `SQS_WEEKLY_DAILY_BIAS_PROFILE`：Context/W1/D1，source_cutoff、known_at、venue、expiry、evidence strength；無時效／來源不能形成 Bias。
2. `SQS_MTF_RESPONSIBILITY_PROFILE`：HTF/MTF/LTF，bar_closed、confirmation_time、timeframe-owner；未收棒／重繪不得產訊號。
3. `SQS_SCENARIO_PLAYBOOK_CONTRACT`：ScenarioTree/NoTrade，trigger、counterevidence、invalidation、expiry、tail branch；Scenario 仍非 Risk/Human Approval。
4. `SQS_PERFORMANCE_REVIEW_PROFILE`：D8/WF05/Replay，decision quality、net P&L、costs、impact、error attribution；利潤 ≠ 正確決策／alpha。
5. `SQS_CONTROLLED_RSI_PROFILE`：LearningCandidate→promotion，sealed OOS、immutable trials、version delta、rollback；self-modify Active／maker 自我核准禁用。

此外，「真五 Kernel」`fsdt/temporal/knowledge/harness/capability` 是程式模組載體，**不是**「五金融 narrow-waist」本身；DOC-25 SHALL-53.1-01 明令兩者不得當同一個 enum（DOC-25 L56–58；L6-C52 區段）。這是一個重要的整合防誤讀：AES 可接管 harness/capability 的工程編排與工具准入功能，但金融 semantic lane 與 R09/BoR 等特殊責任仍留在金融域。

**DOC-03 金融 ABI 的核心不可降級**：FinancialABI 八欄 `object_kind, fin_owner, version, units, clock_basis, nullable, states, compat_hash`；`method` 要 confirmed_at、`RiskAuthorization` 要 VETO/ABSORBING 等狀態、`ExecutionEffect` 不得是 OrderSubmit、`EvidenceReceipt` 要分 RAW_BROKER／SENSOR／PROJECTED truth，且 broker raw 簽章/來源回讀缺失即 HOLD（DOC-03 L339–373；L6-C39、C40 區段）。這些不能被 AES/CKRS 的工程 receipt 或 LLM 生成文字取代。

### 4.4 八個 SWOF/GENIE Shared Typed Ports（原意與 AES/CKRS 取代）

SST r2 §07 與 DOC-14 §29.2 定義 8 個 read-only typed ports（L6-C15、C41）。下列「AES/CKRS 取代載體」是 **INFERENCE**（L6-C63、C65），不是來源內已實作：

| Port | 原功能／Producer→Consumer | 原 Required payload（摘） | AES/CKRS 取代載體／硬邊界 |
|---|---|---|---|
| SW-01 `FinancialDecisionProjection` | SQS report → SWOF projection readonly | decision_id, finance_subject, as_of, opinion_ref, permitted_evidence_refs, no_trade, financial_decision_status | CKRS evidence baseline/report artifact＋AES claims 以只讀檔案交付；**不能**改變 no_trade、不能當交易核准 |
| SW-02 `CapabilityResultEnvelope` | GENIE Tool/Knowledge → SQS readonly evidence | capability_id, status, result_type, artifact_refs, citations, validation_scope, model_and_validation_refs, known_at | CKRS locator-preserving retrieval/evidence output；citation 不是金融 Oracle，模型/工具不可自升 ACTIVE |
| SW-03 `BoundedTaskExchange` | Hermes bounded task ↔ GENIE task（no new issuer） | task_id, origin, destination, message_kind, action, deadline, budget, reply_ref, workorder_ref | AES Goal/Plan/lane lease/subagent bounded request/receipt；只限有界 READ/analysis；`broker_submit` 一律 DENY |
| SW-04 `RiskSummaryProjection` | 原 R09 → readonly veto projection | risk_ref, veto_state, observed_at, valid_until, source_receipt_ref | 只搬運經原 R09 簽署的摘要 hash；AES/CKRS **不可**計算、重評或 CLEAR VETO |
| SW-05 `ScreenObservationEnvelope` | 原 FDA → SQS screen read | screen_id, capture_hash, observed_at, lease_ref, window_id, ui_fingerprint, route_ref, build_ref, action_class, confidence | 僅保存來源 Fabric/XQ read-only observation hash/lease ref；不創 GUI action、不把 UIA green→BrokerFill |
| SW-06 `DomainOracleProjection` | Domain/Case → PIPD assurance reader | oracle_id, source_clause_id, fixture_id, expected_predicate, dataset_hash, expected_result, case_time, maker_id | AES/CKRS 可保存/傳遞 oracle 與 synthetic fixture 期望；不是 R16 qualified，不產生 PASS |
| SW-07 `ContractHandoffEnvelope` | 原 PIPD contract → SQS readonly handoff | contract_id, pi_ref, pi_hash, pd_ref, repo_head, admission_ref, admission_state, effect_prohibited, profile_ref | AES handoff/manifest、CKRS trace packet（唯讀）；不能等於 PI/PD 正式編譯或 effect admission |
| SW-08 `ExternalFactProjection` | 原 R13 reconciliation → SWOF external fact reader | fact_ref, broker_receipt_ref, reconciliation_state, provenance_sha, as_of, ledger_version, broker_origin | 只搬運原 R13 已對帳的 Broker Fact 摘要；AES/CKRS 不產生、不重算或偽造券商事實 |

共同 Envelope 包含 `SchemaID@Version,Producer,Consumer,Scope,SourceSHA,RightsEpoch,KnownAt,Expiry,TypedResult,ProviderOFF[,LeaseRef]`，各 Port 不可互代，無真 Consumer ACK 不稱 Bound；不可做金融准入 token 或第九個通用授權 Port（SST L555–572；L6-C15、C41、C65）。AES/CKRS mapping 的關鍵不是重命名，而是把「共享能力」降格成可回讀、版本化、資源有界的檔案／證據接口，並保留所有金融 writer 原位。

### 4.5 FHS 七根退出與 AES/CKRS 取代

| FHS root | archive 設計（若真有應用 scope 才需要） | AES/CKRS 取代（INFERENCE） | 不可丟失的守門 |
|---|---|---|---|
| startup | Hermes native 入口／安全模式；GENIE/FHS OFF 仍可讀 | AES Goal/Plan/TASKS 啟動與 lane 綁定；本機 worktree 可冷啟 | 無 FHS 初始化仍可做授權研究；Host 需真 Binary/Profile probe |
| build | 真 Repo 原 Git/Python/build／既有 toolchain | AES worktree＋bounded grant＋本地 build/test receipt；CKRS manifest | 不把 release URL/README 當 build 或 host PASS |
| CI | repo 既有 unittest／原 CI；無假 release | local verification harness＋AES evidence receipts；獨立 review 另立 | AES local receipt 為 TEST_ENV_ONLY，不可代 R16/R18 |
| profile | Hermes 原三 Profiles/Policy 或實際 host profile | AES lane matrix/lane lease／權限邊界＋**只作參考**的 host profile | profile YAML 不是 BOUND；無真啟動/Stop 則 HOST_PENDING |
| runtime | Hermes 唯一 Queue/Dispatcher/Lease | 原生 Codex Goal/Plan/subagent tool＋AES orchestrator thin control；不建第二 scheduler | 防雙 dispatcher；UNKNOWN 不盲重試；worker 不取得金融權 |
| GENIE | SW-01..08 conditional ON/OFF | AES/CKRS 定點工具與可選 provider slots；mount 不成立即 offline fallback | Port/ProviderOFF 不可破壞 SQS core；capability 不冒 grant |
| DEV-admission | 保留原 Owner Policy/Issuer 或 NativeAdmissionSeam | AES plan/grant/lease/receipt 只負責工程控制與證據，原 Owner/Issuer permit 仍須真實驗證 | 無真 permit = POLICY_GATE_UNBOUND；不能由 AI 自簽 second checker |

上述對映遵循 SST r2 的七根退出程序：`SourceSHA → Config/AST/Alias → ConsumerNeed → NativeEquivalent → OldReadOnly Shadow → SameScope POS/NEG/Stop → Original Consumer ACK → 受權切換 → Grace Window → ProviderOFF 回退 → 去除受界硬依賴`（L6-C12）。但「AES 取代各根」是提案，**不是**已實跑退出；H01 原檔與 Q02 特別未解，Main 必須把每一個替代流程變成有真實 owner、scope、raw 的施工／驗收項目。

### 4.6 需求與驗收分類（F01–F16、REQ-01–18、Gates）

SST 的 F01–F16 以原行為、Writer/Consumer、預期 POS/NEG、受影 W 設計，但同文明言 POS/NEG 是**預期而非已實跑**（L6-C09；SST L201–222）：

- **金融／資料／時鐘**：F01 Host/Profile SafeMode、F02 Dataset Rights、F03 FiveClocks/PIT、F04 TWSE/TPEx RuleSnapshot/Session/Calendar、F05 Context/Universe/Candidate 或 NoCandidate、F06 ICT/SMC MethodVariant/ClosedBar、F07 Scenario Trigger/Invalidation/Expiry、F08 R09 VETO/NO_TRADE、F09 paper_only/成本/PIT/Replay hash、F10 report reopen/withdrawal、F11 真 Repo WorkID/HEAD/Diff/TestRaw/Undo、F12 8 Port/ON/OFF parity、F13 Trial/OOS/Cost、F14 Checkpoint/Stop/Resume、F15 XQ exact Build+Lease+7 分型槽、F16 原 R16/R18 Receipt/Readback。
- **REQ-01..18 原子承接**：Exact OriginalID/SHA/Span/Parent/Child/Requiredness/Owner/Oracle/Case 可逆；五時鐘／Rule／ClosedBar/PIT；R08 與 R09 獨立；真 Repo effect；五 Kernel 重用不建第二 writer；XQ 7 slot；8 ports OFF baseline；101 ICT/42 MS/6WF/18phase identity；每 PH/W 可追索；Maker/Checker/Publisher 分層；證據按 effect 等級；Legacy 對帳；Parent+Delta BL01S 仍 PROPOSED；工具 Requiredness；受影響只重驗；Owner 一人但多 principal；NoTrade 合法。
- **SST 狀態語義**：`state=NOT_RUN|HOLD|PARTIAL|QUALIFIED` 不可跨門 **MAX**；四 FUO 門（REPLAY/LIVEREAD/DEV/UX）各自有 Reader/Raw；`ABSTAIN/NO_TRADE` 是合格行為（SST L190–199；L6-C04、C09）。
- **驗收矩陣**：PH00 Foundation 全 READ/DRAFT；PH01 SQS MVP 四門獨立；PH02 Standalone Full 由 SQS Core/XQ/Overall 分賬；PH03 SWOF_SQS MVP 需 PH02 有界 Core Parent＋8 Port schema/Producer/Consumer/Scope/rights/ONOFF；PH04 SWOF_SQS Full 另需原 Receiver/R16/R18/Owner scoped qualified（L6-C08；SST L180–188）。在 Q01–Q03 未簽前，`BL-01S` 只是 PROPOSED，不能寫正式版。

---

## 5. SWOF/FHS 技術角色、依賴與 why remove

### 5.1 SWOF 的原始角色與正當需求

在 R6 封存文本中，SWOF（Shared Fabric）的原意不是取代 SQS 金融產品，而是提供共享資料、工具、知識／研究工作流與證據能力。P0 主體主軸 §6.1 的七 shared planes 是（L6-C25；`P0/...主體主軸...md:L322-L346`）：

1. **SWNDF**：來源、權利、FiveClocks、lineage → `SourceReceipt/SemanticUnit/Lineage`；不可輸 Broker Fill、Method final authority；撤權/過期做 descendant invalidation。
2. **SWN-AQTDT**：方法來源/variant → `PredicateCandidate`；不可成法律效力 Setup/Risk；source unknown→`HOLD_METHOD`。
3. **MS-CEP**：來源 backed relation/regime/method → 7 relations × 6 fitness（42 cells）與 ResearchQuestion；不可頒 R09 RiskAuthorization；未校準 fitness→STUDY_ONLY。
4. **DCCF**：capability request/PIT data → deterministic ResultEnvelope/ComputeReceipt；8 邏輯 slot（CrossMarketTransmission、TaiwanLocalization、TradabilityLiquidityCost、ICTPredicate、CandidateRefresh、IntradayICT、SetupPredicate、ResearchCompute）；CR-A06 未裁、8 slot 非 8 服務。
5. **FAR**：sealed hypothesis/experiment/cost → TrialRegistry/ResearchCandidate；不可線上自動 retune Active；OOS/獨立驗證前不可 promotion。
6. **MARCA/WorkOrder**：business mission → JobCard/WorkOrder/Handoff/ACK；不可成為新金融 approval actor；SoD/receiver check。
7. **TQAEP/Assurance**：frozen subject/oracle/independent actor → independent verdict/trace；不可 maker self-acceptance；無 raw independent receipt→NO_PASS。

另外，DOC-14 CH-30 把 SWOF 的 Data Brain/Memory 設計為 `Storage4 + Memory3`：`RawEvidence`、`PITCurated`、`RetrievalIndex`、`DecisionMemory`；memory types 為 `EPISODIC/SEMANTIC/PROCEDURAL`；有 rights/TTL/revocation/tombstone、unknown publication clock 不可偽造（L6-C43；DOC-14 L597–624、L658–695、L766–781）。DOC-14 也規劃五個薄 Adapter Seams（SWNDF/MS-CEP/DCCF/FAR/TQAEP）與四飛輪六自能力，強調 read-only、provider-off、schema 2.0.0、read-only receipt（DOC-14 L452–498、L547–575；L6-C25、C42）。這些功能需求本身是合理的：知識引用、來源 lineage、PIT/rights、研究工作流、bounded tasks、tool evidence、manifest/handoff、以及 fail-closed fallback——**本報告建議保留這些需求，但不由 SWOF Runtime 承接，而由 AES/CKRS 全棧承接**。

### 5.2 SWOF 為什麼不宜在 SQS-THC 作為硬基座

1. **最新設計已明確「SWOF_OFF 仍可用」。** SST r2 把 SQS MVP/Full 與 SWOF/GENIE 解耦；Single Port 關閉若破 Core 即 `SWOF_OFF` 反例、任一 Port 取 R09 即 `SWOF_ABI_HOLD`（L6-C02、C08–C10、C15）。所以把 SWOF 當 Hard Dependency 與最新命題矛盾。
2. **金融主權風險。** SWOF 從 originally「shared capability beside the spine」很容易演化成第二 canonical writer 或 second governance OS；DOC-03 已畫紅線：SWOF 投影不得在自己的 namespace 主寫金融真理（L6-C39、C41）。越靠近實作，授權/風控/成交欄位越容易被偷渡，故 8 ports 的 denylist（human_approval、risk_clearance、broker_fill、order_action）與 read-only receipt 是必要防衛（L6-C41）。
3. **重複平台與 AgentOS/Queue 膨脹。** 原始設計並存 7 planes＋PIPD＋MARS/WorkOrder＋五 Kernel＋FDA；最新 SST 的 RC02/RC06/RC18 明確反對第二 Agent OS/Queue、複製五 Kernel、重型治理壓垮 MVP（L6-C06 區段；SST L149–168）。SWOF 的 MARCA/WorkOrder/FAR/TQAEP/DCCF 雖有價值，但由獨立 Runtime 重造會造成第二 scheduler、第二 TQAEP root、第二 capability registry。
4. **沒有實現／認證證據。** R6 的 SWOF/GENIE/PIPD 章節反覆自述為 designer/author candidate；`UNBOUND`、`NOT_RUN`、`NOT_EXECUTED`、`SOURCE_GAP` 遠多於可證 Runtime。ADP/206 文件標示的歷史 PASS/ACTIVE 不繼承；Q08 只是 `OWNER_APPROVAL_REQUIRED`，47/50 D-ID 未簽（L6-C30、C31、C44、C56、C57）。因此把 SWOF 當「已存在且可用的 financial base」是違反 archive 自身誠實邊界。
5. **多工具/多主體鎖入與漂移。** 7 planes 各自 62/257/54 分母、GraphRAG、Temporal、LangGraph、MCP、AgentOS、DCCF 等會使 provider/skill/version 漂移爆炸；SST 要求指定 `ProviderOFF`、pin、四級 native route、不強制安裝所有 OSS（L6-C14、C15）。AES/CKRS 的 thin control plane + 本地 receipts比多套共享 Runtime 更容易逐項退出；但仍須避免把 AES 變成新的硬耦合（見第 8 節）。

### 5.3 FHS 的技術角色與 why remove

本輪 Owner 指令定義 FHS 為「尚未實作、無證可行的通用工程硬依賴基座」，要求以 AES 取代。archive 本身能支持的是：最新 SST 把 FHS 當「七根通用工程硬依賴」設計退出圖，七根包括 startup、build、CI、profile、runtime、GENIE、DEV-admission；退出須有 NativeEquivalent、License/Version、OldReadOnly Shadow、SameScope POS/NEG/Stop、Original Consumer ACK、Grace Window、ProviderOFF 回退（L6-C12）。archive 並沒有提供 FHS 已 implement、已 host-attest 或已 qualified 的 Raw；相反，SST 的 H01 直指 `NATIVE_R1_DIRECT_MISSING`（Native-first r1 原檔缺），且 Q02 未決（L6-C12 counterevidence、C20、C21）。因此把 FHS 當現成硬基座沒有依據；其真實技術需求（啟動、build、CI、profile、runtime、provider/gateway、DEV admission）應改由 AES/CKRS 以薄、可驗、可退出、provider-off honest 的方式承接（INFERENCE，L6-C64）。

FHS 的七根退出與五 Seam 的口徑差異（L6-C66）需 Main 處理：證據附錄的 `PLP-12` 寫的是「SWOF 八 Shared Ports、FHS 五 Seam、GENIE Consumer」，而主文 §05.2 表格是七 root（startup/build/CI/profile/runtime/GENIE/DEV-admission）。兩者可能是不同歷史圖（五個 integration seam vs 七個 hard-root 影響域），也可能只是舊名詞未同步；本 lane 不強行合併，列為待 Owner/架構裁決。

---

## 6. 核心金融 vs 工程基座邊界：保留、AES 取代與禁權

### 6.1 保留在 SQS-THC 的核心金融／產品責任

下列不是 AES/CKRS 可以取代或代簽的項目；R6/R1 都反覆把它們放在唯一 Writer／Owner 邊界：

| 保留項目 | 不可降級的內容 | 來源／claims |
|---|---|---|
| 單一 Financial Contract Kernel／fsdt | 金融物件、單位、幣別、tick/lot、contract identity、PIT validation、canonical writer；`src/kernel/fsdt` 唯一主寫 | L6-C39、C53、C59 |
| 五個金融契約入口 | fsdt/temporal/knowledge/harness/capability 原位保留；harness 是 domain type-safe invocation 非第二 AgentOS；capability 是工具/權限准入非 grant | L6-C11、C53；DOC-25 L56–58 |
| Five Clocks/PIT/Rights/RuleSnapshot | event/observed/known/available/decision 時序；TWSE/TPEx rule、交易日曆、資料 rights/expiry/revocation；future 或 unknown→NoTrade/HOLD | L6-C23、C36、C40；DOC-03 L325–326、L347–364 |
| R09 Independent Risk／Ruin/Legal/Rights/Security Veto | 不可補償、不可由 R00 HumanApproval 覆寫；NoTrade 合法；flow 的 hard gate 先於 human effect gate | L6-C60、C36；R1 ECP DOC-07 L77–88、L1025–1046 |
| R00 Human Approval／Scope/TTL | 真人身分、exact subject、scope、expiry、nonce；AI 角色/persona 不能代簽；批准不可重放 | L6-C36、C50；R1 ECP L1248–1328 |
| R13 Broker Fact／Book of Record／Reconciliation | 只有外部券商事實才可構成 ACK/Fill/Position/Cash/BoR；UI/screenshot/GUI ACK/SimFill 不可合併；partial fill 要 PartialFill/Protected/Exposed 分開 | L6-C16、C36、C54；SST L588；DOC-03 L356–358 |
| NoTrade／ABSTAIN／Empty／EXPIRED | 不是 Error，是合格拒絕或安全決策；KPI 不得逼單；資料/權利/風控 unknown 即 NoTrade | L6-C04、C35、C36 |
| ICT/SMC 方法與研究真相 | MethodVariant/closed bar/confirmed pivot、Scenario trigger/invalidation/expiry、OOS/Walk-Forward/Cost/Capacity、replay 可重現 | L6-C27、C28；DOC-03 L347–349；SST F06/F13/F16 |
| XQ/FDA 7 效果槽與 read-only watch | 逐 Build/SKU/Session/Window/Lease/Reader；broker_live_submit 零正例；watch_only/HITL_ONLY；GUI observation 非 broker fact | L6-C16、C54；SST L574–588 |
| R16/R18/Receiver 與獨立驗收 | Maker≠Checker；原 R16 獨立 Receipt；R18 Release；Receiver ACK 只收 candidate bytes，不授予金融批准；Priv/Release 分權 | L6-C50、C51；DOC-23 L2297–2325；DOC-24 L66 |

### 6.2 由 AES 1.0.0／CKRS 0.7.0 全棧／全內鏈取代的工程基座

**INFERENCE／整合提案（L6-C63..C65）**：AES 1.0.0 是 thin control plane，不是第二 scheduler／daemon；它把 native Codex Goal/Plan/subagent/worktree、explicit activation、plan revisions、lane leases、effects、evidence receipts 等綁成可追溯受控鏈。CKRS 0.7.0 提供 authorized-source knowledge search、locator preservation、evidence baseline/challenge/verify、JIT/DAG、handoff、manifest。兩者一起可取代下列 SWOF/FHS 工程基座功能：

| SWOF/FHS 功能角色 | 原有需求（保留） | AES/CKRS 取代載體 | 不可借此取得的權限 |
|---|---|---|---|
| 工程 Goal、計畫、任務、lane、DAG | 單一目標、可回溯 PLAN/TASKS、bounded subagent、動態 DAG、checkpoint/stop/resume | AES Goal/Plan/LaneMatrix/LaneLease/Grant/Receipt；native 子代理/worktree；CKRS JIT O0–O8/research DAG | 不能取代 Owner、R09/R00、Repo permit；receipt 為 TEST_ENV_ONLY |
| Harness／runtime orchestration | 有界 task handoff、JobCard、deadline/budget、provider-off、no second AgentOS | AES thin control plane＋native Hermes（如有）／Codex tools；不建 daemon 或第二 queue | 不當第二 runtime／不給 worker 金融權；Host 需真 probe |
| Shared Fabric 的知識／資料／memory | 來源 lineage、Storage4、Memory3、TTL/revocation、citation、read-only | CKRS locator-preserving retrieval、claim/evidence/policy、交付 manifest；專案檔案結構；本地 Git/artifacts | 不可寫金融 truth；RAG/memory 不升權；歷史 PASS 不繼承 |
| 工具／能力註冊與 provider slot | 8 Ports envelope、工具 Requiredness、pin/license/version、可選 provider、OFF 回退 | AES capability/toolchain registry 與 mounts；CKRS query/evidence capabilities；thin adapters；版本 pin 記錄 | 工具名稱／技能載入不是 capability pass；不授予 broker live token |
| 研究工作流／Oracle／Evidence | 來源→主張→evidence→verification→handoff、POS/NEG、claim ceiling、manifest | CKRS evidence verify/challenge、oracle/fixture expectation、delivery manifest；AES review receipts | 獨立 R16 不可是同一 AI；fixture/EXPECTATION 不是已執行 Receipt |
| CI／build／profile 啟動 | 本機可重現 build/test、profile 可讀、provider-off、無重型 Release 儀式 | AES worktree/grant/test receipts；local git/unittest；CKRS source hash/manifest；Docker/Windows 僅必要 | 不是 production release；CI green 不替 R16/R18 |
| 7 planes／4 flywheels／6 self 的候選生成 | 受控研究、CandidateDelta、封裝、feedback/requal | AES loops/JIT＋CKRS evidence baseline/challenge／proposal；Candidate artifacts 和 revision trail | 不可自升 ACTIVE、不可覆寫風控、不可自動 promotion |
| 8 Shared Typed Ports | 去識別決策摘要、工具證據、受限任務、R09 摘要、Screen 觀測、oracle、handoff、Broker 對帳摘要 | 以 AES/CKRS read-only artifact/evidence/manifest schema 取代 Runtime port service（詳 4.4） | 不成為第九授權 port、不持有金融 writer、不搬 broker token |

**AES/CKRS 的使用邊界（工程工具鏈事實，不是 archive FACT）：** 本 session 驗證兩者版本（AES 1.0.0、CKRS 0.7.0、CKRS plugins load_errors=[]）。AES workflow 明確自述「thin control plane，不取代 native Goal/Plan、subagent、worktree 或 resume」；receipts 屬 `TEST_ENV_ONLY` 且 `host_authenticity_verified=false`；R2-P8/AI/runtime 等只	local tested，不能當 host attestation、formal qualification、J5 或 live 授權。CKRS 檢索強調 authorized roots、exact locator、不偽造 locator、不以 fallback 冒 hybrid PASS。這些性質使 AES/CKRS 適合作為 FHS/SWOF 的 **工程治理替代**，但同時必須保留其自身 claim ceiling 限制。

### 6.3 三條不可跨越的邊界

1. **金融 world writer 邊界不變**：AES/CKRS 可以 orchestrate、研究、文件化、驗證工程 artifact、產生 receipt，但不能取得 SQS 金融 writer、R09 Veto、R00 Human Approval、R13 Broker Fact、R18 Release 或 HSM/簽章權。來源明言 `SWOF/GENIE projection/Workflow/Tool/RAG/FDA screen 永不能直接成為 RiskAuthorization 或 BrokerFact`（DOC-03 L305；L6-C39）。AES/CKRS 若繼續做下去也必須遵守。
2. **Engineering effect 邊界**：AES 的 Goal/Plan/LaneLease/Grant 是工程控制，不是主機安全簽證；其 receipt 需 false host authenticity、local test only；任何 Repo 寫入、Windows GUI、Broker submit 仍要真 Owner/Issuer/環境授權。我們在本 lane 只 commit 兩份研究檔，是 user 明確授權的 bounded research effect；不 push、不修改其他檔。
3. **Provider/Skill 是可替換 adapter，不是權威**：AES/CKRS 技能、工具、模型、檔案庫、知識檢索、subagent 都是 provider/capability；其結果必須以原始 source、local test、readback、reviewer 區分。無 evidence 即 `HOLD`，不以「本工具已掛載」當「功能合格」。

---

## 7. 反證、衝突與未決

### 7.1 重要衝突與版本差異

| 衝突 ID | A 方 | B 方 | 鑑定／狀態 |
|---|---|---|---|
| CF-01 R2 AgentOS vs SST native | R2 2026-08-02 寫「Spartoi AgentOS 唯一控制真相」（L6-C62） | SST 2026-11-21 要「FHS 通用工程硬依賴退出」、harness 不當第二 AgentOS、Hermes native-first（L6-C02、C11） | **HOLD／OwnerDecision**：不能直接將舊 AgentOS 沿用為一切控制前提；也不能說 R2 無價值。Main 需做角色/權威 crosswalk |
| CF-02 SWOF shared 7 plane vs optional 8 ports | 十問 Q08 推薦「控制面＋七 plane 共享 typed Port」，但 `OWNER_APPROVAL_REQUIRED`（L6-C30 countertext；`...整合校正10問_回答.md:L735-L771`） | SST §00 命題 `SWOF_OFF 仍可用`；§07 把 SWOF/GENIE 降成 optional Ports（L6-C02、C15） | **Provisional**：後者是最新作者設計，前者也不是 Owner 已決議；Main 應以 SQS standalone 為 baseline、SWOF/AES 共享為 optional，並保存 Conflict |
| CF-03 FHS 七根 vs 五 Seam | SST §05.2 七 root exit graph（L6-C12） | SST 證據附錄 PLP-12 寫 FHS 五 Seam（L6-C66） | **GAP**：可能是不同抽象層（hard dependency roots vs integration seams）；需 Owner/架構對齊，禁止悄悄以其中一數覆蓋另一數 |
| CF-04 R1/R2 無 FHS 通用命題 | 抽讀 R1 DOC-00、R2 discussion-5/final blueprint 未見 FHS 通用基座；R2 主要把 FSDT/AgentOS/Hermes/Codex 分層 | R6 SST 以 FHS 7 roots 為最新退出標的（L6-C12、C66） | **版本演化**：FHS 與其 exit 可能源於較晚工程整合；無法在本 lane 被判成已存在實作。R1/R2 應只作前史/原意，不作 FHS 已證證據 |
| CF-05 Claim inflation / historical PASS | SST/DOC 內不少章節引述 194/194、231 tests、Daily 11/11、歷史 PASS/ACTIVE | 同文自述不得繼承、無 current repo/host raw；十問 47/50 未簽（L6-C31、C44、C56） | **反證成立**：以 historical PASS 升格現案均是 `EVIDENCE_LAUNDERING`/`HISTORICAL_PASS_LAUNDERING`。只可當 provenance |
| CF-06 199/231 存在 vs Owner 未簽 | P0 Primary 提供 199/231 全表；DOC-02/20 重列（L6-C26、C37、C47） | 同文註明 row-level owner/currentness 未核、Owner unratified；不可當已實裝（L6-C29、C31） | **未證**：數字/身份是設計母體；非 Runtime/Qualification |
| CF-07 AI 自評/自簽 | 各 DOC 有 local static/schema checks，且歷史 r2 作者自述 `AUTHOR_DESIGN_ONLY` | R16 必須異身分；TQAEP_NOT_EXECUTED、ACK_UNBOUND、FIN DENY（L6-C50、C51、C56） | **無 Effect PASS**：作者靜態檢查不是獨立驗證 |

### 7.2 HOLD／UNBOUND／未實作的分類

archive 中不是只有單一「NOT_IMPLEMENTED」字串。抽讀的核心 71 檔中，關鍵 SST 主文沒有 `NOT_IMPLEMENTED` 字面可引用；但大量使用了更精確、更嚴格的分層狀態，不能因此誤解為「未明講 NOT_IMPLEMENTED 就等於已實作」：

- **HOLD／BLOCKED**：H01–H12、Q01–Q03、H01/H02/H08、Owner 未裁、Q02 FHS，資料來源與授權未齊等（L6-C12、C18–C21、C48、C66）。
- **UNBOUND**：OriginalReader、OriginalChildSet、SourceFreeze、Owner、Repo、Host、OS Principal、Original Issuer、PolicyEpoch、Independent Checker、Receiver、Licenses、Build/SKU/Lease（L6-C13、C14、C19–C21、C48、C56）。
- **NOT_EXECUTED／NOT_RUN／NOT_ISSUED／NOT_ADMITTED／NOT_BOUND**：PIPD Compiler、PI/PD、ECP/TQAEP、HAMC、independent TQAEP、publisher release、ProviderOFF、8 ports bound、7 FDA slots qualified、STRUCTURE 之外真實效應（L6-C09、C18、C19、C48、C50、C56）。
- **DESIGN_ONLY／DESIGN_CANDIDATE／NOT_MATERIALIZED／UNRATIFIED／NO_READINESS**：所有 2026-10 至 2026-11-21 的文件正文版本；包括 total blueprint `DESIGN_DRAFT_AUTHOR_STATIC_CHECK`（L6-C57）、SPEC r2 `LOCAL_DESIGN_CANDIDATE`（L6-C32）、DOC-20/29 `NOT_QUALIFIED`（L6-C47、C56）。
- **本 lane 結論**：archive 迄今沒有可稱為 production-ready / host-attested 的 FHS 或 SWOF 實現證據；對本 lane 而言，FHS/SWOF 是**未實作、未證可行的工程基座／設計語彙**，不是可直接安裝的既有金融平台。這與 user 指定的替代前提一致，也受 archive 的 claim ceilings 支持。

### 7.3 已識別但不可在 lane 擅自關閉的問題

- R16 沒有異身分實體與執行收據；本 lane 不能製造 R16 PASS（L6-C50）。
- Q01（人類優先／Q01A A）由 R00/Product Owner 決定；Q02（雙主權來源／版本衝突）由 R01/PIPD Owner；Q03（199/231/62 章）由 R01/R17/PIPD Compiler Owner；全部 `PENDING`（L6-C18、C30、C31、C66）。
- RepoContext：本 lane 的 Aes worktree 是研究寫入位置，不是 SQS-THC/Fabric 目標 repo 的本機 current checkout；MVC 尚未證明原 `src/kernel/fsdt`、`temporal`、`knowledge` 的 current ABI 或測試通過（L6-C17、C48、C53）。
- Linux/Windows host：本 session 只以 PowerShell/Python 讀寫研究檔，沒有 Windows XQ/券商/GUI runtime。
- 工具與供應鏈：DOC-17 的 54/43/24/62/257/293 原登錄只是來源 ledger/候選，無 immutable commit/license/SBOM/CVE/installation（L6-C44、C46）。
- FHS/SWOF 實作本體：本 lane 未見可供執行的源碼或 binary，也未查外部網頁；任何外部實作聲稱不在本 lane 證據範圍，列 `OUT_OF_SCOPE_UNVERIFIED`。

---

## 8. 給 Main 的整合建議與待驗證事項

### 8.1 整合策略：以 SST r2 作設計基線、AES/CKRS 作工程全內鏈

1. **在 Main 的整合 matrix 明確分三層**：`SQS Financial Domain Core`（保留）、`AES 1.0.0 + CKRS 0.7.0 Engineering/Harness/Research/Evidence Chain`（取代 SWOF/FHS 的工程角色）、`Forbidden/Unavailable Effects`（DENY/HOLD）。不要把 AES 當金融 kernel，也不要把 SQS 核心掛在 SWOF/FHS Runtime 上。
2. **採用 SST 2026-11-21 r2 主文為最新作者級設計綜合**（L6-C01–C22），但引用時附上 `AUTHOR_DESIGN_ONLY`、`HOST_PENDING`、`REPO_UNBOUND`、`Q01-Q03 PENDING`、`H01-H12` 的 claim ceiling。R1/R2 作為 provenance/原意反證，不用來覆蓋最新設計，也不被最新設計抹除。
3. **把 SWOF/FHS 7-plane/8-port/7-root 需求改寫為 AES/CKRS 全內鏈工作包**：
   - `G-L6 -> AES Goal`；PLAN/TASKS -> AES plan revisions / lane tickets；bounded 子任務 -> native subagent/worktree；
   - 來源研究與定位 -> CKRS authorized-root retrieval + locator-preserving evidence ledger；
   - 來源→要求→測試→manifest -> CKRS trace/evidence/manifest + AES receipt；
   - 7 shared planes 研究、工具、知識、工作流功能 -> CKRS/AES capabilities、read-only artifacts、thin adapters；
   - ProviderOFF、fail-closed、NoTrade、R09/R00/R13 boundary -> 作為 AES/CKRS 必須測試的跨域 invariant，而不是由 AES stores 自行判定。
4. **SW-01..08 轉成 read-only artifact/evidence schema，不建 SWOF microservices**：Main 可要求後續施工者建立 `PORT_MAP.yml`：來源 Port ID -> AES/CKRS artifact schema -> producer/consumer -> rights/expiry/envelope -> 不對稱 writer 檢查 -> 拒絕碼（field-missing, wrong-producer, wrong-consumer, rights-revoked, known-at-future, schema-drift, provider-off）。但八 ports 的真正金融輸出（尤其 SW04 R09、SW08 R13）只能由原 Owner 提供，AES 只做封存／投影。
5. **AES/CKRS 的 7 根替代對照**：Main 將 FHS 七 root 逐條對到 AES/CKRS 的操作面（Goal/Plan、worktree/local build、local test receipt、lane/profile、native runtime/launcher、provider slots、owner permit seam），每一條都寫 `native equivalent + 版本 pin + POS/NEG/Stop + provider-off fallback + consumer ACK + rollback/LastGood`。失敗時只退回 **SQS-only / read-only**，不可偷偷恢復 FHS General Hard。
6. **保留金融查核項目**：建立 `financial invariant test pack`：R09 VETO 不可被 R00/LLM/AES grant 覆寫；NoTrade legal；FiveClocks/PIT future reject；Broker ACK≠Fill≠Position；GUI green≠BrokerFill；policy/rights revocation immediate fence；PIT data rights HOLD；financial canonical writer 無第二 writer。這些測試不由 AES/CKRS 工具自行簽核，必須由真 R16/原 Owner 按 scope 驗收。
7. **Conflicts 先行**：Main 把 CF-01（R2 AgentOS vs SST native-first）、CF-02（SWOF shared fabric vs optional）、CF-03（五 Seam vs 七根）及 H01/H02/H08 寫入 ConflictLedger／OwnerDecisionRequest，不得在整合報告把它們當已解。

### 8.2 可交付給工程團隊的最小工作包（不冒充已施工）

| WP | 目標 | 產物 | 前置／阻擋 |
|---|---|---|---|
| WP-A | Source/provenance closure | R6/R1/R2 manifest、行號 Locator、SHA、字數/Byte 讀回；claims 驗證器 | SourceFreeze Owner 簽核、原 Reader（尚未） |
| WP-B | Financial domain invariant pack | 5 Kernel 真 repo 確認、FiveClocks/R09/R00/Broker Facts/PIT 測試、AES/CKRS 不可越權負例 | 真 RepoContext、R16、Owner |
| WP-C | SWOF/FHS→AES/CKRS crosswalk | 7 roots、8 ports、7 planes、4 flywheels、6 self、Data Brain 功能逐項 mapping＋owner/consumer/refusal | User 指定替代方向、Owner 對 FS/GR 角色確認 |
| WP-D | AES/CKRS port adapter design | read-only schema、provider-off、envelope 驗證、manifest/evidence、no authority injection | Port schema、真實 adapter Repo、版本 pin |
| WP-E | Offline baseline HAL | `SQS core + AES/CKRS` provider-off 測試、C0/CX 缺省仍可用、NoTrade/ABSTAIN、不複製 FHS/SWOF Runtime | Windows/Host/Runtime 測試；目前 `NOT_RUN` |
| WP-F | Claim/Release boundary | ClaimCeiling、未執行清單、HOLD register、Owner decision gate；不收 production/ live 字樣 | R18/Receiver、原 Owner；全都 UNBOUND |

### 8.3 待驗證事項（交 Main）

1. 解 CF-01/02/03 及 H01/H02/H08；確認 FHS 「5 Seam vs 7 root」究竟同一軸或不同層。
2. 確認 R6 是否有任何獨立實作／binary／source tree 可供本機驗證；在未看到前，一律 `UNVERIFIED_FROM_LANE`。
3. 在 target SQS-THC/Fabric（以及本輪 repo 整合）取出真實 HEAD/tracked/ACL/currentness；由 Main 的 AES grant 限定 write scope；不可用 GitHub 快照代替。
4. 對 AES/CKRS 的 mount / plugin / version / capabilities 與 local receipts 做 Main-level audit；確認 `host_authenticity_verified=false` 的邊界，不以 local pass 冒正式 qualification。
5. 開立一個低風險、離線的端到端測試：AES Goal/Plan → CKRS source query → 證據 manifest → 8 ports read-only artifact 驗證 → no TRA / NoTrade；並跑 NEG（FHS off、Provider OFF、fake grant、R09 mutation、GUI green→Fill、unknown effect retry）。若任一失敗，維持設計/HOLD，不 release。
6. 只有 R16/R18/Receiver 按 exact scope 接受後，才可提升 claim；在任何地方保持 FIN_ORDER=DENY、DESKTOP_EFFECT=DENY、REPO_WRITE_NOT_PERFORMED、PRODUCTION_NOT_AUTHORIZED。

### 8.4 本 lane 對「可用」的答覆

- **可用**：本報告與 claims.json 可作為 Main 的 SWOF/FHS 封存研究整合 evidence bundle；來源 line locator／短引可重讀；AES/CKRS 的工程取代邊界、待驗證清單與反例已明列；可支撐 Main 寫總合報告與後續施工 backlog。
- **不可說可用／已完成**：SWOF Shared Fabric runtime、FHS general engineering base、SQS full production、Windows host、XQ GUI、LIVE ASSISTANCE、Broker write、R16/R18/Receiver/PIPD compiler、8 ports bound、7 FDA slots qualified、199/231 row-level Owner acceptance。全部仍 `NOT_RUN/HOLD/UNBOUND/DESIGN_ONLY`。

---

## 9. Claims & Evidence（67 條）

以下表由本 lane 的 `claims.json` 自動產生；所有 locator 與短引均已經本地實體行號／檔案範圍驗證。`FACT` 為來源文本明示；`INFERENCE` 為本 lane 對 AES 取代／Main 整合的鑑定推論。每條短引 <300 字元。

| Claim | Type | Claim（material claim） | Locator＋原文短引 | Confidence | Counterevidence／Gap |
|---|---|---|---|---|---|
| **L6-C01** | FACT | 最新 SST r2 主文只主張 AUTHOR_DESIGN_ONLY，host 尚待、repo 未綁、金融委託 DENY、production 未執行。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L32`<br>「claim_ceiling: AUTHOR_DESIGN_ONLY」 | High | 作者文件自述不等於原始 Reader、Host、R16/R18 或 live 授權；同文自列 host_state HOST_PENDING、repo_binding REPO_UNBOUND、production NOT_EXECUTED。 |
| **L6-C02** | FACT | SST r2 的唯一設計命題是拆除 FHS 通用工程硬依賴，使 SQS MVP/Full 在 GENIE_OFF、FHS_GENERAL_OFF、SWOF_OFF 仍可用，再以八個版本化 Shared Ports 可選接 GENIE。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68-L68`<br>「逐步拆除 FHS 通用工程硬依賴；讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」 | High | 此為作者設計命題；尚未有原 Owner 對 FHS 退出範圍或 Q02 的裁決，亦無 Windows Host/ProviderOFF 實測。 |
| **L6-C03** | FACT | SST r2 區分作者設計成功、PH 工程性替代成功、W/B 施工成功；PH 替代須原 Reader 接受，W/B 須當期 Host/Repo/PolicyEpoch/世界效果 Raw。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L70-L70`<br>「PH 工程性替代＝原件逐子需求完整落新 PH 且對應原 Reader 真正接受；W/B 施工＝有當期 Host/Repo/PolicyEpoch/世界效果 Raw。」 | High | 文末自述四 PH、24 Wave、BATCH 均未 materialize，故不得把本作者文件當成工程替代或 world PASS。 |
| **L6-C04** | FACT | 安全邊界禁止把 Human Owner 與 R09、R13、R16、R18 權位合併；RISK_VETO、NoCandidate、ABSTAIN 是合法終態，且不存在 broker_live_submit 正測。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L72-L72`<br>「`RISK_VETO→NO_TRADE`、`NoCandidate`、`ABSTAIN` 必須保留為成功可驗的終態；不存在可授權的 `broker_live_submit` 正測。」 | High | 全區仍 FIN_ORDER=DENY；無 R09/R00/R13 真身分或 Broker 授權證據。 |
| **L6-C05** | FACT | JTBD-F 要求來源、時鐘、成本可追溯且允許不下單；JTBD-E 要求真 Git PRE/POST、單效應 WriteSet、TestRaw/Undo 可被原 Consumer 重讀。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L143-L145`<br>「`JTBD-F`：來源、時鐘、成本可追溯，研究也可以「不下單」。`JTBD-E`：不是看板勾選 Done，而是真 Git PRE/POST、單效應 WriteSet、原 Consumer 能重讀 TestRaw/Undo。」 | High | 這些是設計 JTBD；同節自述 Host/Repo 待驗，無真正 PRE/POST 或 Consumer Raw。 |
| **L6-C06** | FACT | RC01 明列 FHS 必經啟動為首要根因，並以 Hermes 原生 ColdStart、GENIE/FHS OFF 仍可研究作為修復，負例是 FHS 斷線使讀稿中止。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L149-L168`<br>「\| RC01 \| FHS 必經啟動 \| Hermes 原生 ColdStart；GENIE/FHS OFF 仍可研究 \| FHS 斷線使讀稿中止 \|」 | High | RC 表為作者側聚類；原版 RootCause 精確 Span 尚待重釘，且 Hermes ColdStart 沒有 Windows 真機 Raw。 |
| **L6-C07** | FACT | SST r2 非目標明確排除未授權實盤、alpha/獲利承諾、第二套 FHS/SBL/HGK、第二金融資料法位、Broker 帳、PIPD Compiler 與強制 GENIE_ON。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L174-L174`<br>「不追求無授權實盤；不承諾 alpha/獲利；不復刻第二 FHS/SBL/HGK 全套；不建第二金融資料法位、Broker 帳或 PIPD Compiler」 | High | 非目標不能代替可行性證明；來源中仍有 HGK/Owner/Reader 缺口與舊治理義務待裁。 |
| **L6-C08** | FACT | 產品分期以 Standalone Full 的 SQS 核心可在 GENIE_OFF/FHS_GENERAL_OFF/SWOF_OFF 下使用為目標，Q01 仍待 Owner 裁決；SWOF_SQS 只是有界 Ports 與可選增益。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L180-L186`<br>「`GENIE_OFF/FHS_GENERAL_OFF/SWOF_OFF` 可用，Q01 待裁」 | High | BL-01S 是 PROPOSED 而非正式版；PH02 後續 Gate Owner 接受、真實 SQS 核心驗收皆未取得。 |
| **L6-C09** | FACT | F12 要求 SW-01..08 各 ABI/權利/Consumer/ProviderOFF 同樣本 parity；上表 POS/NEG 只是設計預期，不是已實跑；單一 Port 關閉使 Core 故障即 SWOF_OFF 反例。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L216-L222`<br>「上表的 POS/NEG 是**預期，不是已實跑**。」 | High | 無同樣本 ON/OFF Portable Parity Raw，也無任何 Port Receiver ACK。 |
| **L6-C10** | FACT | SQS 可單獨 MVP/Full；八個 GENIE Ports 是 optional Consumer，不得取走原 R09；任一 Shared Port 拿走 R09 即 SWOF_ABI_HOLD/關閉 Port 回 SQS_ONLY。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L235-L235`<br>「SW-01..08 各自有 Producer ABI/rights/ACK；SWOF_OFF baseline 可用」<br><br>`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L349-L349`<br>「SQS 可單獨 MVP/Full；八 GENIE Ports 是可選 Consumer」 | High | 仍為 ADR 作者選擇；SWOF_OFF 可用性須有真正 offline SQS 回歸 Raw，尚未執行。 |
| **L6-C11** | FACT | SST r2 責任圖把 fsdt/temporal/knowledge/harness/capability 五 Kernel 留在 SQS domain，harness 是 domain type-safe invocation 而非第二 AgentOS；SWOF/GENIE 只能經 SW-01..08 optional ports。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L316-L338`<br>「harness    domain type-safe invocation (NOT 2nd AgentOS)」 | High | 五 Kernel 的實際 repo ABI/符號/測試 currentness 尚待真實 RepoContext 綁定；圖為作者設計。 |
| **L6-C12** | FACT | FHS 七根 Native Exit Graph 按 startup/build/CI/profile/runtime/GENIE/DEV-admission 分域；每條 Edge 須 NativeEquivalent、License/Version、Shadow POS/NEG/Stop、Consumer ACK、ProviderOFF 回退，Legacy ManagedCompatibility 不得當 FHS General Hard 後門。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L370-L382`<br>「Legacy ManagedCompatibility 的 `Deadline/Scope/Owner/Undo` 待 Q02，不得作 FHS General Hard 的後門。」 | High | H01 Native-first r1 原檔缺失；七根未跑 AST/Config/RuntimeTrace 與 Consumer Probe，Q02 未決。 |
| **L6-C13** | FACT | NativeAdmissionSeam 只是接收原 Owner/Policy 可驗 ScopedPermit 的薄入口，不是新許可權威；無真原允許即 POLICY_GATE_UNBOUND，單人政策衝突不得由第二個 AI 人格冒充獨立 Checker。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L386-L416`<br>「`NativeAdmissionSeam` **不是新的許可權威**」 | High | OS_SID、Original Issuer、Repo HEAD、PolicyEpoch 均 UNBOUND；H03/H04/H05 未解除。 |
| **L6-C14** | FACT | 工具准入要求 ToolPinRecord 多欄實證；本輪 tag/installed binary/Windows build/license/first invoke 全為 NOT_OBSERVED，且 ProviderOFF 破 offline SQS 即 HARD_DEPENDENCY_REGRESSION。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L544-L553`<br>「本次 `TagCommitSHA,InstalledBinary,WindowsBuild,LicenseReceipt,FirstInvokeRaw` 均 `NOT_OBSERVED`」 | High | 無法由網頁/浮動 main 補證；無實際 Installer/ProviderOFF 測試。 |
| **L6-C15** | FACT | 八個 SWOF/GENIE Shared Typed Ports 共用最低 Envelope，但每個 Port 的 Schema 與 Consumer ACK 不可互代；Port 不得成為金融准入 token 或第九通用授權 Port。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L555-L572`<br>「不得把 Port 做成金融准入 token 或第九個通用授權 Port。」 | High | 8/8 僅 DESIGNED_NOT_BOUND；每 Port 八類負測與真 Receiver 未執行。 |
| **L6-C16** | FACT | Fabric FDA/XQ/XS 七效果槽分型，broker_live_submit 零合法正例且無可測 LiveToken；其餘槽也須各自 Build/Lease/Reader Raw，不由 GUI ACK 推 BrokerFill。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L574-L588`<br>「`broker_live_submit` **零合法正例**，`submit/replace/cancel/modify` 一律 DENY，沒有可測 LiveToken。」 | High | FDA/XQ Windows host、真 Lease、XQ build、Broker World Reader 全未 qualification。 |
| **L6-C17** | FACT | SST r2 對兩 Repo/User Guide 僅做唯讀 Brownfield 觀測與最小 WriteSet 設計；本輪所有 WriteSet 均 PROPOSED，未提交 PR/commit、未跑測試、REPO_UNBOUND。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L594-L620`<br>「本輪所有 WriteSet 均是 `PROPOSED`，未提交 PR/commit，未跑測試，`REPO_UNBOUND`。」 | High | 公開 GitHub 歷史 snapshot 不是本機 Host/RepoContext；不得轉成施工或 production 證據。 |
| **L6-C18** | FACT | SST r2 明言僅完成 AUTHOR 設計；Formal PIPD SourceFreeze/IntentCard/PI-PKG/PD-PKG/ECP/TQAEP、工程施工、實跑測試、Owner Q01-Q03、Host、Broker write、原 R16/R18/Receiver、四 PH/24W 材料化與舊書正式替代均未做。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L1013-L1055`<br>「**本次文件僅完成 AUTHOR 設計，未做：** Formal PIPD SourceFreeze/IntentCard/PI-PKG/PD-PKG/ECP/TQAEP、工程施工、實跑測試」 | High | 作者檔案結構/本地 SHA 檢查只支持文件可讀，不證明原 Reader 或世界效果。 |
| **L6-C19** | FACT | SST r2 最終真值分區把 Shared Ports 標為 8/8 DESIGNED_NOT_BOUND、FDA/XQ 七槽 7/7 DESIGNED_NOT_QUALIFIED、獨立 TQAEP 與 Publisher 為 NOT_EXECUTED、Legacy Supersession 為 PENDING。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L2131-L2157`<br>「shared_ports: 8/8_DESIGNED_NOT_BOUND」<br><br>`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L2158-L2164`<br>「legacy_supersession: SUPERSESSION_PENDING」 | High | author_document_supersession 只替換 r1 作者文字；原 92 DOC、81 原 Reader、Host、原 PIPD 權位未被替換。 |
| **L6-C20** | FACT | SST r2 證據型附錄是 AUDIT_EVIDENCE_ONLY，明言只供稽核/追溯、不得替代主文；其 frontmatter 為 ORIGINAL_READER_UNBOUND 與 AUTHOR_DESIGN_ONLY，SHA 只證明本地 bytes。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L13-L20`<br>「source_status: ORIGINAL_READER_UNBOUND」<br><br>`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L25-L25`<br>「本檔只供稽核／追溯、來源摘要與靜態反例；**不得**替代」 | High | 不得把 SOURCE_PRESENT/EXPECTED_POS 當原 Reader、R16/R18、Host/Repo 或世界效應 PASS。 |
| **L6-C21** | FACT | 證據附錄的本地靜態檢查（精確 ID 差集、92/92 SHA、81 H1 卡等）不是獨立 Checker；已知 H01/H02/H08 原缺口、Q01-Q03 未批准，作者補稿僅啟用作者文字，不授予 Repo/金融 Effect/Compiler/R16/R18/舊書取代。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L1885-L1906`<br>「`AUTHOR_DESIGN_ONLY`、`HOST_PENDING`、`REPO_UNBOUND`、`Q01..03=PENDING`、`H01..12`、`ORIGINAL_CORPUS_SUPERSESSION_PENDING`、`FIN_ORDER=DENY` 都在正文」 | High | 附件自身已列明非 Plugin review_core、非原 R16/TQAEP、非 Hermes Host、非真 Git/GUI/交易世界測試。 |
| **L6-C22** | FACT | SF-EELS 被定義為官方文件中的可追溯架構別名，不是新的 runtime、SSOT、公司產品或 canonical R Actor。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L76-L76`<br>「屬文檔中的可追溯架構別名，不是新的 runtime、SSOT、公司產品或 canonical R Actor。」 | High | 仍為 [D] 設計視角；不得把架構別名實體化為新服務或第二財務真相。 |
| **L6-C23** | FACT | 主體主軸要求雙環（PIPD 前置契約環＋SQS 金融產品環），並規定從 Computed 到 Promoted 的每個金融狀態都不得因名稱相似而合併。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L81-L122`<br>「`Computed≠ObservedMethod≠QualifiedSetup≠RiskAuthorized≠HumanApproved≠OrderIntent≠SubmitAttempt≠BrokerACK≠Fill≠Position/Cash≠ReconciledBoR≠Promoted`」 | High | 文件自述僅設計起點，未取得正式 PI/PD、獨立驗收、真實施工證據。 |
| **L6-C24** | FACT | 五個窄腰保留原名與 Owner：Weekly/Daily Bias Profile、MTF Responsibility Profile、Scenario Playbook Contract、Performance Review Profile、Controlled RSI Profile。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L124-L134`<br>「[S:B:144–154, U vol02 R4-06；原 5 名稱與原 Owner 保留。]」 | High | 表格為融合映射；原 B/U 原件與 Child Span 未完成獨立 Owner 審定。 |
| **L6-C25** | FACT | SWOF 七 shared planes 各有允許輸出與禁止輸出；DCCF 八邏輯槽保留但 CR-A06 未裁；四飛輪與六自能力只能產 Candidate/Proposal，真 loop 需獨立 R16 與人類 R18，AI 自評估/自核准/自發布非自舉成就。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L322-L346`<br>「只有獨立 R16 和人類 R18 的接收流程才能形成受控 loop；AI 「自評估=自核准=自發布」是 SoD 破壞，不是自舉成就。」 | High | 七 plane 的 Producer/Consumer 為設計映射；無真 Receiver ACK、無實測飛輪改善或 DCCF 服務。 |
| **L6-C26** | FACT | 正式七 Primary Kinds 為 PRODUCT=1、CAPABILITY=39、ARTIFACT=94、COMPOSITION=16、LIFECYCLE=18、PLATFORM=12、RUNTIME_UNIT=19，合計 199；禁第八 Kind，且 199 身份不等於 199 常駐進程/服務，必要時先 modular monolith + typed ports。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L229-L243`<br>「native_expected: {PRODUCT: 1, CAPABILITY: 39, ARTIFACT: 94, COMPOSITION: 16, LIFECYCLE: 18, PLATFORM: 12, RUNTIME_UNIT: 19}」<br><br>`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L82-L82`<br>「199 身分對應 199 常駐進程。必要物理實作採 modular-monolith-first + typed ports + 可替換 adapters」 | High | 199/231 僅身份/關聯設計分母，未經 row-level Owner currentness 重簽，也不是已實裝數。 |
| **L6-C27** | FACT | 需求母集 N-01..N-44 明列最終使用者/研究員若無安全決策與 NoTrade 的產品定位，不是保證獲利；產品失焦來自多 OS/多文件/權限與時鐘混亂。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L115-L115`<br>「台股當沖分析/操作者要安全決策，不是自動獲利承諾；多 OS 造成產品失焦」 | High | N-01..N-44 是規劃分類需求，非逐 clause 原子驗收所有需求；需 Owner 原子化。 |
| **L6-C28** | FACT | SWOF 共用能力被明令不得輸出 Broker Fill 或最終 RiskAuthorization；MS-CEP fitness 不是風控放行，DCCF 62 筆非全安裝，FAR/TQAEP/RSI 僅候選/驗收/受控演化。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L263-L291`<br>「`SWN/SWNDF`：來源和市場語義節點、真實世界事實、known_at、source/rights/lineage；不產真 Broker Fill 或最終 RiskAuthorization。」 | High | 此為架構線；無現行 SWOF runtime/Reader 證據，不能由來源自述 PASS 推定已運作。 |
| **L6-C29** | FACT | 來源明列 12 項假陽性：檔案 hash/199 rows/231 rows/工具可載入/界面綠燈/官網規則/多 Persona/好 Sharpe 等均不得升格成 Runtime、合格、獨立 Checker 或 Release。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L455-L468`<br>「原 7K 正文有 199 ⇒ 不能推斷 199 全部 CURRENT ACTIVE；逐 row 驗 `currentness`。」 | High | 這正是 archive 內部的反證規則；任何只數行數或引用作者 PASS 的整合都會犯此錯。 |
| **L6-C30** | FACT | 整合校正十問自己標 DESIGN_RESEARCH_ONLY；10 問/50 D-ID 只有 D-033、D-044、D-075 三條 locked，其餘 47 條是 AI 建議、Owner approvals=0/47。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md:L26-L26`<br>「claim_ceiling: DESIGN_RESEARCH_ONLY」<br><br>`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md:L46-L46`<br>「**僅三條 locked**：`D-033`（62 章獨立）、`D-044`（NoTrade/EMPTY/EXPIRED 合法）、`D-075`（Paper/XQ ≠ Broker Fill）。47 條非 locked 給定明確優先研究建議及否決條件，但 `Owner approvals=0/47`，不代表 47 條沒有工作。」 | High | Q08 推薦 A「控制面與七 plane 共享 typed Port」只是 OWNER_APPROVAL_REQUIRED 建議，不是 Owner 已決議。 |
| **L6-C31** | FACT | 十問作者自列全量 Open-TT 包括 47 D-ID 未簽、Native199/231 逐行 Owner 未確認、Repo ABI、Checker/Receiver、Broker 與資料 PIT 均缺；47/47 人類批准為 NOT_RECEIVED。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md:L4517-L4536`<br>「**47/47 的正式人工批准狀態**：`NOT_RECEIVED`；三 locked 不再重新徵求規範定案，但其工程執行仍需要有權 Owner/證據。」 | High | 文件仍稱這不摧毀 TT，不得把建議答案當批准；工程執行證據亦未完成。 |
| **L6-C32** | FACT | SPEC/LEDGER/DELIVER r2 為 DESIGN_ONLY_NOT_PI_READY_NOT_PD_BOUND、claim LOCAL_DESIGN_CANDIDATE；checker/human/release UNBOUND、broker_write DENY、repo NOT_BOUND；文件全部 TEST 預期皆待 Oracle，無真 checker receipt 不填 PASS。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L17-L24`<br>「mode: DESIGN_ONLY_NOT_PI_READY_NOT_PD_BOUND」<br><br>`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L29-L29`<br>「無真 checker_execution_receipt 不填 PASS」 | High | 本地設計候選；source manifest 不是合法 freeze，Owner/Reader 未批准。 |
| **L6-C33** | FACT | SPEC r2 區分既有雙工程基座：SQS 舊五 Kernel 金融實作與 Fabric FDA，但只限 LOCAL/PAPER/SHADOW/NO-LIVE-WRITE，且 FinancialContractKernel、FDA Desktop Sensor、Broker Fact 三種真相不可互代。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L42-L55`<br>「`FinancialContractKernel ≠ FDA Desktop Sensor ≠ Broker Fact`」 | High | 兩 Repo/Guide 僅歷史唯讀來源；既有 231 tests/Daily 11/11 不繼承為現案獨立 check。 |
| **L6-C34** | FACT | SPEC r2 的 REQ-PATCH-01..18 保留舊版盤點、單一金融 SSOT、遺產處置、跨庫法位、不能自動下單與工具分母不縮，且全部為 CANDIDATE_NOT_TESTED；它們可獨立 NACK，不替代原 60 REQ。 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L289-L317`<br>「這 18 條是工具整合 r2 已核對的 PATCH 子要求，不替代原 `REQ-SQS-C001～C060`。每項均可獨立 NACK；`AcceptanceCue` 是待執行的 oracle，不是宣稱已 PASS。」 | High | requirements_trace_closure=UNBOUND；18 條皆未執行、未獨立驗收。 |
| **L6-C35** | FACT | DOC-01 把 NoTrade 視為成功合規決策而非 0 分 KPI，禁止 KPI 逼系統交易；所有 CH-04 baseline 為 UNMEASURED，不能虛構改善率。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md:L626-L634`<br>「NoTrade 被當作 0 分成交 KPI \| 把 outcome 只定義「下單率」 \| `NoTradeReason@1` 視作成功合規決策 \| 不許 KPI 逼系統交易 \| `KPI_GAMING`」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md:L12739-L12751`<br>「此處所有 `baseline_status=UNMEASURED`」 | High | MetricDefinition 為設計契約；Owner 未設門檻，baseline 未量測。 |
| **L6-C36** | FACT | DOC-01 的金融決策鏈要求 R09 VETO 或資料/權利/scope 不符即 NoTrade，重試不得另發第二單；R00 批准有 scope/TTL，不可將研究或 shadow 自動升格 live。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md:L12866-L12923`<br>「任一 R09 veto、資料缺失、權利過期、token scope 不符都導向 NoTrade，不得從事件重試中發出第二張單。」 | High | 無真 R09/R00 token 或 Broker 權限；金融權限表全部只是契約設計。 |
| **L6-C37** | FACT | DOC-02 的主寫僅限 CH-06/07/08；七 Kind、Native199、SWOF231、H1-23 是不同分母，不可加總成實際部署；R09 Veto、R00 人類、Broker fact 與 NoTrade 是硬邊界。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md:L32-L38`<br>「七 Kind 是 SQS 本體類別；Native199 是靜態註冊分母；SWOF231 是上游 crosswalk；H1-23 是適用性判定；三者永不加總成實際部署物件。」 | High | 本檔最高 DESIGN_AUTHOR_STATIC_ONLY；無 SourceFreeze/Checker/Owner/Runtime。 |
| **L6-C38** | FACT | DOC-02 列出的設計痛點包括既有 ICT/SMC、週日研究、五 Kernel 不能推倒重建；外來 SWOF/OSS 易變成第二金融主權；分類混淆、GUI/券商事實混淆、重造輪子與自簽驗收均為失敗。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md:L60-L69`<br>「既有 ICT/SMC、週/日研究及五 Kernel 不能被推倒重建」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md:L60-L69`<br>「外來 SWOF／OSS 容易變成第二金融主權」 | High | 是作者 design 摘要，不是 Repo/World 證據；對應負例仍待真 fixture 執行。 |
| **L6-C39** | FACT | DOC-03 規定金融事實唯一 canonical writer 是 SQS Finance Domain/source-resolved src/kernel/fsdt；HGK WorkOrder、PIPD lifecycle、Fabric effect 與 SWOF 投影都不能再主寫金融真理。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md:L304-L338`<br>「金融事實之唯一 canonical writer 屬 SQS Finance Domain／source-resolved `src/kernel/fsdt`，HGK WorkOrder、PIPD lifecycle、Fabric effect 與 SWOF 投影不得在自己的命名空間再主寫金融真理。」 | High | 唯一 writer 須真 Repo ABI/API 確認；本檔自述未執行。 |
| **L6-C40** | FACT | DOC-03 的五窄腰與 ABI 只准 READ_ONLY/SHADOW/LOCAL_PAPER，不把 OrderSubmit 當效果 token；at-most-once 為最多一次而非必然一次，UNKNOWN 先 readback，rollback 不得宣稱回滾券商事實。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md:L339-L373`<br>「在本 branch 只准 `READ_ONLY,SHADOW,LOCAL_PAPER`」 | High | 仍是設計分支；R09/R00 原生閘、Broker 回執均 UNBOUND。 |
| **L6-C41** | FACT | DOC-14 將 SWOF Shared Fabric 邊界訂為八個具方向/所有權/拒絕規則的 read-only Typed Ports；唯一允許效力是本地設計/觀測 receipt，不是世界效果，也不得攜帶 human_approval/risk_clearance/broker_fill/order_action。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L110-L129`<br>「窄腰為八個具方向、所有權及拒絕規則的 read-only Ports；界線上唯一允許的效力是「寫入本地設計／觀測 receipt」，不是世界效果。」 | High | Port schema 2.0.0 是設計；無真 Owner service/Receiver ACK 或 Windows/Host 實測。 |
| **L6-C42** | FACT | DOC-14 對各 Port 的 Provider-off 規定真缺席時回 UNKNOWN/NO_SCREEN_OBSERVATION/UNCONFIRMED 等，不採 CLEAR 或補填；parity 需五種獨立觀測（exact citation、rights/PIT、owner/type、revocation/epoch、NACK/ABSTAIN）。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L547-L575`<br>「Provider-off 需要五種相互獨立的 parity 觀測：引文 exact reconstruction、rights/PIT decision、owner/semantic type、revocation/epoch、NACK/ABSTAIN outcome。」 | High | 係設計 Golden Exit；未有實際 provider-off fixture 或真 Receiver raw。 |
| **L6-C43** | FACT | DOC-14 要求四個互不替代的 Storage Planes 與三個 Memory 類型（Episodic/Semantic/Procedural）治理分隔；Procedural 需 Owner 批准，不得含 broker token，無真成交或未核准金融規則。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L597-L624`<br>「下列四個儲存面是四種**互不替代的資料責任**，並非為每個面新建一個昂貴 Provider。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L766-L780`<br>「**Episodic** 記一次研究事件及其可重播來源，不等於真實成交；**Semantic** 是帶 source/版本的術語映射，不等於已核准金融規則；**Procedural** 是經 Owner 核准的 SOP 引用，不含 broker token 或操作指令。」 | High | Storage/Reader 為 author schema design；真存取 Reader、rights/withdrawal 實測未完成。 |
| **L6-C44** | FACT | DOC-17 的工具章不是安裝令、不是 PI/PD/ECP/TQAEP 收據；工具狀態分清 SOURCE_READ/DESIGN_SELECTED/QUALIFICATION_PENDING 等，全部初選最高 DESIGN_SELECTED，未 pin/license 即 EVAL_ONLY/DEFER。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md:L35-L99`<br>「本文件全部工具初選最高到 `DESIGN_SELECTED`，無 RepoContext、授權、SBOM pin/准入的資產保持 `EVAL_ONLY/DEFER`。」 | High | 八技能有 schema/案例檔可讀，但 NOT_EXECUTED；歷史 GitHub/tool page 不是本機安裝。 |
| **L6-C45** | FACT | DOC-17 只讓 OpenSpec/Spec Kit 等成為以 PIPD PI atom 為唯一 canonical source 的派生視圖；工具成功不能取得主寫權，同 change 雙寫 canonical SPEC 即 ERR_DUAL_CANONICAL_WRITER 並隔離。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md:L196-L236`<br>「工具不得以執行成功取得主寫權。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md:L196-L236`<br>「同一 change 禁止雙工具同時 write canonical SPEC。」 | High | 工具實際版本/licence/ABI 尚待 pin；此為設計 canonical writer 仲裁。 |
| **L6-C46** | FACT | DOC-17 保留 43/24/62/257/54 技術與 293→73 工作流分母，禁止以 73 合成 293；293 身份為 UNKNOWN_IDENTITY，不發明 ID，且 62 候選不是 62 服務。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md:L2952-L3039`<br>「73 real route IDs preserved; 293 claimed original workflow set cannot be synthesized from 73。」 | High | 分母保留是靜態 ledger；每列工具 install/license/currentness 與 293 原身份仍未綁。 |
| **L6-C47** | FACT | DOC-20 正式更正七 Primary Kinds，WF/Integration/Assurance/Delivery 不得當第八 Kind；199/231 可作設計母表但 REGISTRY_199_231_OWNER_UNRATIFIED，而且 pi_ready=NOT_ISSUED、repo NOT_BOUND。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md:L13596-L13618`<br>「Workflow、Integration、Assurance、Delivery 是各種型別下的工作流/Port/證據用途，不是新增 Kind。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md:L48789-L48836`<br>「pi_ready: NOT_ISSUED」 | High | 作者端 CH43 r2 設計，非 Owner 批准；E1/Realtime 更高層級與源條款需獨立復審。 |
| **L6-C48** | FACT | DOC-21 把 PI 與 PD 晚綁定分開；本次 SWOF_SQS-THC 真觀測為 NOT_BOUND/NOT_RUN_DESIGN_ONLY，PD-10 PREDEV_READY 16 路均不成立，只能 NOT_ADMITTED_DESIGN_ONLY；PREDEV_READY 也不授 effect。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md:L344-L366`<br>「對 SWOF_SQS-THC 本次實際觀測值設 `NOT_BOUND / NOT_RUN_DESIGN_ONLY`」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md:L874-L896`<br>「本文所有實際條件均不滿足，PD-10 決策只能 `NOT_ADMITTED_DESIGN_ONLY`。」 | High | 無 Owner 本地 checkout、無 PDR receipt、無 Repo 寫權限；GitHub 只讀觀測不是 LOCAL_GIT。 |
| **L6-C49** | FACT | DOC-22 的 effect admission 分 DEV_SQS/DEV_FABRIC/OPS_SERVICE/FDA_DESKTOP/FIN_ORDER，文內任何域都不可真的執行；at-most-once 不是正好一次，UNKNOWN 不第二次 dispatch，Fill 不能由回滾刪除。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md:L31-L58`<br>「任何域在本篇均不可真的執行。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md:L2978-L3001`<br>「**at-most-once 不是正好一次。**」 | High | 所有 effect fixture 為合成離線；R00/R09/Token/Repo/Windows 皆未綁定。 |
| **L6-C50** | FACT | DOC-23 區分 EvidenceExpectation 規格與真正的 EvidenceReceipt raw observation，沒有 Signed Receipt 不得 PASS；真正 Independent Checker 須與 Maker 不同實體，本輪 TQAEP_NOT_EXECUTED、release NOT_AUTHORIZED。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md:L1378-L1410`<br>「`EvidenceExpectation` 是設計階段需要何種外部證明的規格；`EvidenceReceipt` 是在被允許的確切環境執行後，捕捉到可稽核 raw observation 與 subject hash 的事實。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md:L2297-L2314`<br>「TQAEP_NOT_EXECUTED」 | High | 作者體文可讀與 static schema 檢查不等於獨立 TQAEP 或 production。 |
| **L6-C51** | FACT | DOC-24 規定六個 Receiver 的 signed challenge 只確認同 candidate bytes，不授予 R00/R16/R18；SWOF 窄腰 read-only projection 排除 broker token/成交/lease，禁止 SWOF scope escalation。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md:L35-L90`<br>「對六個 Receiver 逐一做 scoped signed challenge；ACK 只確認收到同一 candidate bytes，不授予 R00 金融批准、R16 獨立驗收或 R18 發布。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md:L211-L235`<br>「project immutable subject_hash/source_ref/rights/time, redact prohibited fields」 | High | ACK/NACK/Receiver 均未實際收到；所有 observed test receipts NOT_EXECUTED。 |
| **L6-C52** | FACT | DOC-25 選擇 modular monolith first + typed ACL + strangler + read-only parity harness + feature-flag OFF，不新增第二 OMS/BoR/Risk/NoTrade/TrialRegistry/AgentOS；分服務若造成第二 Book writer 或重複 Broker dispatch 即 SECOND_FINANCE_WRITER 並回退 ABI。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25.md:L784-L802`<br>「**架構裁決**：現時選 `modular-monolith first + typed ACL + strangler + read-only parity harness + explicit feature-flag OFF`」 | High | 沒有真實 workload/SLO 基準，也未實際部署、洗牌或 provider-off 實測。 |
| **L6-C53** | FACT | DOC-26 以 SOURCE_ASSERTED、REPO_OBSERVED、DESIGN_PROPOSED、EXECUTION_VERIFIED 四分法防混；五 Kernel 只准 thin wrapper 與 parity，不建立新 financial truth/scheduler/memory writer/capability verifier。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26.md:L37-L55`<br>「**事實四分法**：`SOURCE_ASSERTED`（來源主張）、`REPO_OBSERVED`（遠端 SHA／symbol 存在）、`DESIGN_PROPOSED`（此稿 typed 規格）、`EXECUTION_VERIFIED`（只有未來真 checker receipt 可建立）。」 | High | 真 repo test/independent acceptance 未做；Kernel ABI 與 caller graph UNBOUND。 |
| **L6-C54** | FACT | DOC-27 區分 WorkOrderToken、DesktopCapabilityAdmission、FinancialHumanApproval 三種不可互換 token；GUI/UIA green 絕不轉為 BrokerFill，ProviderOff 只准退化 GUI 額外能力，SQS 五 Kernel/風控/NoTrade/HITL 不可退化。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md:L54-L94`<br>「`WorkOrderToken`（HGK 執行工作准入）、`DesktopCapabilityAdmission`（Fabric FDA 某個 action/variant/backend 的資格准入）、`FinancialHumanApproval`（R00 或上位金融 owner 的真人金融權限）是三個**不具可賦值關係**的 typed object。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md:L1213-L1260`<br>「將 UIA green 轉成交易訊號入場門檻或 Broker Fill => FALSE_FILL。」 | High | 沒有真 Windows/XQ build/five process/extern effect；所有 fixture SQL/UNIQUE 只是設計。 |
| **L6-C55** | FACT | DOC-28 要雙 Repo 各自驗證/變更/rollback，不假設跨庫原子提交；BASE18 全部 ASSET_NOT_BOUND/HOLD；SWOF 只能消費受控投影，ORDER_INTENT 不可直接執行，LIVE_FINANCIAL_EFFECT 永 DENY。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md:L39-L121`<br>「`ORDER_INTENT` 可由研究產出但不能直接執行；真實效果須後續真實 ECP token／同一效果閘門授權。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md:L1324-L1354`<br>「所有 `ABI/license/owner approval/fixture execution` 均為 `NOT_OBSERVED→HOLD`，不可假定 BASE18 已具生產資格。」 | High | 雙 RepoContext/git blob 逐資產/ABI 未驗；不同 repo 不能假設 atomic commit。 |
| **L6-C56** | FACT | DOC-29 最終 Claim Truth = DESIGN_CANDIDATE/NOT_QUALIFIED；未解 SourceFreeze、Owner、Repo、Independent Checker、Receiver ACK、FIN effect DENY、desktop effect DENY、production NOT_AUTHORIZED，50 真 Owner 語義未簽。 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md:L12188-L12280`<br>「`source_freeze=NOT_RATIFIED`, `owner_approval=UNBOUND`, `repo_context=NOT_BOUND`, `independent_checker_receipt=MISSING`, `receiver_ack=MISSING`。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md:L12188-L12280`<br>「claim_ceiling=DESIGN_CANDIDATE / NOT_QUALIFIED」 | High | 靜態 schema/欄位/章節檢查只支持作者稿件可讀；真獨立檢查與 Windows/Broker 世界測試未做。 |
| **L6-C57** | FACT | 2026-10-16 總藍圖 r2 自身就是 DESIGN_DRAFT_AUTHOR_STATIC_CHECK，Owner UNBOUND、Repo 未晚綁定、Checker 未有 Receipt、Receiver 無 ACK、Broker write DENY、live trading BLOCKED。 | `R6_SWOF_ARCHIVE/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L1-L26`<br>「claim_ceiling: "DESIGN_DRAFT_AUTHOR_STATIC_CHECK"」<br><br>`R6_SWOF_ARCHIVE/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L1-L26`<br>「owner_approval: "UNBOUND"」 | High | 作者自述保存 r1 設計原意/分母，不代表已認證 Repo 或交易授權。 |
| **L6-C58** | FACT | 總藍圖把 Loop-F 金融效果與 Loop-L 知識/研究獨立；SWOF Shared Fabric 只輸送合法授權共用能力，SQS 五 Kernel 才是 Brownfield 主體，FDA 是共享 GUI 限定能力，PIPD 是編譯/驗證/交付程序。 | `R6_SWOF_ARCHIVE/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L115-L118`<br>「金融 Loop-F 和知識／候選 Loop-L 獨立；SWOF Shared Fabric 只輸送經合法授權的共用能力；SQS 五 Kernel 是 Brownfield 主體；FDA 是共享 GUI 限定型能力；PIPD 用於確定性編譯、驗證與交付。」 | High | 屬 r2 高保留審查修補候選；未正式替代原始 92 DOC/原 Owner。 |
| **L6-C59** | FACT | R1 早期 SQS 工程 DOC-00 已列明非目標：第二個 Financial Kernel、把 Hermes memory 當 control truth、XQ UI/log 當 Execution BoR、以 human approval 覆寫 survival/security/rights veto、以 ledger/manifest 當正文。 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L134-L142`<br>「非目標包括：建立第二個 Financial Kernel；把 Hermes memory 當 control truth；把 XQ UI／log 當 Execution Book of Record」 | High | R1 的分母/ClaimCeiling 同樣不等於目前 Host/Repo 驗收；僅作前史原意交叉對照。 |
| **L6-C60** | FACT | R1 ECP DOC-07 把 R09 Independent Risk Gate 與 R00 Human Effect Gate 分開；Risk/Ruin/Legal/Rights/Security Veto 不可被 HumanApproval 覆寫；Research/Paper/Shadow 的 broker effect 為 0，LIVE_ASSISTED BLOCKED、AUTONOMOUS_LIVE PROHIBITED。 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md:L74-L116`<br>「HumanApproval cannot override RiskVeto / LegalVeto / RightsVeto / SecurityVeto / RuinVeto」<br><br>`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md:L1403-L1457`<br>「LIVE_ASSISTED：`BLOCKED` pending separate admission」 | High | R1 只宣稱 author-side static candidate；不代表已執行或已核准 production。 |
| **L6-C61** | FACT | R2 設計原意討論-5 指出 SQS-THC 原命名為 TW-ICT FSDT Kernel, Hermes-Centered Manager, Codex-Primary Worker；Codex 是主要 Worker 而非唯一執行者，Harness 不等於 Codex。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L36-L106`<br>「Codex 是**主要 Worker**，但不是所有執行的唯一執行者。」 | High | 這是 2026-08-01 命名討論；後續 r4/SST 的 Host/AgentOS 角色演進需另行 Owner 裁決。 |
| **L6-C62** | FACT | R2 2026-08-02 最終收斂藍圖曾把 FSDT 當唯一金融 Kernel、Spartoi AgentOS 當唯一控制真相、Hermes 當預設 Manager、Codex 當受限主 Worker；該當時版本同時標實作/runtime NOT_RUN、Paper/Shadow/Live NOT_RUN/BLOCKED、Release FAIL_CLOSED。 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L30-L48`<br>「**FSDT 是唯一金融 Kernel；Spartoi AgentOS 是唯一控制真相；Hermes 是預設 Manager；Codex 是受限主 Worker；外部成熟能力最大化復用，只自建不可外包的權威、權限、HumanGate、Receipt／Reconciliation、風險否決與薄 Binding。**」 | High | 此 R2 版本較早；SST r2 2026-11-21 主張 FHS 通用工程硬依賴移除並以 Hermes native-first 取代舊控制角色，兩者差異需 Main 以最新 Owner 裁決處理，不可偷偷沿用舊 AgentOS 主權。 |
| **L6-C63** | INFERENCE | INFERENCE：SQS 核心應保留在其唯一金融 domain；SWOF Shared Fabric/七 planes/八 ports 的研究、知識、工作交換、工具能力與檔案 evidence 功能應改由 AES 1.0.0 + CKRS 0.7.0 的全棧/全內鏈工程控制與證據鏈承接，而非重建第二套 SWOF 服務。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68-L68`<br>「逐步拆除 FHS 通用工程硬依賴；讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md:L304-L338`<br>「金融事實之唯一 canonical writer 屬 SQS Finance Domain／source-resolved `src/kernel/fsdt`，HGK WorkOrder、PIPD lifecycle、Fabric effect 與 SWOF 投影不得在自己的命名空間再主寫金融真理。」 | Medium-High | AES/CKRS 不在來源正文內；這是本輪指定替代基座的整合推論，尚未有 Port-by-Port adapter、ProviderOFF 實測或 Owner probe。 |
| **L6-C64** | INFERENCE | INFERENCE：FHS 七根工程父依賴應由 AES 的 Goal/Plan/TASKS、JIT/HARNESS/LOOP、lane lease/grant、worktree/receipt/handoff 等全內鏈控制取代；但 AES 只管工程控制與證據，不得取代 Original Issuer、R09/R00/R13/R16/R18 或金融/Repo 真權限。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L370-L382`<br>「Legacy ManagedCompatibility 的 `Deadline/Scope/Owner/Undo` 待 Q02，不得作 FHS General Hard 的後門。」<br><br>`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L386-L416`<br>「`NativeAdmissionSeam` **不是新的許可權威**」 | Medium | AES receipts 自身為 TEST_ENV_ONLY/host_authenticity_verified=false；需 Owner 認可、Adapter 設計及真實 Host/Repo 驗證，尚無 host attestation。 |
| **L6-C65** | INFERENCE | INFERENCE：八 Shared Ports 應降格為 AES/CKRS 的 read-only 檔案/artifact/evidence schema 與交付接口（去識別決策摘要、工具證據、受界任務封包、R09 唯讀摘要、螢幕觀測、oracle/fixture、契約 handoff、Broker 已對帳摘要），不得成為新的內部鏈授權 token；所有 R09/R00/Broker 真實 writer 留在金融域。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L555-L572`<br>「不得把 Port 做成金融准入 token 或第九個通用授權 Port。」<br><br>`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L110-L129`<br>「窄腰為八個具方向、所有權及拒絕規則的 read-only Ports；界線上唯一允許的效力是「寫入本地設計／觀測 receipt」，不是世界效果。」 | Medium | 八個 Port 的具體 AES/CKRS 欄位對映、版本 pin、負例與 same-sample ProviderOFF parity 尚未建立；AES 只是替代工程基座，不是來源內已存在之實作。 |
| **L6-C66** | INFERENCE | INFERENCE：Main 應把 SST 2026-11-21 r2 當最新作者級設計整合基線、把 R1/R2 當原始意圖/前史交叉證據；但因原 Reader 未綁、Q01-Q03 未決、H01/H02/H08 及 FHS 五 Seam/七根口徑差異仍在，必須維持 HOLD/ConflictLedger，不能宣稱 archive supersession 或正式 production。 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L62-L70`<br>「`AUTHOR_DESIGN_ONLY`；本輪 r2 作者正文**已啟用**（`USER_DIRECTED_DESIGN_ACTIVE`），原四冊、原 PH、Native Host、正式 PIPD、Repo 及金融領域都沒有宣稱被啟用或取代。」<br><br>`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L1749-L1749`<br>「PLP-12｜SWOF 八 Shared Ports、FHS 五 Seam、GENIE Consumer」 | High | 本推論是 bounded lane 的整合建議；Original Reader/Owner 決定不在本 lane 權限，五 Seam 與七根是否同一軸尚待裁決。 |
| **L6-C67** | FACT | R1 工程 DOC-00 的角色表把 SQS-THC 定為唯一建置／驗收／交付主體，FSDT 持有金融語義、RBWI 持有人類操作契約、Spartoi AgentOS 持有 canonical task/control state、Hermes 是 replaceable manager host、Codex 是 bounded worker；角色表面不得互換。 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L187-L255`<br>「SQS-THC 是本次唯一建置、驗收與交付主體。TW-ICT FSDT 持有金融語義；RBWI 持有人類操作契約；Spartoi AgentOS 持有 canonical task/control state；Hermes 是可替換 manager host；Codex 是 bounded worker」 | High | 此為 2026-08-04 R1 前史角色表，不代表目前 Repo/Host 或 R6 後期 AgentOS/Hermes native 角色已完全一致；需與 SST r2 做 Owner 裁決。 |

---

## 10. 讀過、局部掃描與未讀／未決清單

### 10.1 已細讀並有 claims 引用的來源（26 實檔）

**R6（22）**

- `藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`：除 lines 1–14、20–75、90–219、316–416、544–620、1001–1062、2115–2166 等 claims 範圍外，亦讀 stage/safety/checklist/pipeline 段落；用於 FHS、8 ports、成功分層、GT/12 個 claim rules。
- `藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`：lines 1–65、1715–1785、1860–1908，用於 evidence-only、SHA、H01/H02/H08、81 H1、Port/Seam 口徑差異。
- `藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md`：lines 1–75、113–190、450–610，用於完整前史藍圖、SF-EELS/Loop-F/Loop-L、DOC/claim ceiling。
- `P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md`：lines 24–136、320–355、634–688，用於 SF-EELS／雙環／五窄腰／7 planes／飛輪／TT。
- `P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md`：lines 31–114、109–246、263–292、399–483、509–527、744–770、945–980、1188–1217；用於 7K/Native199/44 需求/12 假陽性/SWOF 邊界。
- `P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md`：lines 5–48、466–505、544–582、735–771、963–1075、4350–4413、4517–4544；用於 Q01/Q03/Q08/50 D/Open TT。
- `P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md`：lines 1–65、200–350 等；用於 DESIGN_ONLY、雙基座、18 PATCH/REQ。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md`：lines 38–125、526–652、12732–12924、13679–13725 等；用於 JTBD、痛點、NoTrade/KPI、金融 kernel。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md`：lines 26–75、680–790、950–990；用於三章主寫、7K/199/231、痛點／ownership。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md`：lines 23–90、304–380；用於金融主權、Loop-F/L、五窄腰、ABI、brownfield。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md`：lines 26–145、145–230、452–498、518–575、601–695、766–784；用於 8 ports、Storage4/Memory3、provider-off、seam。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md`：lines 35–115、196–250、379–448、2952–3045；用於工具准入、OpenSpec/SpecKit、43/24/62/257/54/73/293。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md`：lines 13557–13625、13900–13965、48708–48894；用於 7 Primary kinds 更正、PI_READY NOT_ISSUED。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md`：lines 35–110、344–390、874–944、9803–9856；用於 PD 10 區、RepoContext 未綁、PREDEV/claim ceiling。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md`：lines 31–95、1537–1575、1836–1875、2667–2708、2978–3005、7745–7788；用於 5 effect domain、token、at-most-once/unknown、Gate/lib。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md`：lines 44–103、136–170、1378–1425、2297–2335、4375–4410、4530–4565、4619–4652；用於 expectation/receipt、TQAEP、SoD。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md`：lines 35–90、211–260、261–405、647–744；用於 Delivery/ACK、SWOF narrow waist、rollback/provider exit。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25.md`：lines 27–125、155–201、784–802、855–925、1041–1084、1680–1720；用於 modular monolith/ACL/strangler、五 kernel vs narrow waist、21 Skills/12 Views。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26.md`：lines 37–75、159–210、312–375、522–560、1294–1328、1486–1525、2745–2775；用於 brownfield 五 kernel、ABI、Search-Before-Build、DAG。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md`：lines 42–94、94–135、520–577、578–658、702–769、769–821、1213–1260、1427–1465；用於 token 分型、引號 GUI、provider-off、Author Body Gate。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md`：lines 35–121、1324–1365、5365–5454、5454–5560；用於 JTBD-28、7K、cross-repo、BASE18 HOLD、SWOF consumer、LIVE DENY。
- `DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md`：lines 58–139、12188–12280；用於 final claim truth、SourceFreeze/Owner/Repo/Checker/Receiver blockers。

**R1（2）**

- `【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md`：lines 74–170、187–255、376–435；用於原產品身份、角色圖、非目標、claim ceiling。 
- `【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md`：lines 40–116、512–575、656–705、1025–1050、1248–1328、1403–1457；用於風險/人類雙 Gate、Hard Veto、Product Mode、E4 DENY。

**R2（2）**

- `SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md`：lines 1–120；用於 SQS/SQS-THC 命名與 Codex 非唯一執行者。
- `SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md`：lines 28–72、245–290、368–462；用於早期 FSDT/AgentOS/Hermes/Codex 角色與 claim ceiling。

### 10.2 局部掃描／僅作盤點（不可稱全文細讀）

- R6 所有 30 個 `DOC/`：已取得路徑與檔案大小；未列入 1.3 的其餘 DOC 僅作標題／關鍵詞快速檢視或目錄盤點，不列入 claims。
- R6 所有 `藍圖/各DOC藍圖/` 與 `P0/` 其他檔：檔案大小與可能路徑盤點，未作獨立 claims；`全DOC藍圖`、`不可降級章節`、`專家角色總表`、`整合校正十問`（原問卷）等只作導覽/背景，不使用其未讀段落支持 claim。
- R1 其他 DOC（DOC-01..12、ECP 其他 DOC）與 R2 其他討論/整合文檔：只讀目錄清單，未細讀；沒有以檔名推斷內容。
- R6 目錄 inventory 71 檔 = 30 DOC + 7 P0 + 4 藍圖主檔 + 30 各 DOC 藍圖；本 report 只採用主文、SST 證據附錄與 SWOF 總藍圖的已引段落，其餘目錄／重複版本僅作盤點。

### 10.3 未讀／未決／待 Main 補證

| 項目 | 狀態 | 備註 |
|---|---|---|
| 原始 Reader / SourceFreeze / OwnerDecision（Q01–Q03） | UNBOUND / PENDING | SST 自列；不得以本報告代簽 |
| H01 Native-first r1、H02 原 PLP 19、H08 FDA Guide 原 physical location | SOURCE_GAP / HOLD | 缺失原 bytes；僅 H01/H02/H08 路由，不代表已解除 |
| FHS 五 Seam vs 七 root 的正式關係 | GAP | 需架構 Owner 對齊（CF-03） |
| SWOF 7-plane/8-port 與 AES/CKRS 全棧的最終對映 | INFERENCE / PROPOSED | 本報告 4.4–4.6、6.2 是提案；待 Main 決定後施工 |
| R6 是否真有獨立可執行 SWOF/FHS 代碼或 binary | NOT_OBSERVED_IN_LANE | 本 lane 未見；不以外網或 README 猜測 |
| 真實 SQS-THC/Fabric RepoContext、HEAD、tracked/ACL、currentness | UNBOUND | 需 Repo Owner 真讀回 |
| Windows/XQ/FDA build/lease/host | NOT_RUN | 無 Host attestation；不宣稱 HOST_PASS |
| R09/R00/R13/R16/R18/Receiver | UNBOUND / NOT_RECEIVED | 全金融/驗收權位仍由原 Owner 實體持有 |
| 8 ports same-sample ON/OFF parity、7 slots qualification | NOT_RUN / DESIGNED_NOT_BOUND | L6-C09、C19 |
| 工具 license/pin/CVE/installation（TECH54/43/24/62/257） | EVAL_ONLY/DEFER 或 UNBOUND | DOC-17；不得把清冊當已安裝 |
| 商業/法律/授權與 production release | NOT_AUTHORIZED | FIN_ORDER=DENY、live trading BLOCKED、production NOT_CLAIMED |

---

**Lane 結束聲明：** 本報告僅作 bounded research 與 Main 整合候選，不構成 PI/PD/ECP/TQAEP、SourceFreeze、R16/R18 Receiver ACK、Windows Host、Broker 或 production 證據；AES/CKRS 取代 SWOF/FHS 的具體 mapping 需由 Main 後續以真實 grant、adapter 實作及獨立驗證閉合。
