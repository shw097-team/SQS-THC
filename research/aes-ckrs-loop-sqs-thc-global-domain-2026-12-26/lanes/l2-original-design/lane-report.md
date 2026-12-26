# lane l2-original-design：SQS-THC 最初原始設計意圖、需求、痛點與能力域綜合報告

> 執行範圍：Phase 3「SQS-THC 全域產品、技術、功能、能力域及外部技術整合」之 lane `l2-original-design`。  
> 唯一工作樹：`research/_worktrees/wt-u2`；branch `phase3/l2-original-design`；HEAD `82d610f721cda6b138bfeec83235193406257e49`。  
> 本報告與 `claims.json` 只寫入 `research/aes-ckrs-loop-sqs-thc-global-domain-2026-12-26/lanes/l2-original-design/`；未修改 main worktree、來源檔或其他 lane。  
> 核心界限：R1/R2 是 **作者側設計、工程與意圖文件**。下文所稱「原始」指 G0 初始世代文件，不表示已實作、已驗證、production、live 或已 owner 簽核。

## §1 Scope、方法、實際深讀與抽樣清單、限制

### 1.1 授權來源與實際分母

本 lane 僅以 R1、R2 原文為證據主體，Phase 1/2 報告與 inventory 只用於導航、核對規模與查漏，不作為 claim 的替代證據。Inventory 顯示：

| Root | 實際檔案 | Bytes | Lines | CJK chars | Unique SHA-256 | Inventory 世代 |
|---|---:|---:|---:|---:|---:|---|
| `R1_SQS_THC` | 102 | 127,592,641 | 845,324 | 8,161,442 | 102 | 全數 `G0_INITIAL_ORIGIN` |
| `R2_DESIGN_INTENT` | 314 | 55,830,316 | 445,018 | 2,253,114 | 283 | 全數 `G0_INITIAL_ORIGIN` |

R1 的 102 檔全部是 `.md`。R2 實際檔案型態為 295 個 `.md`、6 個 `.txt`、8 個 `.sha256`、3 個 `.lnk`、2 個 `.json`；R2 有明顯的重複副本與同文不同掛載路徑（例如部分 SEM8／SEM³ 文件同時位於 `【1】TW-ICT_FSDT-Stack` 與 `【2】Spartoi`），因此 314 檔不等於 314 套獨立語義，unique SHA-256 為 283。報告所稱「全部 416 檔」指 R1 102 加 R2 314，而非只計 Markdown。

### 1.2 方法與證據紀律

1. **Catalog-first**：以 inventory 的 canonical locator、date、lines、headings 與 SHA 欄位建立完整子語料目錄；以程式重算各目錄檔數、日期分布、bytes、lines、CJK 與 unique SHA。
2. **先讀意圖憲章，再讀工程正文**：優先深讀 P0-CIP 的「主軸」「必須涵蓋的設計規劃、設計原意、用戶需求、痛點、目標、功能表現、目的、定位」、10Q 回答，再回讀 R1 SQS DOC-00～12、TW-ICT FSDT DOC-00/01/13/19、ECP DOC-00/01/12，及 R2 08-08／08-09 控制包。
3. **原文對話與 AI 綜合分離**：對 R2 discussion 檔抽取 `# you asked` 後的使用者訊息首段，區分 owner-original 要求與後續 ChatGPT／作者側建議；不以 AI 的總裁決冒充用戶原話。
4. **關鍵詞全量掃描**：對 R1/R2 全部 `.md` 做字串掃描，檢查 `Single Financial Writer`、`Single Financial Kernel`、`single-writer`、`Five Clocks`、`RADAR_ONLY`、`CFSES`、`SBL`、`PIPD`、`R02/R09/R00/R13/R16/R18` 等術語，並以原文 context 校正，不把跨世代同名代碼混用。
5. **短引與 locator 驗證**：`claims.json` 55 筆以程式逐筆驗證：(a) locator 以 `R1_SQS_THC/` 或 `R2_DESIGN_INTENT/` 開頭；(b) 檔案存在；(c) 行號在檔內；(d) 短引（正規化空白後）確實在標示行段。全部通過，無捏造路徑或引文。

### 1.3 實際深讀與抽樣清單

**實際直接開啟並作實質段落閱讀：61 檔（R1 20、R2 41）；另對全部 416 檔做 metadata／heading 導覽，對 397 個 `.md` 做全文關鍵詞掃描，程式抽取 77 個 conversation-like 檔案的使用者首段。** 長篇文檔採核心章節深讀與跨文交叉，不宣稱逐句讀完 127 萬行；超出直接閱讀的檔案只作為目錄、索引、關鍵詞或抽樣證據。

- **R1 直接閱讀（20）**：SQS 工程 DOC-00～12 共 13 冊；TW-ICT FSDT 技術 DOC-00、DOC-01、DOC-13、DOC-19；ECP DOC-00、DOC-01、DOC-12。另開啟 30 冊 FSDT 的 H1、ECP 另 16 冊的 H1、TW-ICT 技術包 vol-01～40 的 H1／前二 H2，以及 inventory 中全 102 檔 heading。
- **R2 P0-CIP 與意圖（6）**：SQS／TW P0-CIP 的「必須涵蓋…」、`本次設計原意的主軸…`、`整合校正10問_回答`（皆 2026-08-06-r1）。
- **R2 SQS 設計開發與收斂（8）**：`SQS-THC_藍圖_2026-08-01_r2`；`SQS-THC_討論-1`～`討論-5`；`SQS-THC_最終整合收斂藍圖_2026-08-02_r2`。（討論-4 僅核閱命名段落，其餘 7 檔有主題章節深讀。）
- **R2 legacy／ECP 討論（12）**：TISAQ `TISAQ_Spartoi重構升級_討論-2`；`Spartoi-AgentOS_藍圖_v2026-06-07-r2`；`HC-Spartoi-AgentOS_藍圖_r2`；`HC-Spartoi_討論-4`；`TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29`；`TW-ICT_RBWI_v3.0.0_r2_2026-07-30`；`Spartoi｜台股當沖隔日沖_RUNBOOK&WI_v2.0.0`；`TW-ICT_ECP_討論-1`、`-4`、`-6`；`SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1`；`SEM8_藍圖.md`。另 SEM8／SEM³ 藍圖筆記 1～9 的開頭判決段作定向抽樣。
- **R2 08-08 實作前開發文檔（4）**：`主體主軸核心角度_r2`、`必須涵蓋…r2`、`指定整合…r2`、`相關要求/驗收/標準/檢測/交付…r2`。
- **R2 08-09 RBWI/WP 控制包（11）**：`實作RBWI_WP_控制工件_方案_r1`、`目標功能_SPEC_開源工具SKILLS安裝測試_驗收檢測交付_r3`、Final PACK `README`、`MASTER_INDEX`、`AUTHORITY_LEDGER`、`harness/HITL_ACTION_TIER_MATRIX`、`harness/HARNESS_LOOP_MULTI_AGENT`、`registries/BROWNFIELD_MIGRATION_LEDGER`、`assurance/TT_CR_RISK_REGISTER`、`release/RELEASE_MANIFEST`、`assurance/EVIDENCE_READBACK`。

### 1.4 限制

- **作者側限制**：P0-CIP、TOC、SQS DOC-12、RBWI Final PACK 均自述是 author-side／static／local readback；本 lane 沒有獨立 NRTV、組織獨立審計或 runtime 證據。
- **未執行限制**：沒有讀取或操作 broker、XQ/XS live account、repo runtime；未執行任何交易、工具安裝、provider admission、Paper、Shadow 或 production gate。
- **來源內在限制**：R2 後段 08-06 的 10Q 回答仍有 open TT／CR／human ratification；R1 ECP 是 08-26/27 較晚的作者側整編，不能反推 08-04／08-09 文件已按 ECP 重作；不同 G0 文檔的 role code、縮寫與狀態敘述有碰撞。
- **無外部現況更新**：本 lane 不把 R1/R2 對 2026 工具版本、license、社群熱度的記述當成本日查核；所有工具陳述只表示原設計如何定位，不是已安裝或仍在維護的驗證。
- **規模限制**：TW-ICT 技術包 40 冊（65.58 MiB）僅作目錄／H1 抽樣與關鍵詞全掃，未逐冊作章節深讀；因此不能把 R1 第三、四群所有細節宣稱為已語義覆蓋。此缺口以 claim ceiling 明示。

### 1.5 證據等級、引用慣例與可重現性

本報告與 `claims.json` 的 `kind` 採三類：

- **FACT**：來源文檔有可逐字回指的陳述，表示「作者曾如此定義／要求／限制」，不自動表示該設計已実作或外部世界為真。例如「文件寫 P0 安全起點是 RADAR_ONLY」是 FACT；「系統已運轉 RADAR_ONLY」則不在可證範圍。
- **INFERENCE**：由多份原文交叉得出、但沒有單句逐字明說的綜合判斷，例如 G0 穩定 invariant 的排序、或 ECP 與 SQS 可能宜視為 product family 下之 control pack。此類在本文明確標示，不混入 `claims.json` 的 FACT 短引。
- **GAP**：原文自列尚未執行、尚未批准、缺 literal 詞彙、或本 lane 掃描無命中。例如 `runtime_status: NOT_RUN`、`Human Ratification PARTIAL_PENDING`、literal `Single Financial Writer`／`PIPD` 0 hits。

`claims.json` 的 `confidence: high` 只表示「citation 存在、行號正確、短引未改寫、原句足以支持該命題」；它不是對作者的工程正確性、商業可行性、法律合規或市場收益背書。所有 locator 係依檔案行號，行號以本回合讀取的 canonical UTF-8 文本為準；同一檔案若由其他工作樹另存或改行，應以原文短引重新定位。

在引用紀律上，本報告另採三條排除規則：第一，不把 inventory 的關鍵詞命中次數當作語義完整度分數，命中只作查漏與定位，正文仍須回到章節與 short quote；第二，不把對話中之 ChatGPT／作者側提議直接升成 owner 決策，只有 `# you asked` 下經使用者明示要求、確認或追問的內容才列 owner-original；第三，不把「後來文件出現過該名詞」反推較早版本已採用。凡需要跨日比較，均以各檔自述 effective date 與其內文自列 supersedes／patch basis 為主，避免用檔案 mtime 猜時代先後。

## §2 R1／R2 Subcorpus Catalog

### 2.1 R1：工程正文、技術正文、ECP 與大型技術文檔包

| 群組 | 檔數／bytes／日期 | 核心 Doc | 主題與用途 |
|---|---:|---|---|
| `【1】SQS-THC_工程開發文檔` | 13／7.35 MiB／2026-08-04 | DOC-00～DOC-12 | 產品憲章、Authority／SoD、FSDT＋RBWI、時間／資料／Ontology、Knowledge＋AgentOS、Typed Delivery／Hermes／Codex／Harness、Capability／工具生命週期、投資使命／ICT／因子、統計／ML／LLM、獨立驗證／Risk／Survival、Decision／XQ／Execution BoR、Maturity／Ops／Security、Evidence／Learning／AIKD／NRTV。 |
| `【2】TW-ICT_FSDT-Stack_專業技術文檔` | 30／20.62 MiB／2026-07-31 | DOC-00～DOC-29 | FSDT 金融 Contract Kernel 與域真相：產品身份、生存憲章、台灣法規／資料權利、Ontology、Typed Interfaces、PIT／Five Clocks、台股制度、宏觀 Regime、產業／事件證據、Universe、Bias／Scenario、ICT/SMC、Risk、RBWI、OMS/HITL、Trade Facts／BoR、Intent／Change、Research Runtime、量化／ML、Independent Validation、SRE、Knowledge、Replay、Learning、AIKD、Evidence／NRTV、TCA、工具選型與退出。 |
| `【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP` | 19／28.13 MiB／2026-08-26～27 | DOC-00～DOC-18 | 19 冊／29 Protected CH 的 `TradingExecutionControlPack`：ProductMode／Mission、Machine Schema、台灣規則／PIT、Context／Evidence／Universe、ICT Core／Setup、ScenarioTree／Hypothesis、Independent Risk／Human Authority、OrderIntent／Effect-bounded Execution、XQ/XS Adapter、Execution Facts／Reconciliation／BoR、Workflow／Runtime／Recovery、Roles-Skills-Prompt、Tool/Provider、Knowledge／Replay、Quant Research、Assurance、Trace/Migration、Release/Evolution。 |
| `【4】TW-ICT專業技術文檔包` | 40／65.58 MiB／2026-07-25～29 | `vol-01`～`vol-40` | 大型既有技術包合冊；H1 多為技術文檔包卷名，前段可見合冊資訊與原始文件索引。抽樣卷（如 vol-02、vol-33）包含借券／SBL eligibility、交易制度、方法／規則卡等；本 lane 只作索引抽樣，不主張完整讀完。 |

四群合計 102 檔。值得注意的是，R1 並非單一時間點：FSDT 技術正文是 07-31、SQS 工程正文是 08-04，而 ECP 是 08-26/27。故 R1 本身已包含同一 G0 世代內的「先建立 13 冊產品／工程正文」→「後整編 19 冊台股當沖 ECP」演進。

### 2.2 R2：意圖討論、SSOT、實作前與 RBWI 控制工件

| 群組／子群 | 檔數 | 日期分布（effective date） | 核心內容 |
|---|---:|---|---|
| `SSOT/P0-CIP` | 27 | 全 2026-08-06 | SQS／TW 的完整 P0-CIP-PACK 草案、總藍圖、全冊藍圖；「必須涵蓋…」意圖憲章、「本次設計原意主軸」、指定整合／角色設計、10Q 問答、相關要求／驗收／SPEC／LEDGER。 |
| `SSOT/實作前開發文檔` | 27 | 2026-07-29～08-09（主 08-06～08-08） | `SQS-THC_實作前開發文檔`、HG-KSEOS 實作前資料、SQS/TW 實作前開發文檔包（P0、G01 產品金融核心、G02 工程契約工具、G03 追溯驗收移交、r2 修補及兩份 Coding→Financial SPEC 鑑定）。 |
| `SSOT/實作RBWI` | 105 | 2026-03-04、07-28、08-04、08-08～09 | 08-09 RBWI/WP 控制工件 PACK 的草案／全冊藍圖／總藍圖／方案／總規格／工具安裝驗收；Final r2 control pack 的 18 DOC、registries、harness、install、release/readback、assurance、source locator、TT/CR register。 |
| `SSOT` 根 | 3 | 2026-07-29、07-30、08-01 | TW-ICT FSDT Stack 藍圖 r2、TW-ICT RBWI v3.0.0 r2、SQS-THC 藍圖 08-01 r2。 |
| `SQS-THC設計開發` | 73 | 2026-06-02～08-02；主 08-01～08-02 | `【1】SQS-THC`（6）：08-01 藍圖 r2、討論-1～5；`【2】SQS-THC整合收斂`（21）：08-02 對 Hermes／Spartoi v2／SP-TS、AQT／XQ／XS／Taleb、AI_AGENT_SPEC／HG-KSEOS／SDLC 的收斂藍圖／方案與交叉鑑定；`【3】(舊版)HC-Spartoi`（7）：07-30 藍圖與討論；`【4】(舊版)Spartoi-AgentOS`（39）：06-02～06-21 的藍圖、升級討論、TISAQ、SEM8／SEM³ 重構、7-child-PRW、SRU_OROCHI 補強。 |
| `TW-ICT_FSDT-Stack設計開發` | 64 | 2018-06-14、2025-10-31、2026-03～08（主 03-16／07-29～30） | `【1】TW-ICT_FSDT-Stack` 42 與 `【2】Spartoi` 22：TW-ICT FSDT 藍圖／RBWI／討論-1～8、舊版 Spartoi FSDT Stack／STSS 討論、SEM8／SEM³ 藍圖與 blueprints 筆記（多有重複副本）、`Spartoi-AgentOS_藍圖_v2026-06-07-r2`、總系統級／7-child PRW 總藍圖。 |
| `TW-ICT台股當沖隔日沖流程` | 8 | 2025-10-16～2026-07-30 | ICT 台股當沖流程 v1.7.0+、ICT 股票分析總表 v1.2.1、Spartoi P1 執行手冊 v2.1.0、`Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0`、TW-ICT RBWI v3.0.0、RUNBOOK/WI v3.0 重構升級藍圖與兩份對齊鑑定報告。 |
| `TW-ICT_ECP_討論&原意` | 7 | 2026-07-30、08-10、08-24（主 08-24） | ECP 討論-1～6：ICT/SMC 台股當沖 Agent System 定位、Authority／RBWI replacement／外部方法論、TW-ICT v3.0 上位知識架構、AI-to-AI 分析鏈、五套 Fullbook 融合、RBWI 重構升級為 ECP。 |

R2 共 314 檔。最重要的「意圖層」是 P0-CIP 的兩個意圖憲章與 10Q；「工程轉譯層」是 08-08 實作前包與 08-09 RBWI/WP PACK；「收斂歷史層」是 SQS 討論、整合收斂、HC-Spartoi、Spartoi-AgentOS、TW-ICT 原始流程與 ECP 討論。後者雖納入 G0，但多數是 donor／legacy／勘誤史料，不能全數平權當現行規範。

### 2.3 子語料之間的權威與派生關係

閱讀 R1／R2 時，不能把目錄順序當成權威順序。R1 的權重可整理如下：

1. **FSDT 技術正文 DOC-00～29** 是金融域 owner truth 的主體；它們提供 canonical objects、PIT／Five Clocks、台灣市場、資料權利、ICT／SMC、Risk、RBWI、OMS／HITL、Trade Facts、Validation、SRE、Knowledge、Replay、Learning、Evidence、TCA、Tool Exit 的長期責任面。ECP DOC-00 的「OTR-FSDT-00～29」表又逐冊重列其主題，使這 30 冊之於 ECP 的 donor owner 關係可以機器導航。〔`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L2701-L2730`〕
2. **SQS 工程 DOC-00～12** 是把產品、Authority、金融 Kernel、時間資料、知識 AgentOS、typed delivery、工具生命週期、研究、驗證、執行與 evidence 落成 36 個 protected H1 的產品工程正文。它們不是替代 FSDT 的金融方法書，而是把「誰在何時用哪個 owner object、以何種 gate／test／rollback 接起來」編譯成介面契約。
3. **ECP DOC-00～18** 是 R1 內部較晚的台股當沖 execution-control 整編。DOC-00 以 19 冊與 29 Primary CH 儲存 DocumentRecordV2 registry，並定義 GRP-00～09 路由與 20 個 R00–R19 role slots；DOC-01～18 再把 mission、schema、台灣制度、context/evidence、ICT setup、scenario、risk/human、execution、XQ adapter、BoR、workflow、roles、tools、knowledge、research、assurance、trace、release 分冊落地。〔`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L1812-L2205`, `#L2761-L2776`〕

R2 則呈現「討論→收斂→P0-CIP→實作前修正→施工控制」五段鏈：

1. **討論層**（SQS 討論-1～5、ECP 討論-1～6、HC-Spartoi 討論、TW-ICT 討論與 STSS／SEM8 筆記）保存 owner 的原始追問、AI 的回應、被拒絕的選項與更新後定義。此層最有價值的是 owner-original 與「何時發生勘誤」；缺點是含 AI 幻覺、過時工具評估、外部網頁與未被採納提議，必須經上層文件凝結。
2. **P0-CIP 意圖層**（08-06）是第一次大規模把「主軸、意圖、需求、痛點、目標、功能、目的、定位」格式化成可逐條驗收的 Product Intent / Requirement Constitution，並有 27 個 SQS MC / 15 個 FSDT COV 與角色族。它的优点是意圖保真與跨域完整，缺點是許多內容仍是「必須涵蓋（coverage）」而非已落成完整最終正文；文件自身也以 TT 承認獨立評測、runtime、Human Ratification 缺口。
3. **實作前修正層**（08-08）把 P0-CIP 的抽象主軸與工具選型重新編譯，對 OpenSpec／GStack／Matt Skills 的定位作全量勘誤，並把 36 個 PKG-L1、C1–C8、PORTABLE_MOUNT_PROFILE／GRP-00～09 變成 mandatory coverage gate。此層修正了「將外部工具平權視為 generic donor」的錯誤，兼顧 architecture contribution 與 tool admission 的雙軸分離。
4. **施工控制層**（08-09）將前幾層輸出為 Windows 本地 Hermes Manager＋Codex bounded worker＋HG-KSEOS base＋independent checker＋HumanGate 可消費的 RBWI/WP/control pack。它的重要性在於把 R01～R40 acceptance cards、WP00～15、CTL00～14、FSK01～16、18 DOC、36 PKG-L1、148 sections、24 SPEC、28 LEDGER、22 TST、22 DEL、67 ToolDecision、101 TW-v3 tools/217 workflows/41 techniques、1331 XQ script families、1366 occurrences 等分母固定，並以 local static／deterministic reacceptance 檢查無漏與無錯域。
5. **後期 ECP 層**（08-24 討論、08-26/27 文件）把 RBWI 的操作權收斂到單一 control plane，形成較適合台股當沖生產前的考慮基準。惟它仍是作者側靜態正文，且其 19 冊 role namespace 與 08-04 DOC-08 的 Rxx namespace 有碰撞，必須顯式標世代。

另需留意 inventory 中 R1 與 R2 同名主題、不同雜湊或多重副本：R1 是獨立副本（102 unique SHA），R2 則有 31 個非唯一重複（314 檔、283 unique SHA）。例如 SEM8／SEM³ 檔在 `TW-ICT_FSDT-Stack設計開發/【1】.../【3】SEM8／SEM³` 與 `.../【2】Spartoi/SEM8／SEM³` 間重複；`SQS-THC_藍圖_2026-08-01_r2` 同時出現在 `SSOT/` 與 `SQS-THC設計開發/【1】`。解讀語義時應以 unique 文件與版本為單位，不以重複份數充當獨立佐證或覆蓋率。這種重複也解釋了為何 R2 的 77 個「conversation-like」檔案中，有部分其實是正文在藍圖中的嵌入式 citation，而不是另一份獨立討論。

## §3 「最初原始」用戶意圖、設計原意、痛點、需求、定位與目標

### 3.1 Owner-original 與 AI／作者側綜合的區分

以下把有使用者原話或確認語句者列為 owner-original；AI 回應、作者側 blueprint、規格整理與設計裁決單獨列為 synthesis。兩者在本報告中都重要，但法律位階與證據性質不同。

**A. Owner-original／使用者確認（可直接回指使用者訊息）**

1. **「把 FSDT 當 Kernel，重構 HC-Spartoi 讓 Hermes 居中、Codex 主要執行」**：2026-08-01 00:10 使用者明定：「把『TW-ICT FSDT-Stack 專業技術文檔 DOC-00～DOC-29』作為KERNEL…以"HERMES AGNENT為中央、CODEX為主要執行"的『HC-Spartoi-AgentOS』…進一步對『Spartoi AgentOS』進行完整深度『重構、升級、修補、拓展、延伸』」。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md#L5-L10`〕
2. **「這是不是台股當沖金融 SPEC 版的 Cursor／GStack／Skills」與「不自己造輪子、避免過度工程化」**：2026-08-01 00:57 使用者問「多智能體『約束&循環工程』台股當沖金融SPEC驅動插件」，並要求「不自己造輪子、導入現有最新熱門方法論」「避免過度工程化」。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md#L5-L8`〕
3. **「可攜式 Pack／薄 Runtime」理解獲確認**：2026-08-01 09:45 使用者提出從「傳統軟體系統+子系統+pipeline」轉為可掛載於 HERMES、CODEX 的 Financial Contract Kernel、Prompt／Agent Skills／Role／workflow／MCP／multi-agent 契約 Pack；AI 回應修正為「宿主無關的金融契約核心＋可攜式智能體資產包＋薄型權威 Runtime＋外部工具 Adapter」。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md#L5-L18`〕
4. **命名由用戶確認**：使用者表示「用戶確認採用『Spartoi Quant Agent Engineering Stack』，並且對內簡稱『SQS』」，首發目標是預設搭載 TW-ICT_FSDT、HERMES、CODEX 且內稱 `SQS-THC`。此處 owner-original 是命名確認；「Codex-Executed 應精確成 Codex-Primary Worker」屬 AI 的命名修正。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md#L5-L8`〕
5. **「分析鏈全程 AI-to-AI，人類可讀只是最後按需轉譯」**：2026-08-24 使用者對「值得補人類可讀分析交付物」持反面態度：「過程完全不需要『人類可閱讀的分析交付物』，100%讓AI能輕易、清晰看懂就好…最後再教AI幫我轉譯」。AI 將其整理為 `Machine-native first；Human-readable on demand`，並把 `WeeklyMarketBrief`、`StockStoryCard`、`AnalysisBrief` 等降為 `ON_DEMAND_PRESENTATION / NON_CANONICAL / DERIVED / EPHEMERAL`。〔`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md#L5-L23`〕
6. **Legacy owner 原始限制**：2026-06-02 TISAQ 升級對話中，使用者給出 Q1–Q10；其中「初版完全禁止真實下單，只允許 paper/dry-run，但是paper/dry-run和真實下單的轉換必須可以一鍵完成」「先以『日』為階段性成功目標，再拓展到『週』、『月』」「先跑通當沖，再開始隔日沖」屬 legacy owner 原話。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md#L5-L17`〕
7. **使用者糾正 Codex 角色**：2026-07-30 使用者指出 Hermes 是預設多智能體協作入口、分析後再交給 Codex，質疑 Codex 是否仍只是「Slow Loop 工程施工引擎」；AI 修正為 Codex 是 Hermes 委派的通用執行引擎，只有 `Codex Engineering Profile` 才是 Slow Loop 工程施工引擎。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-4_修正後的 HG-Spartoi 定義.md#L5-L8`, `#L254-L277`〕

**B. AI／作者側 synthesis（高價值設計裁決，但不是 owner 直接簽字）**

1. **總主軸**：`SQS-THC-first／SQS-constrained` 的「權威守恆 × Typed Contract × 受限智能體執行 × 獨立驗證／Survival Veto × Execution Reconciliation × Evidence 回流」可逆閉環，由 AI／作者側從 10 卷、13 冊與 SQS 文件交叉分析得出，並非使用者逐字指定；文件自列 Claim Ceiling 只到作者側 readback。〔U2-C03；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md#L38-L46`〕
2. **FSDT 唯一下一主脊**：作者側把產品抽象成 `Intent→Financial SPEC→Risk Authorization→Order/Execution→Trade Facts→Evidence/Validation→LearningCandidate/ChangePackage/Rollback`，並列為唯一產品主生命週期。這是設計綜合，不是使用者原句。〔U2-C17；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md#L29-L37`〕
3. **CFSES 的金融化修正**：2026-08-08 作者側把 OpenSpec、GStack、Matt Pocock／Agent Skills 從「generic donors」改判為三類金融化工程基材，組成 `CFSES—Composite Financial-Spec Engineering Substrate`；同時強調它是 architecture concept／contract family，不是第二 runtime、第二 package manager 或第二 SPEC SSOT。〔U2-C09；`R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_主體主軸核心角度_r2_2026-08-08.md#L37-L37`〕
4. **ECP 對 RBWI 的取代裁決**：2026-08-24 作者側說「原本的 TW-ICT RBWI 不應再與 ECP 平行保有 operational execution authority」，ECP 把 RBWI 的有效 execution semantics 吸收成 vNext，維持 `One Execution Control Plane, Many Execution Capabilities`。這是作者側架構裁決，非 owner 實盤批准。〔`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md#L18-L24`〕
5. **完整交付與驗收政策**：`Reuse capability, not authority`、`Evidence before promotion`、`Fail-closed`、`Paper≠Shadow≠Live`、`Governance-First Failure` 防線與 `Human Ratification OPEN`，均屬作者側憲章／合成；不能說已由 owner 逐條批准。〔U2-C14、U2-C15、U2-C20；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L597-L609`, `#L705-L714`〕

### 3.2 產品定位與不是什麼

- **SQS-THC 定位**：SQS 是上位產品族／conformance authority；SQS-THC 是 TW-ICT FSDT Kernel＋Hermes-Centered Manager＋Codex-Primary Worker 的首發參考發行版，不是第二產品、通用聊天代理或工具集。R1 DOC-01 的正式公式把每個元件列在不同 slot；文件明定 `RADAR_ONLY`、broker 寫入關閉、HITL 強制、Live BLOCKED。〔U2-C01、U2-C02；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md#L61-L81`〕
- **2026-08-02 最終收斂定位**：`FSDT 是唯一金融 Kernel；Spartoi AgentOS 是唯一控制真相；Hermes 是預設 Manager；Codex 是受限主 Worker；外部成熟能力最大化復用，只自建不可外包的權威、權限、HumanGate、Receipt/Reconciliation、風險否決與薄 Binding。`〔U2-C07；`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md#L44-L44`〕
- **FSDT 產品定位**：`Evidence-governed, Financial-SPEC-driven, Taiwan-first, spec-to-trade-to-learning product system`；不是 ICT 指標包、Agent 平台、量化 notebook、工具清單或全自動交易 OS。〔U2-C16；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md#L162-L177`〕
- **ECP 定位**：台股當沖 `TradingExecutionControlPack`／TradingExecutionControlPack 的全冊控制平面；只以 machine-native contract 組織各 owner 能力成單一 operational control，不是第二 Financial/ICT/Taiwan/provider truth、第二 Total/Full-book、generic Agent OS、量化平台或 autonomous trading robot。〔U2-C36、U2-C37；`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L618-L624`〕
- **非目標清單**：通用 AgentOS、全自動交易平台、金融工程版 Cursor、工具拼裝包、文件百科、LLM 自評即 PASS；不安裝工具、不改 repo、不部署、不送單、不啟 broker write、不宣稱 Paper/Shadow/Live/production。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L65-L66`〕

### 3.3 JTBD 與使用者畫像

SQS P0-CIP 用 U-01～U-12 固定 12 類使用者：Human/Product Authority（使命、法位、優先級與 override 邊界）、Financial Contract Owner（ontology、contracts、clocks、errors、active pointers）、RBWI/Operator（T0/T1、事故、恢復、對帳）、Quant/Domain Researcher（PIT、可重現研究工件）、Independent Validator（frozen inputs、OOS、成本、容量、反證）、Portfolio Risk/Survival Owner（risk budget、limits、kill、ruin/unknown veto）、Data/Knowledge Engineer（lineage、rights、version、backup、RAG/context/provenance）、Agent/Harness Engineer（control state、roles、permissions、finite loops、handoff、replay）、Tool/Platform/Repo Engineer（qualification、adapter、Windows-first repo/CI/SBOM/release/exit）、SRE/Security/Release（觀察、事故、continuity、identity/rights/injection、promotion/rollback）、GPT B/OROCHI/Engineering Team（接收 field-level command pack 並回傳 evidence）、Target-only AI/LLM Reader（不回 raw vol 也能理解與 abstain）。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L522-L536`〕

此 JTBD 的共同核心是：**讓人在有限時間內安全操作，讓研究員可反證，讓風險／生存 owner 能否決，讓工程／工具可替換，讓 AI 可讀、可施工、可學而不取得 authority。**

### 3.4 痛點、需求與目標

**核心痛點（P0-CIP 跨域總表）**：P-01 產品與命名漂移；P-02 Owner ambiguity；P-03 Intent/Spec loss；P-04 語義與時間錯誤；P-05 資料與權利不可追；P-06 多智能體不可控；P-07 工具綁定與重造；P-08 研究自證與過擬合；P-09 風險與生存被補分；P-10 決策到執行斷裂；P-11 原型到營運捷徑；P-12 Evidence illusion；P-13 演進不可逆；P-14 AI 不可學化。另 TW P0-CIP 痛點更具體：ICT/SMC 重繪、術語混亂、主觀圖形不可重播；資料 look-ahead；台股制度誤套海外；盤中即興；unknown external effect 重送；Fill/Position/Cash 多版本；Agent/工具名稱被當權限與真值；RAG/Memory/KG 污染不可撤回。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L537-L553`；`…TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋…r1.md#L458-L476`〕

**需求主線**：

1. **意圖保真與可追蹤**：user quote→intent→child requirement→PRD/SRS→SDD/ADR→SPEC→TaskSpec→test→evidence→release→TT/CR/rollback；每跳需 trace_id/source locator/owner/revision/status/evidence，不以「已涵蓋」判 PASS。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L648-L704`〕
2. **權威守恆與分離**：唯一 accountable owner／SoD；HumanGate 不覆寫 rights/security/risk/ruin/reconcile veto；`Artifact`、`Body`、`Runtime`、`NRTV`、`Release` 狀態分開。〔U2-C20、U2-C40、U2-C42、U2-C49；同上與 FSDT DOC-01 `#L80-L87`〕
3. **不重造輪子但工具不奪權**：先定義 capability 與 frozen contract，再對 OpenSpec/GStack/Matt/OSS/MCP 作 `FIT/GAP/TT` qualification；工具只 translator/invoker/normalizer/receipt，具備 fallback、export、exit。〔U2-C09、U2-C14、U2-C55；P0-CIP `#L597-L609`〕
4. **本地優先、可施工**：Windows-first、single-user、single-repo、few-process；先 walking skeleton 與 deterministic fixtures，不先建 Kubernetes/Kafka/service mesh/常駐 agent swarm。〔`R2_DESIGN_INTENT/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_目標功能_SPEC_開源工具SKILLS安裝測試_驗收檢測交付_2026-08-09_r3.md#L53-L62`〕
5. **外部動作關閉**：P0 首發為 `RADAR_ONLY`／read-watch-manual；外部 XQ/XS 只是 terminal／data／script／simulation surface，UI success 不等於 ACK/Fill；所有 order 保留每筆 HITL 與 RiskAuthorization。〔U2-C02、U2-C41、U2-C48；`R2_DESIGN_INTENT/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md#L40-L49`〕
6. **證據先於 promotion、可逆學習**：候選只能成 `LearningCandidate/ChangePackage`，經 replay、independent validation、Paper、Shadow、consumer ACK、release gate 才能升格或 rollback；user original 的 AI-to-AI 需求亦要求人讀版本不得污染 machine interface。〔U2-C25、U2-C54；`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md#L57-L65`〕

**預期目標**：SQS P0-CIP 以 G-01～G-14 表示身份單一、權威守恆、意圖可追、金融可信、執行受限、研究可反證、生存優先、P0 快速落地、成熟工具復用、外部事實閉環、誠實成熟度、AI 可直接施工、可逆演進、NRTV 目標；TW P0-CIP 以 G-01～G-10 表示其他 AI 不回原卷可理解、需求可追、Fast Loop 有 gate/receipt、責任分離、PIT/rights、研究可重現與負面結果、學習可回滾、工具可替換、Incident 可止血對帳、release 誠實分級。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L554-L570`；`…TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋…r1.md#L482-L495`〕這些目標是**待驗收目標**，不是已驗證成果。

### 3.5 從原始需求到產品旅程的還原

把 owner 原話與後續設計綜合合併，可還原出產品想解決的三條實際工作旅程：

1. **台股當沖者的每週／每日 SAFE Fast Loop**：週末或盤前先看規則、資料權利、時機時鐘、台股制度、市場 Regime、產業與事件 evidence、候選股池、偏見、主線與反打劇本；盤中依結構、流動性、Delivery、PD Array／PriceObject、Setup 檢核與失效條件等待；一旦 Setup 合格也只進入風險授權，不直接下單；取得有時效的 RiskAuthorization 與 HumanApproval 後，才在外部終端手動操作；盤後以外部 ACK、成交、部位、現金與對帳重建事實，若 UNKNOWN 就停、查詢、對帳，不盲目重送。這條旅程直接對應 TW-ICT RUNBOOK／RBWI、SQS DOC-09～10 與 ECP DOC-06～10。
2. **量化／AI 研究者的反證 Slow Loop**：從投資使命、研究問題、可交易 universe、PIT 資料、baseline、feature／factor／模型／ICT predicate 到 walk-forward／OOS 回測，必須保留失敗試驗、反例、成本、容量、TCA、drift 與獨立驗證；任何亮眼結果只能形成 LearningCandidate 或 ChangePackage，經 Paper、Shadow、consumer ACK 才能有限期 promotion。這條旅程拒絕「作者自評／單一回測／LLM 自評即 promotion」。
3. **AI-to-AI 工程交付與知識蒸餾旅程**：上游研究或交易 Agent 消費的是 typed packets、canonical objects 與 references，而非層層重寫的人類報告；人類在最後有需要時，才由 Presentation／Translation Layer 把 canonical evidence 轉成可讀報表、摘要或故事卡。因此 R1／R2 的長篇文件，應理解為作者側 AIKD 蒸餾與施工契約，而不是 Operation Fast Loop 每一步都要再生一份人類文件。

### 3.6 Legacy owner 抱負與 G0 安全原意之間的張力

Legacy 討論（例如 TISAQ 2026-06 的 Q3–Q7）同時包含兩個看似方向相反的用戶期望：一是最終要達到「可實盤獲利」的日／週／月三階段成功樣本，並希望 paper/dry-run 與真實下單之間可以一鍵完成；二是初版完全禁止真實下單、先跑通當沖且未達月級門檻前不得開通 sell-first／融券／借券／槓桿。後來的 G0 設計並沒有否認 owner 的長期抱負，但把「成功目標」降為研究／資格／記錄問題，把「一鍵切換」降為必須經 RiskAuthorization、HITL、External Fact、Reconciliation、獨立 Paper／Shadow 與 Release Authority 才能改變的 execution mode，而不是 UI 按鈕或旁路。2026-08-01～08-27 所有現行句法均固定 `broker_write_enabled=false`、`Live BLOCKED`。因此後續全域整合應把 legacy 抱負列為 **product aspiration / migration history**，而非已授權 capability 或已達成 KPI；更不能因 legacy 說「可獲利」就在 G0 規格加入 live。

另外，owner 明確希望「第一版不重造輪子、快速可用」；後期作者側文件雖保留這個方向，但加上「capability not authority」「qualification before adoption」「exit plan」三層防線。兩者並非互相矛盾，而是把「快速」從「直接拿熱門工具當核心」修正為「先定薄契約、再做適配、pilot 後才 enable」。這也是 08-08 的 CFSES 修正、08-09 的 ToolDecision/Registry 與 RBWI Final PACK 的核心產品意義。

### 3.7 被拒絕的誤讀與非目標（防止意圖漂移）

G0 文件之所以反覆列「不可接受解讀」，是因為原意很容易被工程捷徑偷換。綜合 SQS／TW P0-CIP 與 ECP DOC-00：

- **不是「更大更全的 Agent 平台」**：多 Agent 數目、模型數量、Workflow 複雜度不是成熟度；單 Agent baseline 可以先用，多 Agent 只在有客觀 admission、獨立工作流與 bounded fan-out 證據時引入。文件明禁「多 Agent 越多越好」「永久 swarm」「agent majority vote 取代風險權威」。
- **不是「文件或 Schema 完成即系統可用」**：表單、目錄、章數、行數、hash、checksum、manifest、CI 綠燈、單一 LLM 自評或 readback 都只證明 artifact 或局部工程檢查，不是 runtime、broker parity、Paper／Shadow／NRTV 或 production。
- **不是「工具中心化」**：OpenSpec、GStack、Matt Skills、LangGraph、Temporal、Hermes、Codex、XQ、XS、Qlib、RD-Agent、MCP、vector DB、GraphRAG 或任何模型都不能自行成為產品主體；它們被允許的是 capability、procedure、adapter、projection、validator 或在 gate 下的 runtime profile。工具受歡迎、版本新、UI 漂亮或回測數字好，都不能替代 qualification 與 owner truth。
- **不是「人類批准可為所欲為」**：HumanGate 是合法性程序之一，不是最高萬能鍵；Human approval 只能在其被授權 scope、expiry 與 effect ceiling 內作用，不能覆寫 rights、security、risk、ruin、reconciliation、release 或 regulatory veto；也不能把黑箱模型輸出或未驗證工具後果人工簽成真。
- **不是「量化研究／ICT 自動變成可下單 alpha」**：研究、技術分析、setup、分數、Sharpe、勝率、模型信心、agent 討論或策略雷達命中，只到 candidate／hypothesis／evidence 層；除非經 PIT/OOS、成本、容量、TCA、stress、反證、獨立驗證、RiskAuthorization 與 Survival guard，不得進入 decision/execution。反過來，規避 loss 的績效／盈利也不能替流程或權利違規洗白。
- **不是「回測、Paper、Shadow、Live 可以跳級或一鍵切換」**：legacy owner 曾希望有一天 paper 與真單能一鍵切換，但 G0 全數把它理解為必須有新的模式、Authorities、evidence 與 gate 的 execution mode，而非 UI 開關；現行 G0 更固定 broker write false、Live blocked，不核准任何真實下單。
- **不是「人類可讀報告是每階段必要中樞」**：owner 2026-08-24 已直接否定此點；typed canonical objects、references、evidence-backed packets 才是機器對機器中間交付物，人讀稿是渲染輸出或離線 AIKD。
- **不是「舊系統全部丟掉或全部復活」**：正確做法是保留 donor 的成熟能力、案例與防錯，但移除其 owner/product/runtime 地位；即「能力可以移民，權威不能移民」。舊 chatback 式討論、AI 幻想、2024–2025 熱度與未核實網頁，也不能直接當 G0 規範。

上述拒絕解讀亦可作為後續 global taxonomy 的 negative tests：若某張能力表把工具、模型、UI、角色或文件狀態排到 owner truth 或 runtime 證明的欄位，即屬 Spec Flattening／Claim Inflation／Governance-First Failure，而非完整度的表現。

### 3.8 「需求」與「功能表現」的判定標準

P0-CIP 特意把七類內容分開：設計規劃談分層、施工順序、owner、interfaces、artifacts、Gate、rollback；設計原意談為何如此、保留什麼與拒絕什麼；用戶需求談誰在何種情境要什麼結果與限制；痛點談現行失效、浪費、風險與語義斷裂；目標談可觀察的結果與驗收狀態；功能表現談正／負／邊界路徑的可測行為；目的與定位談該能力在 owner map 中的角色及不是什麼。文件明訂：把用戶需求退化成「功能清單」、把痛點退化成「效率不佳」、把目標退化成「更好更智能」、把功能表現退化成「只有模組名稱」、把定位退化成「行銷口號或工具同義詞」，均不合格。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L86-L95`〕

因此本報告不使用「具備 X 功能」這種無人稱、無輸入輸出、無失敗路徑的句子；即使寫「有 RiskAuthorization 功能」，亦必須追到 owner、有效 scope、budget、TTL、hard gate、negative path、evidence 與 consumer ACK。這也是後續檢驗其他 lane 是否過度壓平的最好尺規：每個 capability row 若無法回答「誰用它、在何時、吃什麼 typed input、吐什麼 output、失敗時 abstain 或 rollback 到哪裡」，就還不是可施工需求。

## §4 原始產品、技術、功能與能力域

### 4.1 十二個互不吞併的能力域

| 域 | 定位／功能 | Canonical Objects／角色 | 關鍵不變量／邊界 |
|---|---|---|---|
| 1. Product／Authority／Control Plane | 固定 SQS／SQS-THC／ECP 身份、OwnerMap、Phase/Gate、route-back、claim ceiling；提供閱讀契約與唯一 active pointer。 | ProductConstitution、ReferenceDistributionManifest、OwnerMap、ActiveContractPointer、StatusVector、ClaimCeiling、ActiveOperationalControlRef、NonGoalRegister。 | 一產品/一主控制；`COUNT(ACTIVE_OPERATIONAL_CONTROL)==1`；dual-read 允許、dual-dispatch 禁止；status 只能降不能由 hash/CI 抬升。〔U2-C01、U2-C36〕 |
| 2. FSDT Financial Contract Kernel | 金融語義與「什麼在金融上正確」的唯一 Kernel；typed objects、units、state、clock、error、typed handoff、KernelSwap。 | FinancialSpec、ClockVector、ContractEnvelope、TermRegistry、Ontology、Canonical Objects、ErrorAlgebra、KernelCapabilityProfile、RiskAuthorization、OrderIntent、ExecutionEvent。 | FSDT 語義不得由 Host/Agent/Tool/UI/vendor schema 反向定義；所有數值有 currency/unit/tick/lot；未知/衝突/缺 schema fail closed。〔`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md#L181-L198`；U2-C41〕 |
| 3. Time／PIT／Five Clocks／Market／Rights | 確保決策時可知、資料版本、revision、rights、retention、effective-date、台灣制度與市場微結構可重播。 | ClockVector、DatasetManifest/DatasetVersion、RevisionLineage、RightsRecord、ConsumerACK、RuleSnapshot、VenueProfile、MarketEvent、EligibilityDecision、FieldContract。 | canonical Five Clocks 是 event/published/available/observed/decision 的金融版本；其他時間只能 extension；rights 未知/retention 不足/rule stale/look-ahead 必須 quarantine/reject；revision 不覆寫歷史而產生新版本並傳播 invalidation。〔`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md#L99-L156`；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md#L65-L72`〕 |
| 4. Context／Evidence／Universe／Candidate／ICT-SMC／Scenario | 從宏觀、產業、公司、籌碼、事件、廣度、流動性到 candidate／bias／scenario／setup 的可反證鏈。 | RegimeContext、EvidenceStack、CounterEvidence、UniverseSnapshot、CandidateSet、BiasHypothesis、ScenarioTree、TradeHypothesis、Trigger、Invalidation、StructureMap、LiquidityMap、PriceObject、SetupQualification、PortfolioSpec/RiskDecision。 | Context 先於 technique；ICT 是 technical core，SMC 僅 auxiliary formalization；台灣在地化不得改寫 ICT canonical semantics；SetupQualification 不等於 RiskAuthorization；未知/陳舊/術語衝突必須 abstain/route-back。〔`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md#L224-L246`；U2-C18〕 |
| 5. RBWI／Fast Loop／T0-T1／HITL | 編譯「人與受限 AI 何時做什麼」：週/日 preflight、JobCards、T0 當沖與 T1 隔夜、cutoff、盤中停止、盤後 archive、incident/recovery、人工終端。 | RBWI Pack、PhaseGraph、TaskGraph、TaskProcedure、DailyRunExecutionPackage、JobCard/TaskSpec、HumanApproval、ApprovalRecord、ReconciliationRecord、SF-00～17。 | 盤中不得修改已核准 Method/Risk/Tool；所有批准具 scope、expiry、revocation；Kill→Contain→freeze→reconcile→recovery 不可跳步；signal≠order、approval≠submit；外部 order 每人 HITL。〔U2-C25、U2-C34、U2-C35；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md#L195-L215`〕 |
| 6. Independent Validation／Portfolio Risk／Survival | 三層阻斷：獨立驗證候選、組合風險授權/限額/sizing/cost/capacity/TCA、Taleb survival hard veto；Kill/Degrade/Recovery。 | ValidationReport/Decision、RiskAuthorization、RiskBudget、PortfolioSpec、SizingEnvelope、CostModel、CapacityReport、RuinDecision、UnknownRecord、FragilityMap、ReversibleAction、VetoReceipt、KillPlan、RecoveryReceipt。 | Maker≠Validator、Constructor≠Risk Owner、Risk Owner≠Human Approver、Maker≠Survival Veto；三層 budget 是硬上限、stress override 只收緊；未核准 live monetary limits=0；ruin/unknown/irreversibility 不能被平均分或高收益補償；validation 未過不得進 risk/execution。〔U2-C40、U2-C41、U2-C42、U2-C47〕 |
| 7. Decision Compiler／Execution／BoR／Reconciliation | 把已驗證且風險授權的候選翻成 Selection/Watch/ManualHandoff，再接外部 broker/clearing facts、pure reducer、position/cash/PnL projection、reconciliation/incident。 | CandidateEligibility、SelectionDecision、TranslationSpec、TranslationLossReport、DecisionArtifact、WatchArtifact、HumanGateRequest、ManualHandoff、OrderIntent、ExecutionPlan、SubmitAttempt、BrokerAck、Fill、Position、Cash、ExecutionEvent、BookOfRecord、ReconciliationDecision。 | `DecisionArtifact≠HumanApproval≠ManualHandoff`；`OrderIntent≠SubmitAttempt≠BrokerAck≠ExecutionEvent≠Fill`；`External Fact≠Derived Projection≠ReconciliationDecision`；unknown effect 一律 HOLD/query-before-retry，不得 blind retry；UI/log 不作 execution truth。〔U2-C48；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md#L65-L72`〕 |
| 8. Research／Backtest／Independent Validation／Paper／Shadow | 研究生命週期：ResearchQuestion→preregistration→frozen dataset→feature/factor/model→backtest/OOS/walk-forward→cost/capacity/TCA→independent validation→Paper/Shadow→promotion/rollback。 | ResearchCharter、ExperimentSpec/Run、FrozenDataset、SplitPlan、FactorSpec、ModelCard、BacktestProfile、TCA/CapacityReport、ValidationPacket、LearningCandidate、ChangePackage、PromotionDecision、RollbackPlan。 | 先 baseline 再複雜模型；time split、PIT、OOS；不可用 in-sample 成功、單一 Sharpe 或 LLM 自評 promotion；回測勝利不能洗白違規，單日虧損不能自動否定流程；Paper/Shadow/Live 狀態分離，Paper 不連 broker write，Shadow no-submit 並需 negative probe。〔U2-C25、U2-C47、U2-C50；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md#L125-L134`〕 |
| 9. Knowledge／RAG／Memory／Replay／AIKD／NRTV | 把來源、claim、capsule、approved prose、index、memory、KG、context、replay、journal、人因學習與 target-only 評測治理成可撤回投影。 | SourceProvenance、ClaimSourceMap、SourceCapsule、ChunkAnchor、KnowledgeRelease、MemoryCandidate、RetrievalResult、GroundingBundle、ContextBundle、ReplayPacket、Journal、TrainingPack、EvidenceEnvelope、NRTVPlan/Result。 | approved prose/contract 才是 Knowledge SSOT；index/memory/KG/checkpoint/UI/model output 是 derived projection；anchor-first、citation、abstention、freshness/rights/revocation 傳播；RAG/memory 不得改 canonical truth；盈利不能洗白流程違規。〔U2-C43；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md#L78-L78`〕 |
| 10. AgentOS／Harness／Roles／Skills／Prompts | 單一 control truth：admission、RunState、Task/Run/Attempt、Permission、Gate、Lease、Idempotency、Receipt、Incident、Recovery；Hermes 規劃，Codex 受限施工。 | EventJournal、RunState、Gate、Permission、WorkOrder、TaskSpec、WorkerResult、Receipt、IncidentRecord、RecoveryReport、RoleSkillPromptBindingLedger、SkillContract、PromptContract、ExpertLens。 | authoritative EventJournal＋deterministic StatusReducer 是唯一 control truth；Hermes/Codex 不取得 Financial/Risk/Release authority；同模型角色切換只是模擬，不能建立組織獨立；20 個 R00–R19 是責任 slot 不是 20 個常駐 agent；Maker≠Checker≠Approver≠Veto。〔U2-C38～C40、U2-C44；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md#L69-L73`〕 |
| 11. CFSES／Tools／Provider／Repository Delivery | 用 capability-first、stable ports 接 OpenSpec-derived Financial Change/SPEC、GStack-derived MARCA/review/QA、Matt/Agent-Skills-derived Financial Skill；提供 ToolDecision/Registry、repo/CI/SBOM、Windows-first 施工與退出。 | CapabilityManifest、ProviderBinding、ToolDecisionCard、QualificationReceipt、ExitPlan、Portfolio Conformance Profile、AGENTS.md projection、RepoContext、TaskSpec、ChangePackage、Manifest/SBOM/Checksum/Readback、RollbackPlan。 | Architecture contribution 不等於 tool admission truth；工具是 supplier，不是 owner；qualified exact pin/license/security/Windows/pilot/parity/exit 才算可啟用；`DESIGN_DEFAULT≠HOST_CONFIGURED≠INSTALLED≠ADMITTED≠ENABLED≠ACTIVE`；不得 clone 第二 package manager/runtime。〔U2-C09、U2-C11、U2-C14、U2-C23、U2-C24〕 |
| 12. Reporting／Operator Surface／UI | 把 canonical packets 投影成 operator cockpit、watch/radar、Release/Evidence report、最終人讀答案與 training/演練材料；XQ/XS 是 read-watch/manual terminal。 | OperatorCockpit projection、WatchArtifact、Dashboard/Report projection、HumanTranslation output、XQ FieldContract/observation、Receipt/Manifest/Readback。 | 分析鏈全程可 AI-to-AI；人類可讀僅 on-demand presentation，不是 SSOT 或流程必要輸入；Cockpit/UI/log/dashboard 是 truth projection，不是 truth；UI success 不等於 broker ACK/Fill，不自動送單。〔U2-C53、U2-C54；`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md#L5-L23`〕 |

### 4.2 跨域關鍵 invariants 與易混淆點

1. **Single Financial Writer**：R1／R2 全文沒有字面 `Single Financial Writer` 或 `Financial Writer`（掃描結果 0）；可證的原文是「FSDT 是唯一金融 Kernel」，以及 FSDT DOC-19 對共享 object「必須指定 single writer」。因此本研究的準確表述應為：**金融語義的單一 Kernel 所有權（FSDT）＋每個 canonical object 的單一招標 writer＋AgentOS 單一 control EventJournal＋外部交易事實回到授權 BoR**；不能把「Single Financial Writer」說成 R1/R2 逐字原文，更不能把它擴張為單一服務同時寫所有資料。〔U2-C44、U2-C45、U2-C46〕
2. **R02／R09／R00／R13／R16／R18 是角色，不是 repo 控制編號**：在較晚 ECP DOC-00 的 20 responsibility slots 中，R00=Human Trading Authority、R02=Rule/Data Steward、R09=Independent Risk Officer（RiskAuthorization/Veto）、R13=Reconciliation Agent、R16=Independent Validator、R18=Release/Promotion Owner；SoD 明列 `R10≠R00`、`R15≠R16`、`R17≠R16`、`R18≠Maker`。〔U2-C38～C40；`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L2783-L2810`〕但在 08-04 SQS 工程 DOC-08，R09 是 Conflict Analyst、R13 是 Status/Claim Reducer、R16 是 SFKC/Thin-Core Architect、R18 是 Canonical Object Architect。〔U2-C51、U2-C52；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md#L2242-L2251`〕**同一 G0 有兩套 Rxx 命名空間，不能混讀；若要把它們當主 repo 的「R02/R09…風控規則」使用，則是超出 R1/R2 的額外映射，必須另立 CR。**
3. **HITL／fail-closed**：HITL 不是万能批准，而是有 subject/hash/scope/data_class/approver/expiry/nonce/rollback 的有限 token；`A token never inherits across action rows`；HumanApproval 只可批准被授權 effects，不可覆寫 risk/security/rights/reconcile/ruin veto。任何缺 owner、schema、clock、rights、permission、evidence、ACK、rollback 或以 UNKNOWN 冒充成功，一律 HOLD/ABSTAIN/BLOCK/QUARANTINE/TEMP_CLOSED，不得 silent coercion。〔`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HITL_ACTION_TIER_MATRIX.md#L5-L33`；U2-C15、U2-C20、U2-C47〕
4. **Owner Truth Matrix**：Product/Identity=Human/Product Authority；金融語義=FDT；RBWI 程序=RBWI Owner；control state=AgentOS；研究方法/模型=Method/Model Owner；validation=Independent Validator；portfolio limits/authorization=Independent Risk；ruin/unknown/irreversibility veto=Survival Owner；XQ projection=XQ Adapter；外部 facts=Authorized External BoR；reconciliation=FSDT Reconciliation Owner；release=Release Gatekeeper；Production/Live=Independent Human Release Authority。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L648-L664`〕
5. **Maturity 是副作用預算**：RADAR 只讀取/分析/候選；PAPER 固定資料重播且禁 broker write；SHADOW no-submit、negative probe、無未授權副作用且需 reconciliation；LIVE 需外部 LiveAuthority、hard gates 與可執行 rollback。即便 Paper/Shadow 指標漂亮，只要 rights/incident/tool expiry/reconciliation unknown，ClaimCeiling 仍降回 SHADOW/PAPER/RADAR/BLOCKED。〔U2-C50；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-11_2026-08-04_r2.md#L143-L151`〕

### 4.3 四個 Truth／Evidence Plane 與跨域封包流

08-09 RBWI 施工方案將整體雛形畫成四個平面，這是理解所有能力域關係的關鍵：

1. **Financial Truth Plane**：由 TW-ICT FSDT持有，輸出 FinancialSpec、SetupQualification、RiskAuthorization、OrderIntent、Execution normalization、Evidence linkage、Change specs。它決定「金融上什麼才合法」。
2. **Control Truth Plane**：由 Thin Spartoi-AgentOS 在 HG-KSEOS 中持有，控制 task state、gate、permission、checkpoint、idempotency、route-out、incident；它只回答「現在允許哪個受控狀態／下一步」，不改金融 ontology。
3. **Host／Worker 與施工基材**：Hermes Manager 作 planning／decomposition／routing／reduction／handoff；Codex bounded worker 只在 RepoContext、TaskSpec、allowed paths 與 tests 內建置；CFSES stable ports（OpenSpec、gstack/MARCA、Agent Skills、MCP、XQ/XS、Quant）只做 `translate→invoke→normalize→receipt`。
4. **Execution Fact／Evidence Plane**：外部 XQ／broker facts 才形成 ExecutionEvent／BoR／Reconciliation；獨立 tests／NRTV／security 才形成 EvidenceEnvelope。此平面不能由前一平面的 Prompt、模型信心或 UI 狀態推造。〔`R2_DESIGN_INTENT/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md#L110-L141`〕

將四個平面接起來的最小封包流可描述為：`Intent/MissionRequest → RequirementIntentContract → FinancialSpec/Clock/Rule/Rights → ContextPacket/EvidenceStack → Universe/CandidateSet → Bias/Scenario/TradeHypothesis → SetupQualification → RiskAuthorization → Decision Compiler/WatchArtifact → HumanApproval → Manual/External Submission → Broker/Clearing Facts → ExecutionEvent/BoR → Pure Reducer/Reconciliation → EvidenceEnvelope → Validation/NRTV → LearningCandidate/ChangePackage → Paper/Shadow → Promotion/Rollback`。每一步都是「typed input + owner + gate + expiry + consumer ACK + failure/route-back」；缺任一欄只能 HOLD／ABSTAIN／TEMP_CLOSED_WITH_TT，不得用下一階的結果倒推上一階 truth。這正是 P0-CIP 十二階段 typed closed loop 的實際閱讀方式：S0 Authority、S1 Intent、S2 PRD/SRS、S3 Financial/Operational contract、S4 Architecture/Task、S5 Context/Role/Permission、S6 bounded agent work、S7 research/validation、S8 risk/survival、S9 decision/HITL、S10 external facts/reconciliation、S11 qualification/learning。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md#L366-L381`〕

### 4.4 權責分離：Owner、Maker、Checker、Veto、Approver、Consumer

P0-CIP 的 Owner Truth Matrix 把「哪個 domain 的事實」與「誰可宣告完成」拆開：

- 產品使命、identity、非目標與最終 human accountability，屬於 Human／Product Authority；金融 ontology、typed contract、clocks、errors、risk semantics 屬於 FSDT Owner；人工程序、JobCards、incident/recovery 步驟屬於 RBWI Owner；control state、gate、permission、receipt、active pointer 屬於 AgentOS Owner。
- 研究方法與模型工件屬 Method／Model Owner；驗證裁決屬 Independent Validation Owner；portfolio limits 與 capital authorization 屬 Independent Risk Owner；ruin、unknown、irreversibility veto 屬 Survival Owner；XQ 只擁有 projection adapter；外部成交、部位、現金等 facts 屬 Authorized External BoR；對帳裁決屬 FSDT Reconciliation Owner；release 狀態與 live/production 則屬 Release Gatekeeper／Independent Human Release Authority。〔`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L649-L664`〕
- Maker、Checker、Approver、Veto 與 Consumer 不能以「共同負責」合併。Makers 可以提出 candidate、draft、evidence packet；Independent Checker 以 frozen subject 重跑與反證；Veto 只處理其 constitutional scope；Approver 只在該 scope 與 expiry 以內批准，不得覆寫他人 veto；Consumer 必須核對 schema／owner／version／clock／permission 後回 ACK/NACK，NACK 帶 reason code 與 route-back，timeout 不得等於同意。

這套責任鏈使「多 Agent」降為可選的執行拓撲，而非新的 authority 來源。一個角色可以跨文件出現、甚至同一 LLM session 模擬不同責任，但文件明言 `SIMULATED_ROLE_SEPARATION` 不能宣稱組織獨立；真正的 independence 要求 fresh context、不同 subject 的 maker/checker、沒有原卷接觸的 NRTV、必要的外部檢查與 human authority。這也是為何 Final PACK 有 98 個 logical responsibility slots，卻同時強調「98 roles are logical responsibility partitions, not claims of 98 independently operating agents」。

### 4.5 Reporting、UI、Knowledge 與 AIKD 的邊界

本語料對「報告」有兩層不同用法，需明確分開：

1. **Pipeline 中的報告／UI／Dashboard**：例如 XQ watch、Operator Cockpit、CandidatePoolView、WeeklyMarketBrief、StockStoryCard、daily report。這些是 projection／presentation，可以由 canonical objects 重建，不能作為下游必需輸入、SSOT、validation target 或 release denominator。使用者對 AI-to-AI 的明確要求，更把中間人讀報告降低為 `ON_DEMAND_PRESENTATION / DERIVED / EPHEMERAL`。
2. **AIKD／工程正文報告**：R1／R2 這些數十冊長文本身是另一種 artifact——把來源、claims、cases、anti-cases、interfaces、tests 蒸餾成可供人或後續 AI 學習、施工、驗收的專業正文。它必須保留 motivation、mechanism、SOP、negative fixtures、risk 與 claim ceiling，不能只留目錄、表格、hash 或索引；其目的在「使 AI 不回原卷也能正確理解與 abstain」，而不是在盤中取代 machine packets。

因此建議全域報告把 Knowledge／Reporting 拆成三個子物件：`Canonical Evidence/Contract`（不可投影污染）、`Operational Projection`（watch/UI/cockpit，可重建、可過期、不可執行事實）、`AIKD / Human Translation`（學習與人讀輸出，非 runtime input）。如此才能同時尊重使用者「AI-to-AI」的硬要求與作者保存可讀工程文獻的努力。

### 4.6 各域的交付護欄與最低可驗收工件

為避免把功能名稱直接當「已具備功能」，以下羅列各域在原設計中應交出的最低工件與必要 negative path：

1. **Product／Authority 域**：ProductConstitution、AuthorityContext、OwnerMap、ReferenceDistributionManifest、NonGoalRegister、GateRegistry、ClaimCeiling、ConsumerACK、RollbackPointer；negative 是第二產品身份、雙 owner、alias 佔位、工具名稱重寫 mission。驗收不是看有無名詞，而是能否對同一 artifact 追溯到單一 accountable owner 與 current active pointer。
2. **FSDT／Ontology 域**：CanonicalTerm、AliasRecord、SemanticVersion、ContractEnvelope、ClockVector、ErrorAlgebra、Canonical Object Catalog、schema 與 round-trip fixtures；negative 是 vendor schema、UI 欄位或 pipeline 變數反向成為 canonical semantic、currency/tick/lot 缺失、unknown 被靜默當 false。
3. **Time／Data／Rights 域**：OfficialRuleSnapshot、VenueProfile、MarketDataSnapshot、DatasetVersion、RevisionLineage、RightsRecord、RetentionSchedule、DataQualityReport、ConsumerInvalidationGraph；negative 是 future／look-ahead、修訂覆寫、rights 不明、effective-date 錯置、revision 未傳播、以收盤後公告當盤中可知。
4. **Context／Evidence／ICT 域**：RegimeContext、EvidenceItem／CounterEvidence、UniverseSnapshot、CandidateSet、BiasHypothesis、ScenarioTree、TradeHypothesis、PriceObject、StructureMap／LiquidityMap、SetupQualification、Invalidation／Expiry；negative 是 OHLCV 圖形主張 order flow、pivot repaint、BOS/MSS 混名、單根大 K 當 delivery、缺 competing DOL、把 setup 當 risk authorization。
5. **RBWI／Operator 域**：OperationsCalendar、Weekly／Daily Package、SF-00～17 JobCards、PhaseGraph、TaskSpec、Checklist、Cutoff indicator、HumanApproval、ManualHandoff、DailyArchive；negative 是盤中改 Method/Risk、跳過 T1 overnight gate、人工批准無 expiry、timeout-as-success、只寫「交給 Operator」而無 receiver／evidence。
6. **Risk／Survival 域**：RiskPolicy、RiskBudget（account/strategy/trade）、Reservation、SizingDecision、Stress／Scenario library、Cost／Capacity／TCA report、RiskAuthorization、Limit／Kill／Degrade／Recovery／Requalification、VetoReceipt；negative 是 setup/model/optimizer/agent vote 越權、budget reservation 超額、best-score 覆寫 hard cap、unknown exposure 當零、Kill 後未對帳即恢復。
7. **Execution／Reconciliation 域**：OrderIntent、ExecutionPlan、ApprovalToken、SubmitAttempt、ACK、ExecutionEvent、Fill、Position、Cash、BoR、Pure Reducer、ReconciliationDecision、MismatchIncident、RecoveryReceipt；negative 是 DecisionArtifact 當 submit、ACK 當 fill、UI 當 broker truth、UNKNOWN 後 blind retry、人工修改歷史 fill、缺 external source 自行補值。
8. **Research／Validation／Maturity 域**：ResearchQuestion／Charter、Preregistration、FrozenDataset、SplitPlan、ExperimentRun、ModelCard、ReplayReport、ValidationDecision、LearningCandidate、ChangePackage、PaperRunSpec、ShadowReport、Promotion／Demotion／Rollback；negative 是 in-sample 調參後當 OOS、成本容量忽略、LLM 自評、Paper 直接升 Live、Shadow 無 negative-submit probe、無 rollback target。
9. **Knowledge／AIKD／NRTV 域**：SourceCapsule、AnchorMap、ApprovedProse、Chunks／Index／Graph projection、GroundingBundle、ContextPacket、ReplayPacket、Journal、EvidenceEnvelope、BodyClosureResult、NRTVCase；negative 是 raw stuffing、broad locator、citation 無 span、source withdrawal 未失效、memory 未經 promotion 就當 truth、NRTV evaluator 回看原卷仍判 PASS。

各域的工件在 global capability matrix 上宜成對呈現「positive capability」與「negative oracle」；只列前者會把安全反面藏起來，只列後者又看不到產品價值。P0-CIP 多處要求 `positive／negative／edge／adversarial／legacy regression` 五類 fixture，正說明能力域不是單一功能清單，而是帶拒絕條件的可驗收契約集合。

## §5 最初原型技術選型、現有輪子、外部工具與 Legacy Origins

### 5.1 原始五層技術基底與工具定位

2026-08-08 指定整合的 B0～B4 是 G0 最清楚的技術堆疊圖：

- **B0**：SQS Product Constitution＋SQS-THC Reference Distribution＋TW-ICT FSDT Thin Financial Contract Kernel。它是最小不可外包的 authority core，不因後續宿主或工具替換而移動。
- **B1 CFSES**：OpenSpec-derived Financial Change/SPEC Lifecycle；GStack-derived MARCA/Review/QA/Browser/Guardrail；Matt/Agent-Skills-derived Financial Skill/Procedure。三者只是經 stable financialized ports 接入的金融化工程基材，不能成為第二 Financial SSOT、runtime、package manager 或 release authority。〔U2-C09、U2-C11；`R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_指定整合當基座導入壓製使用的內外部工具開源項目方法論工作流架構PROMPT_SKILLS角色設計_r2_2026-08-08.md#L55-L81`〕
- **B2 Spartoi AgentOS Thin Control Runtime**：持有 state/gate/permission/checkpoint/receipt/replay/incident；它不是金融 kernel，也不取代各 domain owner。
- **B3 Host/Worker**：`Hermes Reference Manager Host → Codex Primary Bounded Worker`；`AGENTS.md / Projection Conformance / MCP interface-only`；MVP 預計 3 個 process（可選持久 Hermes、每個 TaskSpec 建 Codex worker、本地 checker/test）＋SQLite/WAL＋filesystem artifacts；不先建常駐 swarm，XQ desktop 留在操作者外部，MCP servers 預設關閉且逐一 admission。〔`R2_DESIGN_INTENT/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md#L108-L150`〕
- **B4 本地資料／量化／知識／台灣介面／保證**：SQLite、DuckDB、Parquet、JSON Schema、Pydantic、pytest、Git、CI、SBOM；Qlib 標為 optional、RD-Agent deferred、XQ/XS 為 phased bounded surface，另含 Evidence/NRTV/Release/Rollback。〔U2-C55；`R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_指定整合當基座導入壓製使用的內外部工具開源項目方法論工作流架構PROMPT_SKILLS角色設計_r2_2026-08-08.md#L55-L81`〕

R1 DOC-01 的正式公式則把 `AQT Assurance Interface`、`XQ/XS Read-Radar-Watch-Manual Adapter`、`Talebian Survival Guard Policy Pack` 列為可替換／有限度的介面或 policy pack，而不是 top-level owner；R2 最終收斂反覆固定「外部成熟能力最大化復用，只自建不可外包的權威、權限、HumanGate、Receipt/Reconciliation、風險否決與薄 Binding」。〔U2-C01、U2-C07；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md#L61-L70`〕

**HG-KSEOS**：在 R2 被定位為 Windows 本地工程基座／PRW、TaskSpec、Prompt/Skill/Role projection、Harness、tests/evidence、handoff/release 的施工基底，明言「HG-KSEOS 是工程基座，不是第五個 truth plane」；它可承載 Final PACK r2，但不取得 Product/Financial Truth。〔`R2_DESIGN_INTENT/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md#L40-L49`；`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/BROWNFIELD_MIGRATION_LEDGER.md#L5-L13`〕

**SSOT／PIPD／SBL 的實際字面**：

- **SSOT** 是 single-source-of-truth 的架構原則，不是外部工具名稱；R1/R2 常以 SSOT 指 owner truth、approved prose、canonical contracts。
- **SBL** 在本 R1/R2 語料中不是工程基座名稱；R1 ECP／TW-ICT 技術包中的 SBL 是台灣 `融資、融券、借券、SBL、券源與 Locate Receipt` 的證券借貸語義，屬 market/rights/broker domain。不能把它誤列為 Hermes／Codex 之外的工程輪子。〔`R1_SQS_THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-02.md#L480-L508`〕
- **PIPD** 在 R1／R2 全量 `.md` 字串掃描為 0 hits；本 lane 不捏造其定義。若主計畫中的 PIPD 來自 R3/R4/R5，應由其他 lane 引證，本 lane 只能標 `GAP`，不得倒灌為 G0 原文。

**AQT／XQ／XS／Taleb／MCP／OpenSpec／GStack／Skills**：在 G0 都是 conditional donors、assurance 方法、provider/adapter、metadata/communication protocol 或 engineering substrate；文件不斷強調 external tool version、license、security、Windows availability、pilot/parity 未執行。RBWI Final r2 的 TT/CR register 明列工具/外部 runtime/independent NRTV/Paper/Shadow 全部 `OPEN/NOT_RUN`；`TT-XQ-VISUAL-ASSET-GAP-581` 甚至記載 XQ 689 個 visual asset 中 581 個缺 owner 名稱，維持 `TEMP_CLOSED`，不造名。〔`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/TT_CR_RISK_REGISTER.md#L1-L19`〕

### 5.2 Legacy origins 與技術演進鏈

1. **HC-Spartoi 與 HG-Spartoi（2026-07-30）**：HC＝Hermes-Centered。`HC-Spartoi-AgentOS_藍圖_r2` 的正式名稱是 `HC-Spartoi Financial Engineering Workbench`，內部為 `HC-Spartoi AgentOS Runtime Distribution`，舊稱 `HG-Spartoi` 只作 legacy alias，`Hermes Agent Government` 被永久拒絕。核心是 FSDT Kernel＋Spartoi-AgentOS 控制面＋Hermes Desktop/Manager 唯一入口＋Codex 隱藏式受約束 Worker＋Git Markdown/SQLite FTS5/DuckDB 知識層＋XQ/XS terminal；所有外部副作用經 HumanGate，XS 自動路徑在該版僅限 Paper/Shadow。〔U2-C32；`R2_DESIGN_INTENT/SQS-THC設計開發/【3】(舊版)HC-Spartoi/HC-Spartoi-AgentOS_藍圖_r2.md#L28-L41`〕此處仍有「Hermes 是主大腦、Codex 是唯一 worker」的早期傾向，之後 2026-08-01 使用者糾正成通用執行引擎＋條款化 Engineering Profile。〔U2-C33〕

2. **Spartoi-AgentOS 與 TISAQ（2026-06）**：`Spartoi-AgentOS_藍圖_v2026-06-07-r2` 已是 `SEM8-governed TW Day-Trading AgentOS Kernel`，要求 artifact/schema/test-first；外部 AI quant OS/trading tools 僅可作 worker/sandbox/advisor/benchmark/read-only，`Live trading=BLOCK_RELEASE/NOT_IMPLEMENTED`。TISAQ 討論-2 的 owner Q1–Q10 則是更早原意：XQ 可能是 paper/UI/內建自動交易候選、Shioaji 是正式 broker API 候選；初版禁止真單、允許 paper/dry-run 但一鍵切換不得繞 Gate；universe 聚焦 2026 後高流動性、可當沖、可多空的上市櫃；先當沖達標再隔日沖；sell-first／融券／借券／槓桿先設模組，未達月級紙上目標前禁開。〔U2-C29、U2-C30、U2-C31；`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md#L13-L17`；TISAQ 討論-2 `#L5-L17`〕本報告把這些列為 legacy 史料；其「成功獲利樣本」是當年 owner 期望，沒有執行證據，也不是現行 G0 產品的 live 承諾。

3. **SEM8／SEM³（2026-03～06）**：SEM8 明確自我限縮成 audit shell／bind shell／route-out shell，不是上游 owner 憲法；口號 `ICT is soul, Ops is spine, SEM8 is audit shell`。它拒絕把候選 KPI、勝率、XQ fill semantics 未經 authorization 的數字寫死成硬門檻，違者以 `No-Source-No-Norm`、`CR_OPEN`、`BLOCK_RELEASE` 處理。SEM³ 的 SGF／MSC／TVE 是 source fidelity、method semantic consistency、translation equivalence 的語意忠實度驗證補強，不是 alpha generator，也不直接保證勝率；SEM8 藍圖筆記明言「可以阻止你帶著錯誤地圖出海，但不能保證海上有魚」。〔U2-C27、U2-C28；`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md#L13-L20`；`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md#L1-L10`〕

4. **TW-ICT 原始台股流程**：`Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0` 自己聲明其範圍是 TWSE/TPEx 現股當沖 T0_DAYTRADE 與隔日沖 T1_SWING（只做多）；它是流程／作業手冊，不是技術方法正文、ARCH、ICD、可執行程式或投資建議，XQ 是當時唯一人工下單端。`ICT台股當沖流程 v1.7` 及 `ICT股票分析總表 v1.2.1` 保留 ICT 1～107 方法欄位與 legacy crosswalk；後來 07-30 的 TW-ICT FSDT 藍圖 r2 把「TW-ICT v3.0 作唯一金融語義與 ICT/SMC 決策核心、Hermes/WIKI/Codex 作執行基座、薄 Kernel＋typed contracts＋RUNBOOK JobCards＋OpenSpec Change Packs＋MARCA＋AQT＋Taleb＋BoR＋named adapters」定為 FSDT Stack。〔U2-C35；`R2_DESIGN_INTENT/TW-ICT台股當沖隔日沖流程/Spartoi｜台股當沖隔日沖_RUNBOOK&WI_v2.0.0.md#L19-L35`；`R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md#L20-L33`〕

5. **TW-ICT RBWI v3 → ECP**：RBWI v3.0.0 r2 將上述流程升級成 T0/T1 operational contract、18 JobCards、HITL、broker write 關閉；但 ECP discussion-6 再將 RBWI 的有效程序吸收進 ECP：`Playbook→ExecutionPolicy/WorkflowProfile`、`Runbook→ExecutionWorkflow/PhaseGraph`、`Work Instruction→TaskProcedure`、`RBWI Pack→ExecutionControlPack`，並正式勘誤「RBWI 不應再與 ECP 平行保有 operational execution authority」。在最終穩態只有 ECP 操作控制面，RBWI 是 legacy lineage／遷移來源；migration 期間只允 dual-read、禁止 dual-dispatch。〔`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md#L8-L24`；`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L76-L103`, `#L2746-L2746`〕

### 5.3 工具、OSS 與 Provider 的原始准入／退出生命週期

雖然 G0 常列出大量 2026 熱門工具，但原文不是「列名即採用」，而是把它們放進固定准入管線：

1. **Capability Need**：先由需求與 domain owner 定 capability，不從品牌倒推功能；`CapabilityNeedPacket → CapabilityManifest` 後才能評估 supplier。
2. **Discovery／Identity／Pin**：辨識官方 repo／版本／commit／release／license／維護狀態；未被官方來源確認的版本或 hotness 只作 SUPPORT_ONLY，不得升格 normative。
3. **FIT／GAP／TT／Qualification**：測試候選能力是否真的符合 canonical object、schema、Windows profile、fallback、exit、security、rights 與 license；`ToolDecisionCard` 可為 ADOPT、ADAPT、DEFER、ROUTE_OUT、REJECT，但不是 production admission。
4. **Port／Adapter／Profile**：任何接入都以 thin adapter 為限，只做 translation/invocation/normalization/receipt；不可在 adapter 裡另藏第二套 ontology、Policy、state machine、retry 或 promotion rule。
5. **Pilot／Parity／Fallback**：以正負 fixtures、round-trip、dual-read、replay、permission negatives 驗證；失敗不刪除紀錄，而是降級成 manual/read-only/previous-active，並保留 reason。
6. **Admonition／Revoke／Exit**：正式 admission 需版本、license、security、SBOM、owner、consumer ACK 與 exit plan；版本漂移、CVE、rights 變更、maintainer 消失或表現失效時，須可停用、revoke、匯出、rollback 與替代。

這個順序在 ECP DOC-12 RIA-27 被總結為 `Discover→Pin→License/Security→Capability Map→Fixtures→Independent Eval→Promote→Drift/Exit`，並明禁「latest 未 pin、無 license/security/exit、provider success=acceptance、兩個 primary spec/runtime provider 同時 active」。因此本研究的結論不是「G0 已經用了 SQLite、DuckDB、LangGraph、OpenSpec 等」，而是「G0 將它們列為候選／適配層，並以契約與退場條件約束」。

### 5.4 五個 Brownfield Base 各自被保留什麼

08-09 Brownfield Migration Ledger 以五行固定五個 legacy 工程基材的用途與邊界，可視為「從舊系統搬到 SQS-THC 的入境清單」：

- **HC-Spartoi**：原能力是 Hermes／Codex／XQ 導向的 Host–Worker 與任務分解；新處置是 `TRANSLATE + WRAP`，保留 host/worker separation，把金融權威交給 FSDT，control 交給 AgentOS，禁止 host 再取得 domain truth。
- **Spartoi-AgentOS**：原能力是 task/control state、checkpoint、permission、replay、route-out；新處置是 `REUSE + NARROW`，只作 thin control runtime，不可寫金融欄位，也不可成為第二 Financial Kernel。
- **SDLC_PRW_P0-CIP-DOC_v3.0**：原能力是 PRW 工廠、TaskSpec／tests／evidence；新處置是 `REUSE + MAP`，其 ID 僅供 readback／regression，正式 writer 仍回到現行 registry 與 WP/CTL/SPEC/TST/DEL。
- **HG-KSEOS**：原能力是 Windows 本地工程基座／SDLC substrate；新處置 `REUSE_AS_ENGINEERING_BASE`，它承載 PACK、Hermes manager 與 Codex worker，但不取得產品、金融或交易 authority。
- **SDLC_PRW_HLPE**：原能力是 Harness/Loop/PRW/Tool/Provider/Evidence/Release 程序；新處置 `REUSE + TRANSLATE`，只將其程序模式投影為 current owners 的 WorkOrder／TaskSpec／evidence／release 契約，禁止第四套 IR 或第二控制面。

這五者共同的 cutover invariant 是：`legacy read → compatibility adapter → dual-read where justified → current canonical-write → consumer re-ACK → old writer disabled`；遷移中舊 writer 可以唯讀、可以對照，但不得雙寫、雙派、取得 external side effect。ECP discussion-6 把同一精神延伸到 RBWI→ECP，說明 G0 後期的整併不是「把所有舊系統刪掉」，而是「能力保留、權威搬遷、舊路徑唯讀、最後退出」。

## §6 G0 世代評估：設計聖經、取代關係、衝突、缺口與 Claim Ceilings

### 6.1 G0 內部的時間層次

Inventory 把 R1/R2 全部歸 `G0_INITIAL_ORIGIN`，但 corpus 內仍有清楚的內部演進：

| 階段 | 代表文檔 | 評估 |
|---|---|---|
| 2026-03～06 legacy donor | SEM8／SEM³、TISAQ、Spartoi-AgentOS、7-child-PRW、舊 RUNBOOK | 方法／治理／避險 donor 與 regression 來源；不可復活為第二產品、第二 kernel 或第二控制面。 |
| 2026-07-29～31 金融域正典 | TW-ICT FSDT 藍圖 r2、TW-ICT RBWI v3、FSDT DOC-00～29 | **金融域設計聖經**：唯一金融語義／PIT／風險／BoR／驗證的 owner truth 群；但仍作者側設計。 |
| 2026-08-01～02 產品整合 | SQS 藍圖、討論-1～5、三組整合收斂、最終收斂藍圖 r2 | **產品與整合聖經**：固定 SQS-THC-first、FSDT Kernel、Spartoi AgentOS 唯一控制、Hermes/Codex 角色；定型「不重造輪子、薄契約、外部工具最大化復用」。 |
| 2026-08-04 工程正文 | SQS DOC-00～12 | **產品／工程契約聖經**：把 36 CH 落成 objects、SPEC、workflow、fixtures、cases；本報告 §4 的主要來源。 |
| 2026-08-06 意圖憲章 | SQS／TW P0-CIP 的「本次設計原意主軸」「必須涵蓋…」「10Q 回答」等 | **最直接可追溯的意圖憲章**：跨域 JTBD、痛點、目標、27 MC／15 COV、各 domain owner；但作者側且 Human Ratification 仍 OPEN／PARTIAL_PENDING。 |
| 2026-08-08 實作前修正 | 主體主軸 r2、必須涵蓋 r2、指定整合 r2、C1–C8 | **CFSES／施工橋樑聖經**：正式更正 OpenSpec/GStack/Matt 只是 generic donor 的降格理解，確立五層基底與 mandatory coverage gate。 |
| 2026-08-09 控制工件 PACK | RBWI/WP r1～r3、Final r2 控制包與 sidecars | **施工控制聖經**：把 R01–R40、WP00–15、CTL00–14、FSK01–16 落成 Windows-first 本地工程執行包；仍為 `AUTHOR_SIDE_FINAL...`，所有外部 runtime/TT 未跑。 |
| 2026-08-24～27 ECP 整編 | ECP 討論-4/-6、ECP DOC-00～18 | **較晚的整合／操作控制整編**：以 19 冊／29 CH、20 Responsibility Slots 重新承接 FSDT/RBWI/Five Clocks/ICT-SM C/Execution；在最終穩態取代 RBWI 平行操作權。它是 G0 最晚文檔，但不是 Phase 3 後來的 G1/G2 升級，也仍屬作者側設計整編。 |

因此，若要說「最初原始設計聖經」，建議分三層引用而非混成一份：

1. **產品／金融意圖層**：SQS／TW P0-CIP（08-06）的意圖憲章＋TW 10Q 回答／SQS 10Q 回答。
2. **架構／域真相層**：R1 SQS DOC-00～12（08-04）＋R1 FSDT DOC-00～29（07-31）。
3. **較晚操作控制整編層**：R2 08-08／08-09 控制包與 R1 ECP（08-26/27）；其中 ECP 是「較晚、較大的整編」，不是所有前文都已被它重寫的證據。

### 6.2 已被修正／取代或仍需保留的判斷

- **被修正**：`OpenSpec／GStack／Matt` 只是三個 generic donor／方法參考的讀法，於 08-08 r2 被正式勘誤成金融化 CFSES；後續不得再把它們降成只列工具名稱而沒有 Financial Change/Skill Contract，否則文件自定 `SEMANTIC_REGRESSION_FAIL`。〔U2-C09、U2-C11；08-08 必須涵蓋 `#L56-L71`〕
- **被修正**：`Codex-Executed` 只是易記標語；架構正式描述應是 `Codex-Primary Worker`，因為 deterministic validators、GateRunner、Python/CLI、MCP/XQ/XS adapters、HumanGate、Risk/Release checker、AgentOS transitions 都參與執行，Codex 不是唯一執行者。〔`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md#L18-L78`〕
- **被取代／降級**：舊 HC-Spartoi、Spartoi-AgentOS、7-child-PRW、TISAQ、SEM8／SEM³ 的品牌與 owner 地位已被撤除，只保留 adopted capability、migration/dual-read、regression/anti-case 與 semantic fidelity donor；不得讓舊 Runtime/AgentOS 復活為第二 control truth。
- **被取代**：RBWI／RUNBOOK v2 與 TW-ICT RBWI v3 的 operational execution authority，於 ECP discussion-6 被 ECP 吸收；最終穩態只一個 execution control plane。舊 RBWI 只作 high-retention lineage 與遷移期 dual-read。〔`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md#L8-L24`〕
- **仍有效但未完成**：FSDT 作為唯一金融語義、Forecast ≠ authorization、RiskAuthorization 唯一金融授權、Five Clocks/PIT、獨立驗證、Paper/Shadow 分離、HITL 強制、tool exit、Evidence/NRTV honesty；這些在多份 08-06／08-08／08-09／08-26 文件中反覆繼承，屬 G0 的穩定 invariant，不是已完成 runtime。紅線：不能把「繼承」說成「已實作／已驗證／production」。

### 6.3 Conflicts、Gaps 與 Claim Ceilings

| 類型 | 發現 | 精確依據 | 後續處理建議 |
|---|---|---|---|
| Claim ceiling | R1 DOC-12 只證明作者側 S5 正文、typed contract reference、workflow、case/anti-case、工具 disposition、readback；不證明 runtime、Paper、Shadow、Live、安全認證、法務審查或獨立評估。 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md#L65-L67`；U2-C49 | Global taxonomy 必須把 artifact/body/runtime/evidence/release 分軸；不得用文件存在或 SHA 代替 runtime。 |
| Owner 簽核缺口 | TW P0-CIP Human Ratification 是 `PARTIAL_PENDING`（16 atomic items），SQS 10Q 是 `HUMAN_RATIFICATION_OPEN`；RBWI Final r2 的 HITL 授權只涵蓋本地文件 patch/validation/ZIP，不涵蓋 Product/Financial truth change、外部 install、repo write、merge/deploy、broker/API/order、live trading 或 production。 | U2-C20、U2-C21、U2-C24；TW 10Q 回答 `#L2411-L2418`；RBWI `HITL_ACTION_TIER_MATRIX.md#L5-L33` | 不得寫「owner已簽核」「已批准production」；必須標 `HUMAN_RATIFICATION_OPEN/PARTIAL_PENDING`。 |
| Runtime／證據缺口 | SQS 最終收斂、TW 10Q、SQS 10Q、RBWI Final r2 均明列 Runtime/Paper/Shadow NOT_RUN、Independent NRTV NOT_RUN、Live BLOCKED、Production NOT_CLAIMED；外部工具與 XQ parity 未實跑。 | U2-C08、U2-C15、U2-C21、U2-C23；`…README.md#L55-L57` | 全域報告只能稱 G0 設計／規格／藍圖，不得稱已實作、已驗證、live、production。 |
| 名稱／縮寫漂移 | 2026-08-01 使用者確認 `SQS=Spartoi Quant Agent Engineering Stack`；08-02 以後把 SQS 視為上位產品族／conformance authority，R1 DOC-01 公式為 `SQS Conformance Envelope + FSDT+RBWI+AgentOS...`。 | U2-C04、U2-C01、U2-C07；`…討論-5…#L5-L6`；`…DOC-01…#L61-L70` | 報告使用 SQS 時須註明此縮寫在早期有 expansion、後期主要作 product family/envelope 法位，不能把兩者當嚴格同義。 |
| 角色命名碰撞 | R1 SQS DOC-08 的 R09=Conflict Analyst、R13=Status/Claim Reducer、R16=SFKC/Thin-Core Architect、R18=Canonical Object Architect；較晚 ECP DOC-00 的 R09=Independent Risk Officer、R13=Reconciliation Agent、R16=Independent Validator、R18=Release/Promotion Owner。 | U2-C51、U2-C52；U2-C38～C40 | 所有 Rxx 引用必帶世代限定，例如 `ECP-r2 R09`；不能當成同一角色表。 |
| 字面術語缺口 | `Single Financial Writer`、`Financial Writer` 在 R1/R2 為 0 hits；原文只有「唯一金融 Kernel」與物件層 single writer。`PIPD` 為 0 hits；`SBL` 只作台灣融資融券借券的 SBL 語義，不是工程基座。 | U2-C45、U2-C46；R1 vol-02 `#L480-L508` | `Single Financial Writer` 只能作研究者的工程摘要，不得放進逐字引文；PIPD 不納入 G0 域，SBL 納入 Credit/Borrow domain。 |
| 跨層收斂待決 | ECP DOC-00 稱 ECP 是 TradingExecutionControlPack，並聲明取代 RBWI 操作權；但 ECP 各冊的 19 冊/29 CH、20 roles、100 lenses 與 SQS 13 冊/36 CH 的角色表尚未見同一份最終交叉對帳；R1 與 R2 多處仍並列 SQS-THC DOC 與 ECP DOC。 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L2746-L2759`；U2-C38、U2-C51 | 屬 `GAP/IP`，不能自行宣布兩套角色/Chap 已 100% 對齊；需另開 CR／crosswalk lane 對帳。 |
| Reporting 張力 | 使用者明確否定中間人類報告；但 R1/R2 本身仍是大量 human-readable 長文（為 AIKD 教學與工程可讀性），RBWI/WP 也有範例與 readback。 | U2-C53、U2-C54；`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md#L5-L23` | 建議詮釋為：正式 pipeline 的中間資料模型應 machine-native；文件是離線的 AI／人學習投影（AIKD），不是每階段強制產出的操作輸入。此為 INFERENCE，非 owner 新裁決。 |
| 抽樣限制 | R1 TW-ICT 技術包 40 冊只作目錄／H1 與關鍵詞掃描；R2 重複副本與 legacy SEM8 筆記未逐句全讀；沒有獨立 semantic audit。 | 本 lane 方法 self-report；R2 unique SHA 283/314 為 inventory 計算 | 後續 lane/驗證若要引用 vol-01～40 具體條文，需回原檔逐條補證；不可用本報告代替。 |

**G0 評估結論（INFERENCE，中等信心）**：G0 最穩定、跨文檔重複率最高的是以下 8 個 invariant：(1) SQS-THC-first／FSDT 唯一金融 Kernel；(2) RiskAuthorization 唯一金融授權，Setup/模型/Agent/工具不得替代；(3) Three loops／雙主脊不壓平，Fast Loop 只消費 frozen profile、Slow Loop 只產候選；(4) Five Clocks/PIT/rights/lineage；(5) Owner/SoD/HITL，HumanGate 不越 veto；(6) 外部 execution facts 與 BoR/Reconciliation，UI/log 不當 truth；(7) Paper/Shadow/Live/Production 分軸，fail-closed，不把 author-side 當 runtime；(8) 不造輪子、薄契約、工具可替換／可退出，但 tool capability 永不升成 owner truth。G0 內部變動最大的是：(a) OpenSpec/GStack/Matt 從 generic donor 升為 CFSES；(b) RBWI 從 operational truth 降為 ECP 的 legacy lineage；(c) Hermes/Codex 的角色、Codex「Executed」到「Primary Worker」、以及四套 Rxx role namespace 的衝突；(d) 由 13 冊 SQS 工程正文擴張為 19 冊 ECP。以上變動需在後續 global synthesis 以「世代＋文件角色」標籤保留，不可抹平成單一 absolute spec。

若必須給衝突排優先序，本報告採「較晚、較具體且不抹除 hard safety invariant 者優先，但不得提升 claim ceiling」：意圖與 non-goals 先於工具選型；FSDT 金融語義先於 Host/Worker 與 adapter；ECP 對 RBWI 操作權的後期收斂先於舊 RBWI 平行主張；SoD 與 fail-closed 先於任何方便性或績效論述；而較晚文件仍不得默示 owner 批准。對無法由原文明確裁決的各點（角色 namespace、ECP 與 13 冊 SQS 的文件束關係、字面縮寫漂移），保留雙註與 OPEN，不用平均、常識或忠誠度推測補洞。

### 6.4 對後續 global synthesis 的可用性判斷

以「能不能作為 canonical global domain synthesis 的證據」而言，本 lane 建議分級使用：

- **一級：語義與責任可引用，但不可越權成 runtime**。R1 FSDT DOC-00～29 的 domain owner、objects、PIT/rights/risk/execution/validation 語義；R1 SQS DOC-00～12 的產品公式、Authority、Knowledge/AgentOS、typed delivery、工具生命週期與 evidence/NRTV 規則；R2 P0-CIP 的意圖、JTBD、痛點、目標、non-goals 與 Human Ratification 狀態。引用時附「author-side design / not executed」。
- **二級：可作整合視角，須註明是作者側裁決**。2026-08-02 最終收斂、08-08 CFSES 修正、08-09 RBWI/WP 控制包、08-24～27 ECP 對 RBWI 的取代與 19 冊 authority map。它們對 global taxonomy 很有用，因為已把許多舊概念收斂、命名、分層；但沒有 owner 逐條批准，不能寫成 owner signed decision。
- **三級：只作 legacy／方法 donor／反例**。TISAQ 的日週月可獲利期許、舊 HC-Spartoi／Spartoi-AgentOS 的 Hermes 為主腦或 Codex 單一執行者說法、SEM8／SEM³ 的舊 KPI 與 15CA 門檻、舊 RUNBOOK 的 ICT 1–107 佔位與 XQ 唯一下單端、以及未取得正式 MethodCard 的舊技術名詞。應保留其原始價值，但不可把名稱或舊承諾翻身為 G0 product truth。
- **四級：只可列 gap／待補**。R1 TW-ICT 技術包 vol-01～40 未逐冊語義閱讀；PIPD 在 R1/R2 0 hits；literal Single Financial Writer 0 hits；XQ 581 visual identities 缺 owner 名稱；R2 RBWI/WP 的 98 roles、148 sections、67 tools 等僅完成 author-side readback；外部工具目前版本與 license 未查核；repo/broker/Paper/Shadow/NRTV 未執行。這些不能以「全量掃描已覆蓋」遮掩。

若後續主報告要做全域 capability matrix，本 lane 的建議欄位是：`Domain`、`Canonical Owner`、`Primary Objects`、`Control Plane`、`Evidence Plane`、`Primary Source(s)`、`Original Intent Claim IDs`、`Generation/Status`、`Implementation Status`、`Blocking Gap/TT`、`Claim Ceiling`。這樣可避免把「有功能描述」誤列為「已具備功能」，也能把 SQS 的產品域、FSDT 的金融域、ECP 的操作控制域與 legacy donor 放在同一張表而不互相吞併。

### 6.5 尚需其他 lane／後續審核解開的問題

以下不是本報告可自行裁定的事項，應明列為後續工作：

1. **Product identity 的正式封版**：SQS 從 2026-08-01 的 expansion 到後期 conformance envelope，以及 SQS-THC 到 ECP 的名稱／pack 繼承，需 Product Authority 給最終關係圖；本報告只保留兩種原文與版本日期。
2. **角色 namespace 統一**：08-04 SQS 36 role matrix、08-06 角色族、08-09 98 logical roles、08-26 ECP 20 Rxx slots 與 100 lens 如何對應，尚未見單一 canonical crosswalk；必須另做 role reconciliation，不可在 global synthesis 猜測。
3. **ECP 19 冊取代範圍**：ECP 明言吸收 RBWI 操作權，但 R1 SQS DOC-00～12 與 ECP DOC-00～18 份量並存；尚需確認 ECP 是 SQS-THC 下的一個 TradingExecutionControlPack，還是正式取代 SQS-THC 的文件 series；本報告只可稱其為較晚的 execution-control 整編。
4. **Owner human ratification**：SQS 10Q 的 50 atomic answers 只是 author-side baseline；TW 10Q 的 16 項 HR 仍未關閉；若產品、金融、風險、權利或 live authority 要改動，都需要獨立 Authority 與 token，不能由本 lane 或後續 AI 代簽。
5. **實際 runtime 與外部驗證**：任何工具、模型、XQ parity、broker facts、Paper／Shadow、獨立 NRTV 與 production gate 的 PASS，都必須由外部 RepoContext、實跑 receipts、fresh evaluator 與適用之 Authority 提供；本 G0 研究的終點是設計／意圖／要求與缺口盤點，不是上線批准。

### 6.6 聖經判定口訣與世代標記

若後續文件需要一句口訣，本報告建議用：**「金融語義看 FSDT；產品／注意人機責任看 SQS-THC 工程正文；意圖／痛苦／目標看 P0-CIP；施工如何受控看 08-08／08-09；台股當沖操作如何收斂看 ECP；但所有這些都只到 G0 作者側設計，不跨越 runtime／owner sign-off 的門檻。」**

這個口訣必須配合三個標記使用：

1. **時間標記**：`2026-07-31`（FSDT 技術正文）、`2026-08-04`（SQS 工程正文）、`2026-08-06`（P0-CIP）、`2026-08-08`（CFSES 修正）、`2026-08-09`（RBWI/WP Final PACK）、`2026-08-26/27`（ECP）。沒有時間標記的「SQS 是…」很容易把早期命名 expansion 與後期 conformance envelope 混為一談。
2. **法位標記**：`Owner Truth`、`Product Constitution`、`Reference Distribution`、`Control Plane`、`Execution Fact`、`Evidence`、`Projection`、`Donor`、`Legacy／Migration`、`Support／Web`。任何工具名稱都應被問「它在哪一法位？有無 owner 邊界？誰是 consumer？」
3. **狀態標記**：`DESIGN`／`AUTHOR_SIDE_MATERIALIZED`／`SPECIFIED`／`LOCAL_READBACK`／`NOT_RUN`／`BLOCKED`／`NOT_CLAIMED`／`OPEN TT`／`OPEN CR`／`PARTIAL_PENDING`。這幾個狀態不可互相補分；例如 local ZIP checksum pass 只能證明 artifact 完整，不能證明 broker parity 或語義正確。

依此讀法，G0 最重要的知識產權不是某一工具或某一策略，而是它把產品、意圖、金融語義、控制狀態、知識、工具與證據切開，並要求每一跳都有 typed contract、owner、expiry、fail-closed 與 rollback。後續 Phase 3 若能把這個「責任分離的設計遺傳」保存到全域能力表，同時清楚標出未執行與衝突，就比堆疊工具名更忠於最初原意。

### 6.7 與 G1／G2 的邊界

本 lane 的授權來源止於 R1／R2，i.e. inventory 的 G0 初始世代；R3 升級規劃、R4 專業技術文檔與 R5 舊版封存由其他 lane 負責。因此本報告不預判後來 SWOF／FHS／AES／CKRS 等升級是否取代了 G0 的哪些部分，也不把 G0 的 SQS-THC 與 FSDT 責任分配自動延續成後期方案已接受。可安全帶給主報告的，是「G0 有什麼原始意圖、什麼原件已自認缺口、什麼名稱／角色有碰撞、什麼 claim ceiling 必須保留」；後面世代的取代關係應由 G1/G2 來源另證，再與本報告對照。這能避免用後見之明倒寫原始設計，也避免把 G0 說成永遠不可改的憲法。

## §7 證據抽樣表（locator／short quote／support／FACT-INFERENCE-GAP）

下表 55 列與 `claims.json` 的 `U2-C01`～`U2-C55` 一一對應；每列短引均已在來源檔行段中程式驗證。`confidence` 全為 high 的列，表示「原文確實如此說」，不表示其 runtime／production 或市場績效為真。

| ID | 精確 locator | 短引 | 支持命題／support | 類型 | confidence |
|---|---|---|---|---|---|
| U2-C01 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md#L61-L70` | `SQS-THC = SQS Conformance Envelope + TW-ICT FSDT Financial Contract Kernel ...` | 產品公式分列 kernel、RBWI、AgentOS、Host/Worker、adapter、survival pack | FACT | high |
| U2-C02 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md#L75-L81` | `operating_mode: RADAR_ONLY ... live_status: BLOCKED` | P0 安全起點與 HITL 強制 | FACT | high |
| U2-C03 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md#L38-L46` | `權威守恆 × Typed Contract × 受限智能體執行 × 獨立驗證／Survival Veto ...` | 作者側最高主軸與可逆閉環 | FACT | high |
| U2-C04 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md#L5-L8` | `用戶確認採用「Spartoi Quant Agent Engineering Stack」，並且對內簡稱「SQS」` | 命名由使用者確認；內部簡稱 | FACT | high |
| U2-C05 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md#L7-L8` | `不自己造輪子、導入現有最新熱門方法論` | Owner 的工程偏好與反過度工程 | FACT | high |
| U2-C06 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md#L5-L18` | `宿主無關的金融契約核心＋可攜式智能體資產包＋薄型權威 Runtime＋外部工具 Adapter` | 可攜 Pack＋薄 Runtime 的早期設計 | FACT | high |
| U2-C07 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md#L44-L44` | `FSDT 是唯一金融 Kernel；Spartoi AgentOS 是唯一控制真相 ...` | 08-02 最終角色法位 | FACT | high |
| U2-C08 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md#L14-L25` | `runtime_status: "NOT_RUN" ... live_status: "BLOCKED"` | 08-02 仍是未執行設計 | GAP | high |
| U2-C09 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_主體主軸核心角度_r2_2026-08-08.md#L37-L37` | `OpenSpec-derived Financial Change/SPEC Lifecycle ... 組成 Composite Financial-Spec Engineering Substrate（CFSES）` | CFSES 金融化基材的正式定義 | FACT | high |
| U2-C10 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_主體主軸核心角度_r2_2026-08-08.md#L75-L103` | `本文件採 雙主脊＋三迴圈＋一證據閉環，不得把兩條主脊壓平` | 雙主脊架構與禁止壓平 | FACT | high |
| U2-C11 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md#L58-L69` | `C1～C8 在 r2 升格為本文件的規範性 Mandatory Coverage gate` | Coding SPEC→Financial SPEC 防回歸 | FACT | high |
| U2-C12 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md#L469-L469` | `外部提交狀態未知時重送或假定成功 ... PRE_SUBMIT_RESERVED、UNKNOWN、query/reconcile` | Unknown external effect 痛點與 fail-closed 設計 | FACT | high |
| U2-C13 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md#L488-L493` | `setup、research、risk、order、trade facts、evidence、promotion 分離` | 責任分離的產品目標 | FACT | high |
| U2-C14 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L597-L609` | `Reuse capability, not authority` | 工具治理：能力可重用、權威不外包 | FACT | high |
| U2-C15 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md#L705-L714` | `repo/runtime/Paper/Shadow/Live 未執行` | P0-CIP 自列的執行缺口 | GAP | high |
| U2-C16 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md#L162-L177` | `Evidence-governed, Financial-SPEC-driven, Taiwan-first, spec-to-trade-to-learning product system` | FSDT 的產品定位 | FACT | high |
| U2-C17 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md#L29-L37` | `Intent → Financial SPEC → Risk Authorization → Order / Execution → Trade Facts ...` | 唯一主生命週期 | FACT | high |
| U2-C18 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md#L467-L467` | `ICT/SMC 無法重播且術語混亂 ... predicate library、closed-bar、precedence、anti-cases` | ICT/SMC 的技術痛點與形式化方向 | FACT | high |
| U2-C19 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md#L486-L486` | `其他 AI 只讀 P0-CIP-PACK 即可說明產品、流程、objects、roles、gates、tool boundaries` | Target-only AI 可讀性目標 | FACT | high |
| U2-C20 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md#L2396-L2418` | `Human Ratification — PARTIAL_PENDING — 16 atomic items` | 16 項人類批准仍未完成 | GAP | high |
| U2-C21 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md#L42-L52` | `Runtime / Paper / Shadow — NOT_RUN / NOT_RUN / NOT_RUN` | SQS 10Q 自列執行與獨立驗證狀態 | GAP | high |
| U2-C22 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/README.md#L34-L40` | `SQS-THC Spine 與 TW-ICT FSDT Spine 分離；Host/Agent/Tool 不取得 Financial Truth ...` | Final PACK 核心不變量 | FACT | high |
| U2-C23 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/README.md#L55-L57` | `Runtime/Provider/XQ parity/Independent NRTV/Paper/Shadow 未執行；Live=BLOCKED；Production=NOT_CLAIMED` | Final PACK 最高可宣稱與缺口 | GAP | high |
| U2-C24 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HITL_ACTION_TIER_MATRIX.md#L19-L19` | `not_authorized: [external_install, provider_enable, repo_write ... live_trading ...]` | 本地 HITL 授權不延伸外部副作用 | FACT | high |
| U2-C25 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md#L55-L65` | `ChangeIntent → TaskSpec → implementation → validation → replay → Paper → Shadow → ACK → Promotion/Rollback ... No candidate self-promotes.` | Slow Loop 受控學習鏈 | FACT | high |
| U2-C26 | `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/BROWNFIELD_MIGRATION_LEDGER.md#L5-L13` | `preserve and migrate the five required brownfield engineering bases ...` | 五個 legacy/brownfield 基材清單 | FACT | high |
| U2-C27 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md#L19-L19` | `ICT is soul, Ops is spine, SEM8 is audit shell` | SEM8 法位 | FACT | high |
| U2-C28 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8_藍圖.md#L17-L23` | `不應把候選數值寫死為硬門檻；違反 No-Source-No-Norm` | SEM8 未授權數值 fail-closed | FACT | high |
| U2-C29 | `R2_DESIGN_INTENT/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md#L9-L47` | `初版完全禁止真實下單，只允許 paper/dry-run ...` | TISAQ plan｜owner original（legacy） | FACT | high |
| U2-C30 | `R2_DESIGN_INTENT/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md#L11-L17` | `先以「日」為階段性成功目標單位，再拓展到「週」、「月」 ...` | Legacy 成功樣本期望，非 live 證明 | FACT | high |
| U2-C31 | `R2_DESIGN_INTENT/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md#L13-L17` | `所有外部 runtime / AI quant OS / agentic trading tools 僅能作 worker、sandbox、advisor、benchmark 或 read-only surface` | 舊 AgentOS 對外部工具的邊界 | FACT | high |
| U2-C32 | `R2_DESIGN_INTENT/SQS-THC設計開發/【3】(舊版)HC-Spartoi/HC-Spartoi-AgentOS_藍圖_r2.md#L28-L41` | `以 TW-ICT_FSDT-Stack 為金融 Kernel，以 Spartoi-AgentOS 為唯一控制面 ...` | HC-Spartoi 的角色分配 | FACT | high |
| U2-C33 | `R2_DESIGN_INTENT/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-4_修正後的 HG-Spartoi 定義.md#L254-L277` | `Codex Engineering Profile 才是 Slow Loop 工程施工引擎` | 使用者修正後 Codex 的雙層角色 | FACT | high |
| U2-C34 | `R2_DESIGN_INTENT/SSOT/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md#L7-L11` | `T0_DAYTRADE；T1_OVERNIGHT_OR_SWING` | RBWI v3 範圍與安全邊界 | FACT | high |
| U2-C35 | `R2_DESIGN_INTENT/TW-ICT台股當沖隔日沖流程/Spartoi｜台股當沖隔日沖_RUNBOOK&WI_v2.0.0.md#L19-L35` | `TWSE/TPEx 現股當沖（T0_DAYTRADE）及隔日沖（T1_SWING，只做多）` | 舊 RUNBOOK 範圍與非方法正文 | FACT | high |
| U2-C36 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L76-L103` | `COUNT(ACTIVE_OPERATIONAL_CONTROL) == 1 ... DUAL_DISPATCH == FORBIDDEN` | ECP 單一 active control invariant | FACT | high |
| U2-C37 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L618-L624` | `ECP 因此不是 generic Agent OS，也不是量化平台或 autonomous trading robot` | ECP 不是通用 OS 或自動交易器 | FACT | high |
| U2-C38 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L2783-L2806` | `| R00 | Human Trading Authority | live intent / approval |` | R00–R19 是責任 slot 非 20 個 agent | FACT | high |
| U2-C39 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L2796-L2796` | `| R09 | Independent Risk Officer | risk / cost / capacity | RiskAuthorization / Veto` | ECP R09 是獨立風險官 | FACT | high |
| U2-C40 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md#L2808-L2810` | `R07 != R09；R08 != R09；R10 != R00；R15 != R16；R17 != R16；R18 != Maker ...` | ECP 的非可協商 SoD 與 hard veto | FACT | high |
| U2-C41 | `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-13_2026-07-31_r3.md#L51-L60` | `RiskAuthorization 是唯一金融授權；Setup、模型、optimizer、agent vote、工具成功或人工偏好不得替代。` | RiskAuthorization 唯一金融授權 | FACT | high |
| U2-C42 | `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md#L80-L87` | `其目標函數採 lexicographic ordering ... 不能被加權平均取代` | 生存先於收益與不可補分 | FACT | high |
| U2-C43 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md#L78-L78` | `Knowledge SSOT 是 approved prose、versioned contract 與 canonical source` | Knowledge SSOT 與 projection 分層 | FACT | high |
| U2-C44 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md#L78-L78` | `authoritative EventJournal 與 deterministic StatusReducer 是唯一 control truth` | AgentOS 唯一控制真相 | FACT | high |
| U2-C45 | `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-19_2026-07-31_r2.md#L4871-L4889` | `共享 object必須指定single writer` | 物件層 single-writer 契約 | FACT | high |
| U2-C46 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md#L44-L44` | `FSDT 是唯一金融 Kernel` | 無 literal Single Financial Writer；可證的是唯一金融 Kernel | GAP | high |
| U2-C47 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md#L204-L215` | `任何 ... blocker 都使链路 fail closed。工具成功、CI green、HumanGate 与高 Sharpe 无法跨越 precedence。` | 三層阻斷與不可補分 | FACT | high |
| U2-C48 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md#L65-L72` | `OrderIntent ≠ SubmitAttemptReceipt ≠ BrokerAck ≠ ExecutionEvent ≠ Fill ...` | Execution truth 分層與 External Fact ≠ Projection | FACT | high |
| U2-C49 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md#L65-L67` | `只證明文件與參考契約已被物化；不證明任何 runtime service、Windows production lane、Paper、Shadow、Live ... 已通過` | Claim ceiling 的明確陳述 | GAP | high |
| U2-C50 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-11_2026-08-04_r2.md#L143-L147` | `成熟度是副作用預算，不是功能清單` | Paper/Shadow/Live 功能與證據邊界 | FACT | high |
| U2-C51 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md#L2242-L2242` | `| R09 | Conflict Analyst | ACTIVE | DOC-08 |` | 08-04 SQS R09 定義與 ECP R09 不同 | FACT | high |
| U2-C52 | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md#L2246-L2251` | `| R13 | Status／Claim Reducer | ACTIVE | DOC-08/12 |` | R13/R16/R18 角色碰撞 | FACT | high |
| U2-C53 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md#L5-L5` | `過程完全不需要「人類可閱讀的分析交付物」` | 使用者否定中間人類報告必需 | FACT | high |
| U2-C54 | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md#L13-L23` | `Machine-native first；Human-readable on demand。` | AI-to-AI 設計原則與人讀投影定位 | FACT | high |
| U2-C55 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_指定整合當基座導入壓製使用的內外部工具開源項目方法論工作流架構PROMPT_SKILLS角色設計_r2_2026-08-08.md#L55-L81` | `SQLite / DuckDB / Parquet / JSON Schema / Pydantic / pytest / Git / CI / SBOM ...` | B4 本地-first 技術基底與工具 disposition | FACT | high |

---

**交付自檢**：`claims.json` 共 55 筆 `U2-C01`～`U2-C55`，全數 locator／行號／短引通過程式檢查；本報告未使用「已實作」「已驗證」「production」「live」「已 owner 簽核」等越權宣稱，所有 Runtime/Paper/Shadow/Live/Production 均依原文標為 NOT_RUN／BLOCKED／NOT_CLAIMED／HUMAN_RATIFICATION_OPEN 或 PARTIAL_PENDING。
