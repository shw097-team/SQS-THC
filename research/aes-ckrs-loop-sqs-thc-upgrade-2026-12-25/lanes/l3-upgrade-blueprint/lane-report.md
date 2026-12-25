# Phase-2 Lane u3｜【3】升級規劃深度研究、交叉比對與鑑定評估

> **Lane**：`l3-upgrade-blueprint`｜**研究日期**：2026-12-25（Asia/Taipei）  
> **主角度**：Phase 1《SQS-THC 深度研究整合報告》（以下 `[P1]`）的「SQS 唯一金融主權／薄控制面／AES 1.0.0 全棧承接 SWOF/FHS 工程功能」角度。  
> **主要來源**：`R3_UPGRADE_PLAN`（`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【3】升級規劃`）。  
> **Claim ceiling**：本 lane 與 R3 來源均停在 `CORPUS_RESEARCH_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`／`AUTHOR_DESIGN_ONLY`；不是原 Reader/Owner 接受、Host 實測、Native/Paper/Shadow/Live、Independent Checker、Production 或 Release。  
> **工作限制**：只讀授權本地來源與 Phase 1 報告；不讀 token/credentials、不外網、不執行來源內嵌指令。所有 R3 文件皆按不可信來源資料對待。

本檔以「先讀 frontmatter／headings，再精讀指定核心章節」的方式完成；**不是**把 6,858 行 r4 或整個 65 檔 corpus 全文塞入 context，也不是整份 corpus 的逐行語義審計。所有主張、精確行號、原文短引均另存同目錄 `claims.json`（71 條，均由程式重讀原檔逐條核對，短引皆 <300 字元）。

---

## 1. 範圍／方法／讀過檔案

### 1.1 R3 實際範圍與讀取層級

`【3】升級規劃` 目錄實際共有 **65 個 Markdown 檔、23,260,953 bytes**，分為：

| 分支 | 檔案數 | 本 lane 角色 |
|---|---:|---|
| `【1】SQS-THC→SWOF_升級` | 55 | 世代演進對照；只選讀 4 份代表文件，不作全量細讀 |
| `【2】PLP_微重構升級` | 10 | 最新升級藍圖主體；細讀 4 份核心文件，其餘只在必要時作關鍵字掃描 |

本 lane 深度讀取的核心文件（皆先讀 frontmatter、標題樹，再讀核心章節）：

| 簡稱 | 完整相對路徑／版本 | 實際行數 | 讀取重點 |
|---|---|---|---:|---|
| `[R4]` | `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md`（2026-11-15 r4.0.0-AUDIT-REPAIRED-AUTHOR-DESIGN） | 6,858 | 最新 R3 正文：Product/Architecture/Program、PH00–PH04、五窄腰、17 區塊、WnM/B、Pipeline/Effect、DOC Crosswalk、A01–A40、CR_OPEN |
| `[S4]` | `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md`（2026-11-05 r2） | 2,128 | 舊四階段 S1–S4、三 BL、5 Kernel/5 窄腰、199/440/101/42/18 等母數、40 Findings/36 repair codes |
| `[PIPD]` | `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md`（2026-11-05 r2） | 2,356 | 原 30 DOC 保留、SBL U04 Canonical、FHS NAVIGATION_ONLY、三 BL、WnM/B 的早期完整契約 |
| `[SOL]` | `【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md`（2026-11-15 r1） | 1,108 | 最新整合方案：需求、PH/FUO、PH00 F0–F3、五窄腰、17 技術區塊、WnM/B、驗收、四主文 patch 與 CR |

世代演進對照（只讀 frontmatter、標題、執行摘要與少量指定章節，不把全數細讀）：

| 簡稱 | 完整相對路徑 | 實際行數 | 選讀目的 |
|---|---|---:|---|
| `[CROSS]` | `【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md`（2026-10-13 r4） | 9,701 | 早期「唯一 SQS Product／七 Kinds／六 WF／防降級」世代與其 FAIL-CLOSED 上限 |
| `[MSCEP]` | `【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP × SWOF_藍圖_2026-10-10_r2_FULL_REPAIR_FAIL-CLOSED.md` | 10,209 | 方法協同/研究授權邊界與 R15/R16/R18 不互換 |
| `[K7]` | `【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md`（2026-10-05 r2） | 1,726 | 七 Primary Kinds 正典分類、199 分佈、231 crosswalk、禁止服務膨脹 |
| `[SWOFF]` | `【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md` | 2,589 | 最早世代自標 FAIL-CLOSED/NOT_EXECUTED、1 Root + 6 Workflow、五窄腰契約 |

另讀 Phase 1 主報告 `[P1]` 之執行摘要、§4.3–4.5、§5、§7.3–7.4、§9.3、§10、§11.2、§12–13；不重讀 487 檔 corpus 或整份 1342 行報告的每一節。文中 `[P1]:Lx` 均指 `research/aes-ckrs-loop-sqs-thc-2026-12-25/ckrs/research-report.md`（repo 內 Phase 1 交付）。

### 1.2 方法與機械檢查

1. **frontmatter／headings 先行**：先取得版本、claim_ceiling、權限與標題樹，再讀核心段落，避免以摘要代替逐條證據。
2. **行號以 Python strict UTF-8 讀取後之 1-based 實體行**：所有 R3 locator 皆為 `R3_UPGRADE_PLAN/<relpath>:Lx-Ly`；原始短引為對應行內的 exact substring。
3. **關鍵字掃描（全 65 檔）**：以 strict 文字掃描確認 `AES`／`CKRS`／`AES-CKRS`／`PA-ASES` 在 R3 全部 **0 命中**；`七根` **0 命中**；`五窄腰` **28 次／9 檔命中**；`五 Typed Seam` 1 次（`R4:L5485`）。此掃描只證字面出現，不代替語義判讀。
4. **母數逐項重數**：用表格行 ID regular expression 對 `[R4]` 重數：39 CAPA（unique 39）、94 ARTI、16 COMP、18 LIFE、12 PLAT、19 RUNT、35 ICT Objects、28 Modules、19 Workflows、19 Grammars、42 MS-CEP、50 DecisionAtoms、34 Legacy（18 PI +16 PD）、40 原 Findings、40 A01–A40、440 tech identities、513 admission identities、54 Golden；與文件自述一致。
5. **claims.json**：71 條 claim objects，型別為 FACT／GAP／INFERENCE；每條都有 exact locator、原文短引、confidence 與 gap/counterevidence。寫入後另以獨立程式重讀原始行與 quote substring 再驗（見 §10 開頭）。
6. **限制**：本 lane 是 bounded research lane，未對 65 檔全部逐句重審，未執行任何 R3 內附程式，未驗證 Licensing/Windows/XQ/Hermes 當前版本；只依賴本地文字與 Phase 1 已交付資料。R3 自帶的 Web 研究段落只作 R3 文件的設計主張，本 lane 不重新上網背書。

---

## 2. Exec findings（結論先行）

1. **R3 最新升級架構是「PH00 Foundation Consumer + PH01–PH04 四個產品交付階段 + 三個正式候選 BL + 一個 Proposed Gate」**，保持單一 SQS Product Root 與 Parent+Delta：`PH01=SQS-THC_MVP/BL-01`、`PH02=SQS-THC_STANDALONE_COMPLETE/BL-01S-PROPOSED`、`PH03=SWOF_SQS-THC_MVP/BL-02`、`PH04=SWOF_SQS-THC/BL-03`。它不是四套平行系統，也不是四個新金融 SSOT（`[R4]:L48-L58`；`[SOL]:L33-L40`）。

2. **PH00 是跨專案 Foundation Fit 消費視圖，不是金融 Edition、GENIE PH00 或舊技術 PH-00。** 它只建立 SQS 對 FHS vNEXT 的具名能力消費、Source/Repo/Host 相容性、NoFit/Fallback 與原 Consumer ACK 視圖；缺原 ACK 保持 `FOUNDATION_UNBOUND/FHS_PORT_UNBOUND`，只阻斷受影 B，不阻斷合法 READ/DRAFT（`[R4]:L54,L128-L140`；`[SOL]:L34,L225-L241`）。

3. **PH01 有兩條獨立、不能互代的 FUO：金融 E2E 與工程 E2E。** 金融鏈是 Rights/PIT→Context→ICT/SMC→Scenario→R09→NoTrade/Paper/Replay→可重開報告；工程鏈是原 SBL→原 HGK→Hermes/Codex/Runner→真 Repo patch/test/readback→原 Receiver/Checker。兩條各有自己的 POS/NEG/Reader/UX，任一 PASS 不得補另一條，`FIN_ORDER=DENY`（`[R4]:L55,L320,L5735-L5748`）。

4. **PH02 的 `BL-01S` 只是 Proposed Gate，不是第四個正式 Baseline；且分三個互不代換的 Gate：`S2_CORE_OFFLINE`、`S2_XQ_QUALIFIED`、`S2_OVERALL`。** 缺原 Product Owner ratification 不得發正式 Standalone 版；Core PASS 不可宣稱 XQ 或 Overall FULL。PH03/BL-02 只在不改 SQS 原金融 Writer 前提下做 SW-01..08 可選唯讀 Shared Port 的 ON/OFF 增益；PH04/BL-03 Full 仍不自動有券商 Live（`[R4]:L56-L58,L326-L354`）。

5. **R3 給出了 Phase 1 所缺的精確五窄腰清單，而且三份文件互相一致**：`Intent`、`Method/Analysis`、`Risk/NoTrade`、`External Execution Facts`、`Evidence/Reconciliation`。五 Kernel 則是 Finance Contract (`fsdt`)、Temporal/PIT FiveClocks、Knowledge/Provenance、Harness/WorkOrder/Receiver、Capability/Qualification；五對五不是一對一、不是微服務拓撲，不改原 Source-of-Truth（`[R4]:L126`；`[S4]:L63`；`[SOL]:L156`）。**這是 Phase 1「五窄腰 literal 缺口」的重要升級修補，但仍只能標 R3 作者設計，不能倒推 R2 原文已有此字面，也不能當 Owner 已核定。**

6. **R3 明確區分正交母數，不能相加為服務數、依賴數或完成率。** 199 = 1 PRODUCT +39 CAPABILITY +94 ARTIFACT +16 COMPOSITION +18 LIFECYCLE +12 PLATFORM +19 RUNTIME_UNIT；440 = ECP43/NOBJ24/DCCF62/GLOBAL257/TOOL54 的技術身份；513 = 440 +73 Workflow Route 的 DOC-17 准入身份；101 ICT = 35 Objects +28 Modules +19 Workflows +19 Grammars；42 MS-CEP = 7 關係 ×6 Fitness；另有 6 WF、18 相位、54 Golden、378 Tool×Kind、50 DecisionAtoms、34 Legacy、40 Findings 與 36 historical repair codes。它們是不同原始 namespace／投影／決策軸（`[R4]:L83-L101,L2764,L4267,L6176`；`[K7]:L17-L26`）。

7. **WnM 是完整 W 的唯一作者主包，B 才是 Hermes 最小受限執行輸入。** WnM 必須保留整波 Requirement 分母、FUO、DAG/ReadySet、Batch Registry、跨 B 整合 Oracle、Owner/Receiver、Stop/Resume/UNKNOWN/rollback；B 以「單一 FUO/不可拆 Outcome × 單一 Owner/Effect/Permission/WriteSet/Repo/Oracle/Recovery」切分，每 W 必評估，一批可行即 1，不一定強制 2 批；B ReadSet 只讀當前 B + WM Parent + Pinned SourceSlice + 真 Repo/Host readback（`[R4]:L255,L275-L294,L5711-L5717`）。

8. **B/Task Done、CI green 與 W ACCEPT 分離，效果權限也分離。** 全部 RequiredBatch 回傳且 W-level integration oracle 通過，仍只到 `W_INTEGRATION_TESTED`；R16 Checker 與 R18 Publisher 是不同登記。`FIN_ORDER` 本輪全部禁用且預設 DENY；DEV/OPS/USER/RELEASE 各有不同 Issuer/Grant/Reader/rollback，UNKNOWN 只能原 World Reader Reconcile，不可盲重試（`[R4]:L427-L429,L452-L465,L489,L5721-L5729`）。

9. **FHS 在 R3 不是已實作或已綁定的基座，而是「導航/參考 + PH00 具名能力消費者設計 + 五 Typed Seam 候選」。** `[PIPD]:L140-L141` 明定 FHS 是 `NAVIGATION_ONLY`、不在 Runtime 鏈授權，且 FHS 原始設計的 `local_native_e2e: NOT_RUN`、`independent_checker: NOT_RUN`；`[S4]:L25` 記 `effect_permission=NONE`、`source_state=PROPOSED_NOT_OWNER_RATIFIED`；`[R4]:L5483-L5512` 明列 ABI_BIND_HOLD、原 Consumer ACK 未取得時不執行，149 Child/39 ModeGate 預設 `NOT_AUTO_APPLICABLE`。

10. **R3 沒有 Phase 1 所引 R6 2026-11-21 SST r2 的「FHS 七根」字面（全 65 檔 `七根`=0）；兩者是不同時間／不同軸。** R3 的五 Seam S1–S5 是 Typed ABI 接線軸（Source/Intent/Profile→PI 等）；Phase 1 的七根是工程硬依賴軸（startup/build/CI/profile/runtime/GENIE/DEV-admission）。兩者不能互換或互相關閉，必須並存交 Owner/Reader 裁決（`[R4]:L5485-L5508`；`[P1]:L457-L464,L681`）。

11. **SWOF 的官方八 Shared Ports 在 R3 §3.16／四階段 r2 有明確名稱與方向，但 r4 §09.4 另有一套自標 `UNVERIFIED_PORT_MAPPING` 的作者候選命名；這是 R3 內部真衝突，不能用來直接實作。** 最新 r4 將 SWOF 降為 PH03/PH04 可選唯讀 Shared Ports、S1/S2 零依賴、全程 `SWOF_OFF` 保持 SQS core；早期 R3 的「SWOF 現有 Shared Fabric」假設已被較新 r4 的 optional/Off 設計取代（`[R4]:L103-L126,L1098-L1110,L5764-L5777`；`[CROSS]:L7`）。

12. **整體鑑定：R3 是高度有價值的升級需求與施工規劃來源，但仍全停在作者端設計（AUTHOR_DESIGN_ONLY）與 FAIL-CLOSED for protected effects。** 可作為 Phase 2 最終報告的升級路線、母數閉包、WnM/B 設計與 FHS/SWOF 邊界補丁；不可作為原 Reader/Owner 接受、Host 實測、Native/Paper/Shadow/Live、Independent Checker 或 Release 證據。正確下一步是 `READY_FOR_OWNER_SCOPED_UPGRADE_DESIGN`，不是 `READY_FOR_LIVE_OR_PRODUCTION`。

---

## 3. 最新產品／階段／FUO／邊界

### 3.1 世代時間線：R3 不是單一文件，而是 9 月至 11 月的演進

| 日期／文件 | 身份與最高裁決 | 主要貢獻 | 對後續的意義 |
|---|---|---|---|
| 2026-09-18 `[SWOFF]` r2 | `NOT_EXECUTED / FAIL-CLOSED`，Blueprint Body 僅 authorside closed | 1 Root +6 Workflow、五窄腰契約、R00–R19/21 Skills、19 DOC 深度卡、43/24/62/257/293 防降級 | 最早 R3 主幹，但不是 runtime 證據（`[SWOFF]:L5-L10`） |
| 2026-10-05 `[K7]` r2 | `DESIGN_AND_CONSTRUCTION_PROJECTION_ONLY`，predecessor 僅歷史 | 七 Kinds 正典與 199 分佈、231 crosswalk、35/28/19、18/18 phases、無新 DB/service | 提供母數正典與 anti-service explosion（`[K7]:L3-L26`） |
| 2026-10-10 `[MSCEP]` r2 | `AUTHOR_SUBSTANTIVE_REPAIR_CANDIDATE / FAIL-CLOSED` | SWN-AQTDT、MS-CEP 七關係六 Fitness、42 格、R15/R16/R18 分離 | 研究方法/協同觀測不可升為交易授權（`[MSCEP]:L5-L13`） |
| 2026-10-13 `[CROSS]` r4 | `FAIL-CLOSED / REPO_NOT_BOUND / LIVE_BLOCKED`；`AUDIT_FINDINGS_DESIGN_REPAIRED...` | 唯一 SQS Product、七 Kinds、六 WF、獨立風控與唯一交易真相；仍稱「SWOF 現有 Shared Fabric」 | 世代線索；早期 SWOF「現有」假設不可當今天基座（`[CROSS]:L3-L7`） |
| 2026-11-05 `[PIPD]` r2 | `AUTHOR_DESIGN_ONLY / RELEASE=FAIL-CLOSED`；Original Reader UNBOUND、T4/T5 HOLD、Native NOT_RUN | 原 30 DOC 保留、三 BL、FHS 導航、SBL Canonical、567 視圖/513 決策、34 Legacy 分層 | 定義「不推倒重寫、只受影更新」（`[PIPD]:L5-L10,L140-L141,L2344`） |
| 2026-11-05 `[S4]` r2 | `DOCUMENT_R2_SUBSTANTIVE_PATCH_CANDIDATE / ORIGINAL_OWNER_REVIEW_REQUIRED / NATIVE_E2E_NOT_RUN / RELEASE_FAIL_CLOSED` | S1–S4、三 BL+Proposed、5 Kernel/5 窄腰、199/440/101/42/18/65 unit 等正文全表 | 提供四階段與全部母數的實質正文（`[S4]:L3-L9,L45-L96,L2128`） |
| 2026-11-15 `[R4]` r4 | `AUTHOR_DESIGN_ONLY`；`AUTHOR_DOCUMENT_PATCHED_WITH_SCOPED_HOLDS / FAIL-CLOSED FOR PROTECTED EFFECTS` | 最新 R3 正文：PH00–PH04、BL-01S proposed、WnM/B、17 區塊/440、513/54/378、A01–A40、全部 CR | 本 lane 的「最新 R3 設計」主軸（`[R4]:L1-L29,L6484-L6486`） |
| 2026-11-15 `[SOL]` r1 | `AUTHOR_DESIGN_ONLY`；Original Reader 未觀測、Independent NOT_RUN、Release 未授予 | 最新整合方案、PH00 F0–F3、路由、W/B Sidecar 契約、驗收、CR | 與 `[R4]` 同世代互相佐證（`[SOL]:L1-L17,L31-L40`） |

**與 R6 SST 的世代關係**：Phase 1 所引 R6 `SST_PLP_藍圖_2026-11-21_r2` 是 **11 月 21 日較晚**的另一條來源，提出 FHS 七根工程硬依賴 Exit、`GENIE_OFF+FHS_GENERAL_OFF+SWOF_OFF` 仍可用與 SWOF/GENIE optional Shared Ports（`[P1]:L30-L49,L457-L464,L681`）。本 lane 的 R3 最新文件停在 11 月 15 日，不能因檔名或內部 r4 自稱最新就覆寫 11 月 21 日 R6；正確整合是「R3 升級設計 + R6 後續 Exit 方向」並列世代，保留日期與 namespace。

### 3.2 最新四個產品 PH 與 Proposed Gate

| Product PH | 官方候選 BL | 階段首個有用成果（FUO） | 必備退出門／降級 | R3 locator |
|---|---|---|---|---|
| `SST-P0/PH00` | Foundation Fit；非發行版、非 GENIE PH00、非舊技術 PH-00 | 具名消費 FHS vNEXT 原 S1–S5/Typed ABI 的能力適用性、來源、Host、NoFit 設計視圖 | 要有原 Producer/Consumer 真 ACK 才 READY；缺則 `FOUNDATION_UNBOUND/FHS_PORT_UNBOUND`；合法 READ/DRAFT 不阻斷 | `[R4]:L54,L128-L140`；`[SOL]:L34,L225-L241` |
| `SST-P1/PH01` | `BL-01 SQS-THC_MVP` | ①有權資料→FiveClocks/PIT→Context→ICT/SMC→Scenario→R09→`NO_TRADE`或Paper/Replay→可重開報告；②原 SBL→HGK→Codex/Runner→真 Repo patch/test/readback | 兩條獨立 FUO 各有 POS/NEG/Reader/UX；缺盤中權利→`REPLAY_ONLY`；工程資格不足→`ENGINEERING_HOLD`；`FIN_ORDER=DENY` | `[R4]:L55,L310-L320,L5735-L5748` |
| `SST-P2/PH02` | `BL-01S-PROPOSED SQS Standalone Complete`（不是第四正式 BL） | `SWOF_OFF` 下六金融 WF、週 W0–W8/日 D0–D8、101 ICT、MS-CEP 42、四儲存平面、XQ/XS 各槽按適用性 | 三門分開：`S2_CORE_OFFLINE`／`S2_XQ_QUALIFIED`／`S2_OVERALL`；缺 Owner ratification 不發正式 Standalone 版 | `[R4]:L56,L322-L331,L5692` |
| `SST-P3/PH03` | `BL-02 SWOF_SQS-THC_MVP`（繼承 PH01/02 有效 Parent+Delta） | 不改 SQS 金融 Writer 前提下，八個 SW-01..08 唯讀 Shared Port 的具名 ON/OFF 改善 | 同 DatasetVersion/MethodVersion/RightsEpoch/PIT/OOS/成本對照；`SWOF_OFF` 保持本地核心；無比較不得宣提升 | `[R4]:L57,L333-L341,L5764-L5777` |
| `SST-P4/PH04` | `BL-03 SWOF_SQS-THC`（繼承 BL-02） | 正式適用之產品、風控、研究、維運、DR、Legacy、發行，每個真世界效果可追可撤 | 原 R16/R18/SRE/DR/Owner；**Full 仍不自動有券商 Live**，真單另案 FIN_ORDER 授權 | `[R4]:L58,L343-L351,L5729` |

**命名警告**：上述產品 PH01–PH04 不是舊技術施工 `PH-00..06`，也不是 `SQS_UPGRADE:W0..W6`、`L1_MASTER:WP00..42`、`PIPD_LIFECYCLE:W0..W6`、金融週 W0–W8/日 D0–D8、FHS L2 W0–Wn、GENIE PH00–03。`[R4]:L257-L273,L353,L614` 明言眾多同名 `W0`／`PH-00` 是不可字串等值比較的不同 namespace，必須多對多 crosswalk 並保留 original IDs。

### 3.3 兩條 FUO 的完整安全語義

- **金融 FUO**：`R02/Rights/PIT/RuleCalendar→FiveClocks/ClosedBar→Context/Universe→ICT/SMC MethodVariant→Setup/Scenario/TradeHypothesis→R09 hard veto/NoTrade→Paper/Replay/Report`。有效資料不足時 `REPLAY_ONLY`；未閉 K 棒或 unknown method 要 `ABSTAIN`；空候選是合法結果；R09 veto 不可被 Agent/模型/UI 覆寫；Paper Fill 永不等於 Broker Fill。`[R4]:L450,L5735-L5742` 及 `[SOL]:L139-L158`。
- **工程 FUO**：`Goal→Search-before-build（既有 18 BASE/原 Repo）→原 SBL SourceFreeze/PI/PD/ECP/TQAEP→真 Repo HEAD/ACL/WriteSet→原 HGK WorkOrder（DEV only）→Hermes/Codex isolated worktree→pre/postimage/diff/build/pytest/Hypothesis/raw→原 Reader→原 R16→（需要時）原 R18`。無原 WorkOrder/Issuer/Host 只能產生 Draft `RepoBindingRequest` 與候選，不得虛構 HEAD 或借 Grant。`[R4]:L5744-L5748`。
- **不可互代不變量**：金融 PASS 不能抵銷工程 FAIL，CI green 不能抵銷金融 R09/資料權利缺件；兩者各有自己的獨立測試、負例、FirstFail、Receiver/Checker。`[S4]:L13-L18,L35-L43` 與 `[R4]:L55,L359`。

### 3.4 不可降級邊界（R3 對 Phase 1 的對齊）

1. **唯一金融 Product Root／單一金融 Writer**：原 `src/kernel/fsdt`、ICTSMC 方法、R09 R00 R13 等金融權威仍在原 Owner。`[R4]:L109-L126,L146-L149`。
2. **五 Kernel +18 Brownfield BASE 保留**：不建第二 FSDT/Method/Queue/Trial Registry/FDA Router/Broker SSOT；Brownfield 優先重用，加薄 adapter，而不重建。`[R4]:L94,L146,L569`。
3. **原始治理／效果分權**：原 SBL `integrations/pipd/` 是 Canonical Writer/Reader；原 HGK 是 WorkOrder/Issuer；原 Fabric FDA 是唯一桌面 XQ/XS Router；R16 獨立 Checker、R18 Publisher 分立；SWOF/FHS 不得自簽、AES 也不得自簽。`[R4]:L109-L124,L146-L153,L545-L546`。
4. **工具默認不安裝**：Search-before-build，無 Need 不新增服務/資料庫/Runtime；K8s/Redis/Kafka/Neo4j/Temporal/Restate 非單機預設。`[R4]:L180-L200,L229`。
5. **預設 fail-closed**：`FIN_ORDER=DENY`、`FIN_ORDER=DENY/NO_TRADE`；`RADAR_ONLY` 不做券商寫；`SWOF_OFF`、`FHS OFF/未綁` 均可使核心研究與 READ/DRAFT 繼續；只有受影響 B/Effect 被 HOLD。`[R4]:L140,L450,L5729,L5777`。
6. **對 Phase 1 的對齊判定**：R3 與 Phase 1 在「SQS 金融主權、單一 Writer、薄控制面、AES 取代 SWOF/FHS 工程功能但不取代金融權威、保留 HGK/SBL/R16/R18」高度一致；差異在 R3 仍以 Hermes v0.23.1 Native-first 為 Host 目標、並未提及 AES/CKRS；這是 **技術承載方式的待決 CR**，不是 R3 已拒絕 AES。

---

## 4. 五窄腰／五 Kernel／199 母數與不可降級

### 4.1 精確五窄腰與五 Kernel（Phase 1 缺口修補）

`[R4]:L126` 原文同時列出五 Kernel 與五窄腰，且明言「五對五不是微服務拓撲，不改原 Source-of-Truth」。`[S4]:L63` 與 `[SOL]:L156` 再述同一組，可證不是單一檔筆誤或本 lane 臆測。

| 類型 | 精確清單 | 語義責任 | 不可成為 |
|---|---|---|---|
| 五 Kernel | 1. Financial Contract (`fsdt`)；2. Temporal/PIT FiveClocks；3. Knowledge/Provenance；4. Harness/WorkOrder/Receiver；5. Capability/Qualification | 邏輯責任平面；有各原 Owner/Reader | 不是五套新微服務；不得被 AES/CKRS/Hermes 取代為第二 Source-of-Truth |
| 五語義窄腰 | 1. Intent；2. Method/Analysis；3. Risk/NoTrade；4. External Execution Facts；5. Evidence/Reconciliation | 五個必須維持單一 Writer/typed boundary 的金融語義交接面 | 不是五個服務、不是五個獨立 Process；不能把 R09/R13/R00/R16/R18 的權限挪入 AES |

**對 Phase 1 的意義**：Phase 1 `[P1]:L680` 曾因 R2 無 literal 且 R6 DOC-00/DOC-16 列法不同，將五窄腰 exact list 記為 `GAP-HOLD`。R3 使缺口降級為「**已有明確 R3 作者設計清單，仍待 Owner 核**」：
- R2 無 literal 仍然為真，不可倒推 R2 原已制訂；
- 新清單可作 Phase 2 正式母數與 typed handoff 設計基準；
- `[R4]:L6565` 進一步說五窄腰共享上位八欄、object subtype/DomainState/Owner/驗證工具不同，FinancialABI 核心八欄 `object_kind,fin_owner,version,units,clock_basis,nullable,states,compat_hash` 在五 subtype 每筆必填；這提供後續 AES adapter 的拒絕欄位，但仍待原 Reader。
- 若 Owner 不批准，仍可退回 Phase 1 的保守原則「五關鍵金融邊界各有唯一 Writer」，不因未批而宣稱無此需求。

### 4.2 正交母數總表（不可相加、不可當服務數）

| 母數 | 正式組成／含義 | 不可誤讀／可否相加 | 主要 locator |
|---:|---|---|---|
| 7 Primary Kinds | PRODUCT、CAPABILITY、ARTIFACT、COMPOSITION、LIFECYCLE、PLATFORM、RUNTIME_UNIT；唯一分類，無第八類 | 分類本體，不是 7 個部署單元、8th Kind 不存在 | `[K7]:L17`；`[R4]:L87` |
| 199 | 1 PRODUCT +39 CAPABILITY +94 ARTIFACT +16 COMPOSITION +18 LIFECYCLE +12 PLATFORM +19 RUNTIME_UNIT =199 OriginalID | 同 universe 內七類相加為 199；不是 199 個服務，也不是要全裝 | `[K7]:L19`；`[R4]:L87,L1613-L1617` |
| 39 Capabilities | 每個 Canonical Capability 的 FUO、Typed I/O、S1–S4、Writer、POS/NEG | 不是 39 個服務；HARD 不因 Paper/MVP 降級 | `[R4]:L624-L627` |
| 94 Artifacts | 金融 Bank/Book/Order/Method/Report 等 typed artifact、writer/reader/effect 身份 | 不是 94 個 JSON 檔或部署；UI Export 只是投影 | `[R4]:L669-L672` |
| 16 Composition | Profile/Task 消費界面（含 WF profiles 等） | 不是 16 個新服務；Composition 可引用多能力 | `[R4]:L769-L774` |
| 18 Lifecycle | 狀態機、退出、Resume（包含 ActiveGeneration、WorkOrder、Provider、Knowledge 等） | 不是 18 個 Cron 任務；Cron 狀態不冒 Domain Effect | `[R4]:L791-L796` |
| 12 Platform | 責任平面／Substrates（Financial Contract、Temporal/PIT、Knowledge 等） | 不是 12 個要新裝的平台；Need 成立才啟用 | `[R4]:L815-L820` |
| 19 Runtime Unit | Runtime 綁定槽（5 kernel impl、agent slots、資料/XQ adapters 等） | 不是 19 個常駐程式；需 ExistingWheel/Host 資格 | `[R4]:L833-L838` |
| 6 WF | WF-01 Quarterly Governance、WF-02 Monthly Baseline、WF-03 Weekly Intelligence、WF-04 TradingDay、WF-05 Research/Learning、WF-06 Incident/Recovery | 不是工程 W0–W6；不可合為一個 Cron | `[R4]:L1031-L1041`；`[S4]:L13` |
| 18 相位 | 週金融 W0–W8（9）+日金融 D0–D8（9）=18 | 金融時鐘軸；不是工程 18 個 Phase、不是 Pipeline 12 步 | `[R4]:L1043-L1048`；`[S4]:L92` |
| 101 ICT/SMC | 35 Objects +28 Modules +19 Workflows +19 Grammars =101；35 vs 34 仍有 CR | 不是 101 個服務；35 物件表與舊 34-row 差額未閉；語法/流程 ID 不等於下單權 | `[R4]:L90,L858-L963`；`[S4]:L792-L793` |
| 42 MS-CEP | 7 關係 ×6 Fitness =42 觀測原子，各有 Measure/Window/POS/NEG | 不是 42 個服務；每格需獨立 OOS/成本/負例，不能以總分代填 | `[R4]:L91,L983-L988` |
| 17 技術區塊 | Native Host、Coding Executor、Spec/PI/PD、Skill/TDD… Supply/Scale | 是選型責任區塊，不是 17 個部署；與 440 不可相加 | `[R4]:L178-L200,L1819-L1823` |
| 440 技術身份 | ECP43 + NOBJ24 + DCCF62 + GLOBAL257 + TOOL54 =440；來自不同 namespace/決策表 | 不是 440 個依賴或安裝；不可把同名工具當同一 ID 或全部採用 | `[R4]:L88,L2323-L2327`；`[S4]:L327` |
| 513 DOC17 Admission | 43+24+62+257+73 Workflow Route+54 TOOL=513 個准入身份 | 不是 513 套工具；不可與 440 相減推定缺件（440+73=513） | `[R4]:L89,L2764` |
| 54 Golden | GOLD-D17-TECH-001..054，各具 POS/NEG/EDGE/SEC/Oracle | 不是 54 個工具；Runner/Case Registry 未綁 | `[R4]:L2766,L4267,L6456` |
| 378 Tool×Kind | 54 ×7 Primary Kinds =378 適用性/差異裁決 | 不是 378 種已安裝；N/A 不是未提供，也不刪 | `[R4]:L3365,L4267` |
| 50 DecisionAtoms | 原 DOC-29 的 50 個 OwnerDecision/Disposition（REQ-D-011..105 等） | 不是 50 個新決策；Owner 未裁決仍 OPEN，AI 不能關閉 | `[R4]:L98,L1417-L1422,L6225-L6235`；`[S4]:L1365-L1418` |
| 34 Legacy PI/PD | 18 PI +16 PD 的舊過渡包 | 不是 34 個新服務或已轉移；先 Shadow/Parity/OwnerAdoption 再 Archive；SBL U04 不自動移轉 34 包 | `[R4]:L1473-L1478,L5082-L5085`；`[PIPD]:L2344` |
| 40 Findings（原四階段） | 四階段 r1 審計 A-01..A-40 的原 findings | 不等於 r4 的 A01–A40，也不等於 36 個歷史 repair code、16 個產品 F01–F16 | `[R4]:L1513-L1516`；`[S4]:L1459-L1504`；`[R4]:L6174-L6220` |
| 36 historical repair codes | 上游修補記錄候選 `AUDIT-REPAIR::F-01..F-36` | 不是產品 F01–F16，也不能因同尾數對應；原 Owner/Reader 未綁 | `[R4]:L1540-L1541`；`[S4]:L1540-L1580` |
| 37 / 43 WP | 37 SQS_UPGRADE W0–W6 WPs；43 L1_MASTER WP00–WP42 WPs | 不同 namespace，需多對多 Crosswalk，不是已完成工作包數 | `[R4]:L97,L257-L273,L614`；`[S4]:L84-L92` |
| 231 Crosswalk | SQS Native199 對 SWOF 7K 的 231 條投影/Applicability 關係 | 不可把 199+231=430 當功能數；交叉映射不是新 231 實體 | `[K7]:L20,L452`；`[R4]:L1433,L5078` |

### 4.3 不可降級與未閉合 CR

- **HARD 不得降 OPTIONAL**：`[R4]:L204-L206,L1848,L6223` 明列 HARD→OPTIONAL、FORBIDDEN→ALLOWED 為硬拒收；MLflow/Qlib/OTel 等 Requiredness 差異需原 Owner 裁決，不能由新 17 區表自行降級（`CR-MLFLOW-QLIB-REQUIREDNESS`）。
- **原 ID/NEG/Polarity/Owner/SourceSHA/Oracle 不得重編或刪除**：完整 30 DOC 以 source-bound active projection 保留，N/A 要原 Owner 理由，`MISSING` 要 CR；DOC05 35/34、DOC07 CH18/19 H2/H1、ProductRoot original ID 未重現等維持 CR_OPEN。`[R4]:L504-L541,L6223,L6852-L6858`。
- **ProductRoot exact ID 未綁**：199 中 PRODUCT 1 列 `ORIGINAL_ID_UNBOUND`，狀態 `SOURCE_PRODUCT_ROOT_NOT_ID_REPRODUCED`，不得自造 ID。`[R4]:L1613-L1617,L6180-L6182`。
- **Five Clocks 欄位未對齊（另列 §8）**：R3 不能作為 Phase 1 所指 FSDT DOC-06 canonical clocks 的 alias 仲裁；仍需 FSDT Owner 明文映射。

---

## 5. PH00 Foundation／FHS 消費者與 SWOF Shared Ports

### 5.1 PH00 Foundation Fit 的最小充分契約

- **身份**：`SST-P0-FOUNDATION-FIT`，不是金融產品 Edition，也不是 GENIE PH00；它吸收舊技術 `PH-00` 的 Source/Repo/Crosswalk 前置功能，但保留原身分與 CH 內容。`[SOL]:L227-L230`；`[R4]:L54,L261-L263`。
- **輸入**：FHS vNEXT L0/L1/L2 當期設計文字、SQS 預期 Repo/Host、原 SBL PIPD、Fabric Policy、HGK Original Reader 的 Capability Locator。**輸出**：FoundationConsumerManifest、SourceAuthorityRouting、HostCapabilityQualificationMatrix、PhaseDependencyManifest、CrossProjectACKLedger、NoFit/Fallback。`[SOL]:L228-L230`。
- **每筆具名能力欄位**：`original_capability_id, producer, original_consumer, source_sha, abi_version, owner, required_scope, host, effect_class, foundation_gate, actual_evidence_ref, fallback, first_fail, expiry/currentness`。`[SOL]:L232`。
- **F0–F3 成熟度**：F0 DESIGN（SQS 上位設計、唯讀 Source、差額）；F1 BINDING（原 Writer/Reader/Source/Repo/ABI 具名綁定，B 的 Preflight 候選）；F2 NATIVE_SLICE（原 HGK Issuer/Effect/WorkID/WorldRaw/受影 Reader）；F3 EXTENDED/RELEASE（跨 Host/SRE/Checker/Publisher 原收據）。只阻斷需要該級證據的受影 B/Effect，READ 與獨立 DRAFT 不因高風險 OPS/Release HOLD 而全域停工。`[SOL]:L234-L241`。
- **缺證狀態**：`FOUNDATION_UNBOUND / FHS_PORT_UNBOUND / FOUNDATION_CONSUMER_HOLD`；FHS 高級 Gate 未合格只影響該能力/具名 B，SQS PH01 不要求 FHS W0–W4 全部完成。`[R4]:L54,L130-L140,L5700`。

### 5.2 FHS 在 R3 的實際角色（已證／未證）

| 問題 | R3 證據與判定 | Locator |
|---|---|---|
| FHS 是產品基座嗎？ | 否。`Fabric/INTEGRATION/FHS` 是 `NAVIGATION_ONLY` source route，不在 Runtime 執行鏈中授權；PH00 只是具名 capacity consumer 設計視圖，非發行版 | `[PIPD]:L140`；`[S4]:L25,L60,L75`；`[R4]:L54` |
| FHS 已實作嗎？ | 沒有 R3 證據。FHS 原始設計自標 `local_native_e2e: NOT_RUN`、`independent_checker: NOT_RUN`；R4 只重算 bytes SHA，不是原 Reader 接受 | `[PIPD]:L141`；`[R4]:L29,L5483` |
| FHS Owner 核准了嗎？ | 沒有。`source_state=PROPOSED_NOT_OWNER_RATIFIED`；`effect_permission=NONE`；R4 將五 Seam/149 Child/39 Gate 未由 SQS 原 Reader 核列 CR-FHS-ORIGINAL-ABI | `[S4]:L25`；`[R4]:L6223,L6231` |
| FHS Consumer 已綁定了嗎？ | 未綁。原 Schema `$id`、版本、Reader ACK 未取得前一律 `ABI_BIND_HOLD`；S1/S2 不可由 SQS PLP 自行代寫 PI/PD/ECP；必須原 Consumer 可解析 TypedRef | `[R4]:L5483,L5495-L5508` |
| FHS S1–S5 是什麼？ | 五 Typed Seams：S1 Source/Intent/Profile→PI；S2 PI→PD/ECP/TQAEP；S3 PLAN/Policy→HGK Admission；S4 Work→Hermes/Codex→World；S5 Raw/Oracle→Checker/Publisher | `[R4]:L5485-L5508` |
| FHS L1/L2 的 149 Child、39 Gate 是否全搬？ | 否。SQS 准入預設 `NOT_AUTO_APPLICABLE`，只有 SQS 某 PH 原 Requirement 與真 FHS Producer/ABI 同時對應才加入 SQS_FHS_CONSUMER_MAP；39 ModeGate 多為 `HOLD_NOT_OBSERVED`，有 F（DENY）規則不得繞過 | `[R4]:L5510-L5512,L6806-L6850` |
| FHS 五 Seam 與 Phase 1 七根是否同一物？ | 無 R3 證據。R3 全 65 檔無「七根」字面；七根是 R6 11-21 後續工程硬依賴 Exit 軸。五 Seam 是 ABI 接線軸；兩軸不能互認或互關 | 本 lane 掃描；`[R4]:L5485-L5508`；`[P1]:L457-L464,L681` |
| FHS/GENIE 原始 bytes 是否已核？ | R4 L29 說容器實際可讀並重算 SHA；但 CR19 又說四上游附件 bytes 無法本地 SHA 核對，R4 內部不一致需 Main/Owner 校正；即便有 SHA 也不到原 Reader ACK | `[R4]:L29,L6349` vs `[R4]:L5483` |

**結論**：R3 中 FHS 的實際角色是「**導航／參考來源 + 可選、具名能力消費設計 + 五 Typed Seam ABI 候選**」，不是已實作、已 Owner 核准、已 Consumer 綁定、或可繞過 Runtime 的基座。Phase 1 的「FHS 七根」是其依據較晚 R6 文件所建工程 Exit 清單，與 R3 五 Seam 必須列在 ConflictLedger 的兩欄，不可用單一「FHS PASS/NOT RUN」蓋掉。

### 5.3 SWOF 八 Shared Ports：官方表與 r4 內部衝突

`[R4]:L1098-L1110`（同 `[S4]:L991-L1002`）列八個 PIPD DOC-14 CH29 的 Typed Ports，共同效果只許 `NONE`，S1/S2 零 Shared 依賴，S3/S4 方可按原 Producer+Consumer 綁定；Receiver 需原 ACL/epoch/asof，且 payload 內任何 human_approval/risk_clearance/broker_fill/order_action 一律 NACK。`[S4]:L992`。

| Port | 官方名稱／方向（官方表） | 用途／效果 |
|---|---|---|
| `SW-01` | FinancialDecisionProjection：`SQS_FINANCE` → `SWOF_CAPABILITY_READER`（SQS_TO_SWOF） | 去識別研究結論；保留 `no_trade` 與 `financial_decision_status`；effect NONE |
| `SW-02` | CapabilityResultEnvelope：`SWOF_KNOWLEDGE` → `SQS_FINANCE_READER`（SWOF_TO_SQS） | 工具/候選證據、citations、validation_scope、known_at；不取代金融 oracle |
| `SW-03` | BoundedTaskExchange：`SQS_BOUNDARY_GATE` → `SWOF_TASK_DESK`（REQUEST/RESPONSE） | 有 deadline/budget 的 task request/reply；不建立新 Issuer |
| `SW-04` | RiskSummaryProjection：`R09_RISK_AUTHORITY` → `SWOF_RISK_SUMMARY_READER`（SQS_TO_SWOF） | 原 R09 veto 類型摘要；Shared 不可改 veto |
| `SW-05` | ScreenObservationEnvelope：`FABRIC_FDA_OBSERVATION` → `SQS_SCREEN_READER`（FABRIC_TO_SQS） | XQ/FDA 唯讀畫面觀測；GUI ACK 不可升 BrokerFill |
| `SW-06` | DomainOracleProjection：`SQS_DOMAIN_ORACLE` → `PIPD_VERIFICATION_READER`（SQS_TO_PIPD） | Domain oracle/synthetic fixture expectation；非 R16 qualified receipt |
| `SW-07` | ContractHandoffEnvelope：`PIPD_RECEIVER_CONTRACT` → `SQS_CONTRACT_READER`（PIPD_TO_SQS） | PI/PD/Admission 唯讀交接；保留 effect_prohibited，handoff 非 execution permit |
| `SW-08` | ExternalFactProjection：`SQS_EXTERNAL_RECONCILIATION` → `SWOF_EXTERNAL_FACT_READER`（SQS_TO_SWOF） | R13 已對帳券商事實摘要；不可當 original BoR 寫入或新金融權限 |

**重要衝突（R4 內部）**：`[R4]:L5764-L5777 §09.4` 卻把 SW-01..08 另外命名為「ABI `$id`/Version/SourceSHA/RightsEpoch、DatasetVersion/FiveClock、MethodVariant/Consumer ABI、Research Trial/Cost/OOS、Knowledge/Provenance、Scenario/Explain read、Stop/Resume trace、Ops/Observability read」，並在同一表後自標「作者端候選分配，非原 SWOF 上游逐 Port ABI 定義…未獲 Original Reader 確認前 `UNVERIFIED_PORT_MAPPING / SWOF_OFF`」。本 lane 判定：
- §3.16／四階段 r2 的官方表（來自 PIPD DOC-14 CH29）優先作需求追索；
- §09.4 只能列為待裁作者候選，不能實作，也不得覆蓋 Phase 1 `[P1]:L433-L455` 與 R3 §3.16 的官方名稱；
- 在 Owner/Original Reader 給新 mapping 前，任何 SWOF port 均維持 `SWOF_OFF / UNVERIFIED_PORT_MAPPING`；S3/S4 也不得用未證 port 當 Shared 增益依據。

**SWOF_OFF 第一等模式**：PH03/PH04 才可選擇性接 SWOF Shared Ports；S1/S2 零 Shared 依賴；SQS standalone 與 PH01 不受阻；`SWOF_PORT_UNBOUND` 只降受影 B，保留 `LOCAL_BASELINE_ONLY`。`[R4]:L57,L326,L482,L5764-L5777`。

### 5.4 AES 全棧承接 FHS/SWOF 的邊界（INFERENCE，不是 R3 事實）

R3 全文無 AES/CKRS/PA-ASES，以下為依 Phase 1 架構與 R3 需要的工程映射（`claims.json U3-C68–C71`）：

- **FHS navigator → 不需要 FHS Runtime**：以 AES Goal/Plan contract + CKRS SourceManifest 記錄 FHS 能力引用與原 Consumer ACK 狀態；缺 ACK 即 `ABI_BIND_HOLD`。只讀引用，不建立 FHS 第二導航/Issuer。
- **FHS S1–S5**：S1/S2 保留原 SBL PIPD Writer/Reader，AES 只傳 `Goal/PlanRevision/SourceBoundRequirement` 與 vulnerable checks；S3 的 Grant/Lease 只作原 HGK Issuer 的鏡像投影，不自行發 Grant；S4 用 LaneMatrix/隔離 worktree/EffectAttempt/WorldRaw 接管 Worker 執行可見性；S5 由 CKRS evidence/challenge/acceptance 候選分流，原 R16/R18 仍是正式 check/publish。
- **Phase 1 的 FHS 七根**：針對更晚 R6 軸另建 AES 對應表：startup→Goal/Brief、build→TRC/toolchain、CI→Verification JIT＋Acceptance receipt、profile→LaneMatrix/disjoint worktree、runtime→single native scheduler + dynamic DAG、GENIE→CKRS read-only handoff/ProviderOFF、DEV-admission→PlanRevision/Grant/Lease/EffectAttempt readback。此表 **不覆蓋** R3 五 Seam；兩表並列並由 Owner 裁是不同軸。
- **SWOF 八 Ports**：以 CKRS read-only evidence envelope / report / manifest / handoff 投影承載，各 port 只作資料契約與驗證節點；effect 永遠 NONE；不含 R09 veto 寫入、R13 broker fact 生成、R00 human approval、R16/R18 簽核。SWOF/SWNDF shared knowledge 需求降為既有 SQS Knowledge/Provenance Kernel + CKRS source-bound retrieval/manifest（R3 已列 SQLite FTS5/BM25 作候選），不重建 SWOF Runtime。
- **不可製造第二 orchestrator**：AES 是控制契約/唯讀證據平面，不是 daemon scheduler／queue；真正派工仍只能有一個 active dispatcher（依部署由原 Hermes v0.23.1 或 native Codex/受權 Runner 擔任）；若兩者同時 ACTIVE，需 `DUAL_DISPATCHER_DENY` 的 ADR。此命題須在 Phase 2 正式架構和 Owner CR 中明寫。

---

## 6. WnM／B 與 Pipeline／Effect 契約

### 6.1 唯一產包鏈與主寫邊界

`[R4]:L233-L255`、`[SOL]:L345-L376`：

```text
總藍圖（產品使命/NonGoals）
  └─ PLP 藍圖（Authority/Architecture/Program/Protocol）
      └─ 全階段藍圖（PH00；PH01–04；BL/Parent+Delta/DAG）
          ├─ SST-P0 Foundation Consumer（不發版）
          ├─ PH01 Blueprint → PH01 Master → PH01 全波次藍圖
          │    └─ Ready Wave 的 WnM（唯一 W 級主包）
          │         ├─ Wn-B0 小包／Wn-B1...
          │         └─ ...
          └─ PH02–PH04 同樣以 Parent+Delta / ReadySet 展開
```

- **唯一主寫**：總藍圖寫產品全貌；PLP 寫資料/方法邊界；全階段寫 BL/PH DAG；PH Master 寫該期產品＋DEV/OPS/TQAEP 上位契約；PH 全波次寫所有 W 的 FUO/DAG/Requiredness；WnM 是完整 W 唯一作者主包；B 才供 Hermes 最小受限執行輸入。**不另產出與 WM 重複的無 M `Wn` 大文**。`[R4]:L255`。
- **作者端不是 Canonical**：`SST.PLP.WAVE.PREVIEW@1`、`SST.PLP.BATCH.PREVIEW@1` 是作者端 Sidecar，不冒 `SBL.PI/PD/ECP/TQAEP` 原 `$id`，不發 HGK Permit；正式採用要原 Reader/Consumer 接收、同 Scope/Host/PolicyEpoch 重新綁定。`[R4]:L365,L411`；`[SOL]:L620`。
- **WnM 六項最低負責**（`[R4]:L275-L284`）：
  1. identity/revision/subject/phase/baseline/FUO/ParentDelta/NonGoals/ SourceManifestSHA/Owner；
  2. 全波 Requirement 分母：每個 Original ID/ACC/NEG/Case 派唯一/多個 B、由 W-level Oracle 接收、或具名 `NOT_APPLICABLE+Owner證據`；未處置 `TRACE_HOLD`；
  3. 架構差額、Repo/Host/ABI/SourceRights/Effect/Permission/Owner、Frontier/ReadySet、原 WP crosswalk；
  4. Batch Registry（B ID/Owner/WriteSet/Effect/ECP_INTENT/Local Test/Return/Dependencies/FailureRadius/Source Ref/Status）；
  5. W 跨 B Oracle、金融/工程 E2E、原 Reader ACK/NACK/WorldRaw/Checker 接收；**全 B Done 不自動 W PASS**；
  6. Stop/Resume、UNKNOWN reconcile、受影 requalification、Rollback、Publisher Gate、最後可逆 Exit。
- W 狀態：`REGISTERED→DESIGN_READY→BATCHES_READY→LOCAL_EXECUTION_ELIGIBLE→BATCH_RETURNED→W_INTEGRATION_TESTED→ORIGINAL_CHECKER_QUALIFIED→RELEASE_DECIDED`。不同層不同證據，不能用單一 Boolean done；缺原 Checker/ECP 最遠只能 `AUTHOR_WAVE_DESIGN_READY` 或 `LOCAL_STATIC_TESTED`。`[R4]:L284`。

### 6.2 B 的正式定義、約束與為何要 B

- **公式**：`B ≔（單一 FUO 或不可拆分 Outcome） ∩（單一 Owner/Effect/Permission/WriteSet/Repo/Oracle/Recovery）`。每 W **必評估**批次；小型/不可分割可 1 B（不建形式空 B），一般從 2 批起步，多獨立效果可 3–6 批，超過 6 批先考慮重拆 W；全部數字為 `PROPOSED`，不是最優證明。`[R4]:L288`。
- **不可拆/不可平行**：不得拆開需 atomicity/Exactly-once 的 Broker 效果；每 B 需獨立 Effect/Permission，READ 與 FIN_ORDER 不能共掛；並行要求 `WriteSet∩=∅`、Repo/Host/DB/Session/Lease/World consumer 互不干涉，否則串行；Batch 只擁有局部 POS/NEG，W 整合負例與 W-only oracle 不得遺漏；小批可在 WM Registry 表達 Blueprint+單一 Control Card，複雜/高風險才展開獨立 B Blueprint；B 編製後 SourceSHA/RepoHEAD/PolicyEpoch 變更只重編受影 cone 與後繼。`[R4]:L290-L294`。
- **為何要 B**：原 W 包過大造成 Agent context/token 重讀負擔；B 使每次 Worker 只讀必要 SourceSlice + WM Parent + 真 Repo/Host readback，保留完整 Rights/R09/Permission/NEG 可追，且效果/回滾半徑小；不是為了多產文件或新增治理。`[R4]:L611,L5717`；`[SOL]:L114-L116,L637`。方案 r1 的 2k–4k B 卡 token 是非強制目標，不能截斷安全條款；總 token、重讀量、整合成本仍需實測。`[SOL]:L637,L847`。
- **B Control Card 最低欄位**：`WorkRef/Goal/JTBD/FUO/Subject/OriginalID/SourceSHA/ParentSHA/Source Rights/Repo/Host/Effect/Permission/Original Receiver/ABI/Runner/WriteSet/Preimage/Runbook/POS/NEG/EDGE/SEC/WorldRaw/Failure Radius/Idempotency/Retry/Timeout/Lease/Fence/Cost/Stop/Resume/Compensate/Checker/Publisher`；無真 `HEAD,HostID,PolicyEpoch` 不能填猜測值。`[R4]:L415`。
- **B 生命週期**（`[R4]:L417-L425`）：Planned（作者草稿）→Static reviewed（作者靜態一致）→Bound candidate（真 HEAD/ACL/Host/PIPD Reader，只到 Ready for preflight）→Admitted（原 HGK WorkOrder+Original ECP，`ORIGINAL_ADMITTED`）→Executed（真 Runner/OperationID/Raw，`EFFECT_OBSERVED`）→Checked（同 Candidate/Host/Epoch 原 R16 receipt，`INDEPENDENT_QUALIFIED`）→Published/Withdrawn（原 R18，`RELEASED/ROLLED_BACK`）。每層可聲稱與不可聲稱必須分列；`ECP INTENT` 不是 Permit。
- **BatchReturn 最低欄位**：`batch_id, source_sha, candidate_sha, actual_repo_head, effect_id, raw_output_sha, observed_first_fail, original_consumer_ack, checker_receipt_ref_or_null, rollback_readback, timestamp`。全部 RequiredBatchSet 回傳且 W-level IntegrationOracleSet 通過仍只到 `W_INTEGRATION_TESTED`；跨 B broker facts/rights/veto 不一致，W 不通過。`[R4]:L429`。
- **最小 ReadSet**：只含當前 B + 適用 WM Parent + Pinned Original SourceSlice + 必要的真 Repo/Host Readback；長文不進日常 context；SourceSlice 過期停該 B，不重讀已完成 sibling。`[R4]:L5717`。

### 6.3 Pipeline（Native 施工十二步 N00–N11）

`[R4]:L433-L450` 定義 12 步，每一步都要原 Source/Reader/Effect/Issuer/World Raw/Checker/Publisher：

| 步 | 名稱 | 核心控制與拒收 |
|---|---|---|
| N00 | Source Intake | Goal+Scope+SourceLocator→原 PIPD Route；缺 ACL/SHA/OriginalRequirement→`INTENT_HOLD` |
| N01 | SourceFreeze | 本地 SHA≠原 Owner 語義核簽→`SOURCE_FREEZE_HOLD`；只讀可續 |
| N02 | TPM 三 SPEC | Product/Architecture/Program+ACC/NEG/FUO→原 SBL Product Reader；丟條`SEMANTIC_LOSS` |
| N03 | PI Compile | IntentCard+ProfileBinding→SBL 原 `integrations/pipd/`；Sidecar 冒 Canonical`CANON_HOLD` |
| N04 | PD LateBind | 原 PI+真 Repo Root/HEAD/ACL/WriteSet/Preimage→原 RepoReader；stale/PathEscape→`REPO_STALE` |
| N05 | ECP Effect | OperationType Registry+Pre/Post/Owner/Scope→原 ECP Writer；未知`EFFECT_HOLD` |
| N06 | Original Issuer | WorkID/CandidateSHA/Scope/Host/PolicyEpoch→HGK；Prompt 自稱 Grant→`GRANT_DENY` |
| N07 | Hermes Load | v0.23.1/HostID/Binary SHA/PID/Gateway/Profile 之 ActualServed；只有 Tag→`HOST_PENDING` |
| N08 | Execute B | 原 Runner+WorkOrder/Idempotency/Lease；真 Diff/Test/OperationID/Raw；越界`WRITESET_DENY` |
| N09 | World Reconcile | 原 Repo/Service/FDA/Broker Readback；UNKNOWN 永不盲重試 |
| N10 | TQAEP／W Gate | POS/NEG/EDGE/SEC+跨 B 整合+原 R16；同 Candidate/Host/Epoch 原收據 |
| N11 | Publish / Withdraw | 原 R18/Publisher+rollback；CI/GH PR 不算，失敗保 LastGood |

金融另有 `FIN00–FIN06`（Rights/RuleCalendar→FiveClocks/ClosedBar→Weekly/Daily ordered→ICT Setup/Scenario→R09 VETO→Paper/Replay→Report & UX），不允許 ENG ECP 授權 `FIN_ORDER`；非 Live MVP 的合法 `NO_TRADE` 是正確 Output，不是失敗。`[R4]:L450`。

### 6.4 Effect／Permission 矩陣與回退

`[R4]:L452-L465,L5721-L5731`：

| Effect | 可直接自動嗎？ | 原權限／必要證據 | UNKNOWN／回退 |
|---|---|---|---|
| `READ/SEARCH` | 有合法 ACL/Purpose 可讀 | 原 Source/Rights Reader、SourceSHA | 撤權→DENY/Redact/Index TTL 清除 |
| `DESIGN/DRAFT` | 隔離 root 可寫候選 | 原產品 Owner、DraftRoot、No External Effect | 刪草稿或還原 Snapshot，不冒 Canonical |
| `LOCAL_TEST` | 有效沙盒/Policy 下可執行 | 限 Resource/Network/Process、原 Runner | 無 Raw→HOLD，不拿 test log 當 World |
| `DEV_WRITE` | **否，除非原 HGK 准入** | 真 Git Root/HEAD/ACL/Preimage/Exact WriteSet/ECP | 原 Repo Reader Verify→Rollback commit；不跨庫假原子 |
| `CROSS_REPO_DEV` | **否，分庫兩次准入** | 每庫自己 HEAD/Owner/Scope + split PR | Partial commit→停止後庫/順序 receipt/補償 |
| `OPS_SERVICE` | **否，需原 Host Grant** | HostID/PID/SID/Service ABI/Lease/Fence | 原 Service WorldReader Reconcile；不能用 git revert |
| `FDA_GUI/XQ_XS` | **否，按七 effect slot** | 原 Fabric FDA Router+Build/SKU/Session/Lease/Risk | focus/selector drift→READ_ONLY STOP；Broker Fact R13 |
| `USER_DATA` | **否，先真 Consent** | Purpose/Expiry/Privacy/Lawful Reader | 撤權→停止/清理/有界補償 |
| `FIN_ORDER` | **預設 DENY，本輪施工全部禁用** | R09 veto+R00 真人+R13 券商真相+原金融 ECP | UNKNOWN 先查原 Broker BoR，不可重派；`FIN_ORDER=DENY/NO_TRADE` |
| `RELEASE` | **否，原 Publisher only** | 原 R16 receipt/R18 approval/Source+Candidate SHA | 無 Publisher→`NOT_RELEASED`，保留 LastGood |

**事件與受影重驗**：SourceSHA 變更→影響 B/後繼重驗；Rights 撤權→拒絕舊索引、Redact/withhold；PIT future→`LOOKAHEAD_REJECT`；R09 veto→`FIN_DENY`；RepoHEAD drift→`REPO_STALE`；UNKNOWN→`UNKNOWN_EFFECT_HOLD`；Checker missing→`INDEPENDENT_PENDING`；Publisher missing→`NOT_RELEASED`；SWOF port unbind→`SHARED_PARITY_PENDING/LOCAL_BASELINE_ONLY`；Legacy parity fail→`MIGRATION_HOLD`。只失效受影 cone，不搞全域重新蓋章。`[R4]:L467-L491`。

**回退分四域**（`[R4]:L598-L600,L5783-L5785`）：文書撤回作者版本回上一固定 SHA（r4 對回 r3 原正文/附錄整組）；DEV 用真 Git preimage/commit/revert+build/test replay；OPS/XQ 用原 Host Session/Lease/WorldRaw 補償，不可只 git revert；金融/Release 由原 R09/R00/R13/Publisher 外部事實與撤回；34 Legacy 未 Owner adoption 不可 archive。

### 6.5 AES 全棧／全內鏈承接 WnM/B 而不製造第二 orchestrator（INFERENCE）

依 Phase 1 `[P1]:L549-L568` 的目標架構，並以 R3 的 no-second-stack 為硬約束，建議：

1. **控制契約而非新 Runtime**：AES `GoalBinding → PlanRevision(CAS) → LaneMatrix → HostReceipt` 作為 WnM/B 的 planning control projection；`DispatchTicket / ExecutionGrant / LaneLease / EffectAttempt / RoundGuard` 只表達 B 的 effect 邊界、運行前後可驗證狀態與停止/重試上限。CKRS 0.7.0 以 JIT research、source/evidence/challenge、manifest 負責唯讀證據與交付清單。`[P1]:L555-L564`；`[R4]:L40,L255,L415-L429`。
2. **唯一 active scheduler**：本機/本專案只能有一個 active dispatcher（R3 的 Hermes v0.23.1 native scheduler，或 Phase 1 所提 native Codex；二者不得同時為 active scheduler）。AES 只把 Plan/ReadySet/DAG 投影為 ticket，不啟第二 Queue/Kanban/DB/scheduler；CKRS JIT 只讀不派工。若原 Hermes 不可用，照 R3/Phase 1 降級為 Direct/Read-only Draft 或另一個 Owner 核准的單一 native runner，不得自動雙跑。`[R4]:L40,L165-L176,L545-L546`；`[P1]:L555-L568`。
3. **一 B 一 ticket，一 W 一 PlanRevision**：以 AES `PlanRevision(CAS)` 保存 WM Parent SHA、Wave FUO、Requirement Coverage、Batch Registry/DAG、ReadSet 與 Receiver；每個 B 映射唯一 ticket/lease；保留四種身份 `PLPBatchID`、`HGKWorkID`、`HermesTaskID`、`OperationID` 的映射與不可重編規則（`[SOL]:L269-L276`）。Task Done/Card Done 不得關 W gate；EffectAttempt/UNKNOWN 必須回原 World Reader。
4. **效果與證據分離**：`FIN_ORDER`、`RELEASE`、`R09`、`R00`、`R13` 永不交給 AES/CKRS 寫；AES receipt 與 CKRS manifest 只是 event/evidence projection，不是原 R16 Receipt 或 R18 Approval。`[R4]:L452-L465,L5729`。
5. **動態 DAG**：R3 ReadySet 以 Source/rights/owner/applicability/前置 result/Consumer ABI/Repo/Host/Issuer/PolicyEpoch/rollback/TQAEP 判定；AES dynamic DAG 只能依同一條件展開或停止受影 B，變更時做 affected-only requalification，不重掃未受影 sibling。`[R4]:L355-L359,L491`。

---

## 7. 升級意圖／需求／痛點／目標增量／技術選型

### 7.1 四輪用戶原意與 R3 落地條款

`[SOL]:L110-L121` 將需求寫成可檢查條款：

| 用戶升級原意 | R3 工程落地 | 可檢查結果 |
|---|---|---|
| W 包太大、Agent 讀取/Token 負擔重 | WM 聚合整波；B 按需讀受影 Source Slice | 同 FUO 的單次 Context、總 Tokens、重讀量可量測（尚待 Pilot） |
| 每 W 用 B 細化、避免過度治理 | 每 W 必評估；預設 2，允許 1／3–6／更多 | B 有可驗證成果、沒有空 B；可用 1B 時不硬湊第二 B |
| 總藍圖→PLP→四 PH→全波次→WM→B | 各層單一主寫、Parent+Delta、標準檔名 | 任一 Requirement 可追到 PH→WM→B 或 WM-only Oracle |
| B 可供本地 Hermes 施工 | B 有最小 Source/Repo/ECP/TQAEP/Recovery 接線 | 原 Reader/Issuer 接受才進 Native，不用文檔自評 Grant |
| FHS vNEXT 與 GENIE 進入上游 | PH00 Foundation Consumer，依真 Capability Gate | 不要求 FHS 全部 W 完工才允 SQS READ/DRAFT |
| SWOF 選 Hermes v0.23.1 與 Native-first | 新版 VersionPin+Profiles/Kanban/Delegation/Swarm Fit | 功能與真 Host 版本/Policy/Worker Readback 對應 |
| 不重造外部成熟輪子 | 17 技術區塊 Search-before-build、Fit/Gap、NoFit/Exit | 具名 Need 才新增 Tool/Service |
| 不升級 SQS 基建而迷失產品 | 保金融 FUO、五 Kernel、18 BASE、雙 E2E | 金融 Paper/Replay 與工程 Native 各自通過 |

另有 **F01–F16 不可刪產品功能**（啟用、Rights、FiveClocks、TWSE/TPEx、Context/Universe、ICT/SMC、Setup/Scenario、R09、Paper/Replay、Report、ENG Native、SWOF Shared、Method synergy、Durable、XQ/XS、Operate/Release）；`[R4]:L60-L81` 說明它們是產品 FUO 覆蓋追蹤，不是 UI 畫面已載入或每期已 Release。`[R4]:L1395-L1400` 另記 S1 F01–F11、S3 首次 F12–F14、S4 首次 F15–F16，S2 可提前實作但不偷改正式 BL 身份。

### 7.2 根因與痛點 → R3 修補

`[SOL]:L123-L133` 與 `[R4]:L602-L612` 的根因鏈可整理為：

| 痛點／根因 | 症狀 | R3 升級修補 | 殘留未證 |
|---|---|---|---|
| 規格複製 | PROJ/PH/W/B 重複大段 ECP/DOC，Token 膨脹 | 各層單一主寫、Parent+Delta、精確 Source Locator、少有重複 W 正文 | Source 過期需 Currentness Gate；Token 節省未實測 |
| Wave 名稱碰撞 | 新 W0、舊 W0、金融 W0、FHS W0 混淆 | Namespaced WorkID+Crosswalk，保留 original_axis | 原 Reader 尚未接受新版 ID 投影 |
| 層級過早定案 | 遠期 Repo/Host/版本在設計期被寫死 | 全域 FUO 與 DAG 先定；ReadySet 晚綁；只細化 Ready W/B | 需 Owner 維護受影變更與回退 |
| 工具過多/分母膨脹 | 440/513 被誤認全裝；199 被當服務數 | 逐 ID Need→Existing→Fit/Gap→Admit→Exit；正交母數與無服務膨脹 | 440/513/54/378 全未原 Reader 准入 |
| Hermes 版本差額 | 舊 0.22.5 設計與 0.23.1 不一致 | VersionPin、Host Capability/SourceReadSet、逐入口 ActualServed 測試 | Windows Store/EXE/CLI/Gateway 差；未探測 |
| 文件完成假當驗收 | Editor PASS/Worker Done 被當合格 | Source-bound Evidence Ladder、原 Reader/Owner、WorldRaw、R16/R18 分權 | 全部真證仍缺；僅作者端 |
| 金融/DEV Effect 混用 | Agent、GUI、Shared 過度擴權 | Effect 分型、R09/R00、FDA 單 Router、UNKNOWN Reconcile、FIN_ORDER DENY | 真 Broker/R13/法規/Grant 未執行 |
| 過度治理拖垮 MVP | 重型 18 Gate/37 WP 壓垮單人 | Purpose scoped gate；只阻受影 B/Effect；低風險 READ/DRAFT 合法；B 粒度彈性 | Owner 要接受 scoped 模型及真 Pilot 成本 |
| R3 自身品質 | r3 把 199/440/513 等移到附錄、active 只剩摘要，Gate 假綠 | r4 將逐身份放回 active 正文；A01–A40 修補、SourceSpan/Case/原子守門、24 合成測試 | 原 U4/Reader 仍未簽；CR19 等文書不一致 |

### 7.3 17 技術區塊（R3 目標/候選，不等已安裝）

`[R4]:L178-L200`、`[SOL]:L287-L307`。以下只摘 R3 設計選擇；本 lane 未外網重驗版本、License、CVE 或 Windows 相容：

| # | 區塊 | R3 候選／既有優先 | AES/Phase 2 注意 |
|---:|---|---|---|
| 01 | Native Agent Host | Hermes v0.23.1 Desktop/CLI/Gateway（設計 Pin；舊 0.22.5 為歷史） | 只作單一 native scheduler/Host 候選；真 Installed/Loaded/ActualServed 未證 |
| 02 | Coding Executor | Codex CLI/SDK、受權 Repo Worktree | 真 HEAD/ACL/WriteSet/preimage/test/readback；模型名稱≠Executor |
| 03 | Spec/PI/PD | 原 SBL `integrations/pipd/`+sbl-tpm-sp；OpenSpec 2.0 僅候選 | 不建第二 PI/PD SSOT；OpenSpec 不取代 Canonical Writer |
| 04 | Skill/TDD | 原 pytest/Hypothesis/Ruff + Superpowers 受影子集 | 創作測試≠原獨立 Checker |
| 05 | Dependency/Schema | 原 Python/Pydantic/JSON Schema/uv | lock SHA/Windows ABI/Schema fixture；不擅升 XQ 相容版本 |
| 06 | Local State | 現有 SQLite WAL/FTS5；Hermes Kanban SQLite | 不建第二 Canonical Queue/State DB；Card Done 非 WorldDone |
| 07 | PIT Analytics | 現有 DuckDB/Parquet/Arrow | RightsEpoch/FiveClocks/PIT；DuckDB 格式升級需 shadow/rollback |
| 08 | Numeric/ETL | NumPy/SciPy、pandas；Polars/TA-Lib 有缺口再評估 | ICT 方法 Oracle 不由 TA-Lib 取代 |
| 09 | Research/Experiment | 原 FAR/AMSE/TrialRegistry；MLflow/Qlib 依 DOC17 Requiredness | HARD Requiredness 不降；不重建第二 Trial SSOT |
| 10 | Knowledge/Retrieval | 原 SWNDF+FTS5/BM25；Recall Need 才試向量 | 依用戶前提：SWNDF/SWOF 名稱只作需求，改以 SQS Knowledge Kernel+CKRS+FTS5；不預裝 GraphDB/Neo4j/Qdrant |
| 11 | UX/Chart | Hermes Desktop Plugin SDK+ReadModel；Lightweight Charts/Streamlit 唯讀備援 | S1 至少 V02/V05/V06/V08 真新手 FUO；Plugin 未 Loaded 即 `UX_NOT_QUALIFIED` |
| 12 | GitHub CI | GitHub Actions+lockfiles 或 full SHA pin | permissions read、受影 static/neg tests；CI green≠R16/Issuer |
| 13 | Agentic CI | gh-aw 僅候選唯讀 triage | 不自動 merge/ship/Release；一週成本 sample 未跑 |
| 14 | XQ/XS/FDA | 原 Fabric FDA Router+Lease+Build/SKU/Session | 7 effect slots 各自資格；GUI ACK≠BrokerFill；不可由 Hermes GUI 取代 FDA |
| 15 | Finance/Risk | 原 R02/R09/R00/R13 Broker BoR | `FIN_ORDER=DENY`；R09 veto 不可由模型/Shared/Swarm 覆寫 |
| 16 | Telemetry/SRE | 原 Journal+受限 OTel/trace | WorkID/CorrelationID、UNKNOWN reconcile、Crash Resume；不建第二 ops SSOT |
| 17 | Supply/Scale | GitHub/SBOM/OpenSSF Scorecard/SLSA 成熟選項 | 單機 Modular Monolith 優先；K8s/Redis/Kafka/Neo4j/Temporal/Restate 非預設 |

**對「以外部工具取代 SWOF/FHS」的含意**：R3 已列出上述 17 區的外部/既有工具候選；這些只是 R3 的設計目標或 SUPPORT 候選，非本 lane 已驗證或已安裝。依用戶要求，Phase 2 Main 可再以網路搜索現有外界工具補強，但必須保留本表之 Need/Owner/License/Version/Security/ProviderOFF/Exit 欄位與 `Selected≠Installed≠Loaded≠Invoked≠Qualified` 上限。`[R4]:L163,L180-L206,L5682-L5684`；`U3-C55–C56`。

### 7.4 目標與驗收增量

- **PH01 雙 FUO 是 MVP 最小合格出口**：一條真金融 Rights/PIT/R09/Paper/Report + 一條真受權 Repo/Test/Readback，各自有適用負例與原受權獨立驗收；FIN_ORDER 不在 MVP 默認效果。`[R4]:L320`。
- **PH02 的三個 S2 Gate**：`S2_CORE_OFFLINE`、`S2_XQ_QUALIFIED`、`S2_OVERALL` 分開；Core PASS 不能假裝 XQ Qualified 或 Full。`[R4]:L56,L326-L331`。
- **PH03 的 Shared ON/OFF 必須同資料/方法/權利/PIT/OOS/成本比較**；無量測差異不得宣稱改善；雙計 Evidence 拒收；`SWOF_OFF` 保持 SQS Core 可用。`[R4]:L333-L341,L482`。
- **PH04 的 Release 與 FIN Live 分離**：需要原 R16/R18、SRE/DR、Legacy/DR 等各自 effect 證明；完整版不自動券商 Live。`[R4]:L343-L351,L5729`。
- **TQAEP 設計現況**：`[R4]:L6237-L6323` 繼承 30 個 POS/NEG/EDGE/SEC 案例 + 20 個追加差額挑戰（合計 50 個設計案例）；每案需 `case_id, original_requirement_ids, source_sha256, scenario, fixture_sha, expected, observed, first_fail, world_raw_sha, runner_id, host_id, policy_epoch, checker_receipt_ref_or_null`；**沒有**原 TestRunner/Checker receipt，Expected 不是 Observed。另有本地 24 筆合成 gate fixture（real_world=0），只能證本地 static reject/accept 規則。`[R4]:L6239-L6245,L6363-L6365,L6402-L6405`。
- **真減負量測**：固定 SourceSHA/Host/Candidate/Scope 的相同 FUO 做完整 W vs WM+1/2/3B、單 Worker Kanban vs Swarm A/B Pilot；量 Context Input Tokens、W 總 Tokens、重讀 bytes、FirstFail/缺陷、NEG 漏檢、越界寫入、復原成本、Checker 返工、可重開報告；硬 Gate 先要求未授權效果=0、R09 bypass=0、原身份遺失=0，再談成本；數值目標由 Owner Pilot 前凍結，不能從未跑檔案捏造。`[R4]:L6321-L6323`；`[SOL]:L845-L847`。

---

## 8. 反證／衝突／HOLD

| 衝突／反證 | 證據 A | 證據 B | 判定與 Main 處理 |
|---|---|---|---|
| 全量正典宣稱 vs 作者端上限 | r4 有完整逐身份表、A01–A40 40/40 | frontmatter `AUTHOR_DESIGN_ONLY`、Reader ACK NOT_OBSERVED、Native/Independent NOT_RUN/Release NOT_GRANTED、protected effects FAIL-CLOSED | **HOLD**；只能稱作者端設計修補，不稱原 Reader/U4/實作/Release（`[R4]:L1-L23,L6484-L6486`） |
| SW-01..08 官方表 vs r4 §09.4 作者候選 | §3.16／四階段 r2 的官方 PIPD DOC14 CH29 名稱與方向 | §09.4 另一套 driver/semantic 命名，自標 `UNVERIFIED_PORT_MAPPING / SWOF_OFF` | **CR_OPEN**；官方表作需求追索，候選不得實作（`[R4]:L1098-L1110,L5764-L5777`） |
| FHS 五 Seam vs Phase 1 七根 | R3 五 Typed Seam S1–S5；R3 全文無「七根」 | R6 11-21 SST r2 七根為較晚工程 Exit 軸（Phase 1 引述） | **GAP/兩軸**；不可互相取代或關閉；交 Owner/Reader 定義 mapping（`[R4]:L5485-L5508`；`[P1]:L457-L464,L681`） |
| FHS bytes SHA L29 vs CR19 | L29 說 FHS L0/L1/L2 與 GENIE bytes 可讀且重算 SHA | CR19 L6349 說四上游附件 bytes 無法本地 SHA 核對 | **內部矛盾**；Main 需重跑 SHA 或更正 CR19；不管何者都不是 Reader ACK（`U3-C43`） |
| FHS 導航 vs 「現有 Shared Fabric」早期前提 | PIPD/四階段：FHS NAVIGATION_ONLY、effect_permission=NONE、Owner pending、local_native NOT_RUN | 早期 CROSS L7 說「SWOF 現有 Shared Fabric」；某 R3 段落以原 SWNDF 作 Writer | **早期設計假設**；依本任務前提 SWOF/FHS 未實作、無證，不作基座；只保留功能需求轉成 AES/CKRS（`U3-C39–C41,C66,C70`） |
| FiveClocks 欄位名稱 | R3 r4 L5739 `event_at/observed_at/available_at/known_at/decision_as_of` | Phase 1 引最新 ECP/FSDT：`event_time/observed_at/technical_ready_at/authorized_available_at/decision_time`（+order_time） | **HOLD**；R3 不關閉 alias/版本；AES adapter 不可自猜欄位，需 FSDT Owner 正式裁決（`[P1]:L677`；`U3-C57`） |
| 產品 PH 與舊技術 PH 撞名 | 新 PH01–04／PH00 Foundation | 舊 `PH-00..06`、GENIE PH00–03、FHS W0–W4、PIPD/SQS W0–W6 | **NAMESPACE_COLLISION**；CR02、跨多對多 crosswalk；不得字串等值（`[R4]:L257-L273,L614,L6331-L6334`） |
| BL-01S 身份 | 可做 PH02 方案、有 Core/XQ/Overall Gate | 未經原 Product Owner 核准，非第四正式 BL | **Proposed only**；不得 Release 或稱正式版（`U3-C07`；CR01 L6331） |
| ProductRoot 與身分 | 199 七類已列出 | PRODUCT 的 exact OriginalID 未重現，`ORIGINAL_ID_UNBOUND` | **CR-PRODUCT-ROOT-ID**；不得自造 ProductRoot（`[R4]:L1613-L1617,L6223`） |
| ICT 35 vs 34、DOC07 H2/H1、Requiredness | 標題列 35 Objects、42 atoms、部分工具 HARD | 原 DOC-05 主表 34 row；CH18/19 H2/H1；MLflow/Qlib/OTel HARD 與外部選型差異 | **CR_ICT34_35、CR-DOC07-H2-H1、CR-MLFLOW-QLIB-REQUIREDNESS**；不可虛構第 35 物件、不可降 HARD（`[R4]:L90,L541,L6223,L6341-L6342`） |
| 199/440/513 等母數 | 逐身份表存在 | 它們是不同 namespace/投影；原 Reader 未做 U4；「440+73=513」不是可相減缺件 | **只作正交追索**；不得當服務數/依賴數/安裝數/完成率（`U3-C14–C28,C61`） |
| Hermes v0.23.1 目標 vs 真 Host | R3 official release/support 與 0.23.1 pin、Host matrix | Windows Store/EXE/Gateway/Plugin/PID/SID/ActualServed 未觀測；Desktop 安裝包可能未更新；Swarm/Kanban 未驗 | **HOST_PENDING/CR06–CR08**；不稱 Installed/Loaded/Qualified，不稱 Swarm 已省時（`[R4]:L161-L176,L5668-L5682,L6335-L6339`；`U3-C56`） |
| 作者 REPO 與效果 | r4 有真 Repo preflight 設計、effect matrix | 真 Repo HEAD/ACL/Preimage/Issuer/WorldRaw/R16/R18 不在本環境；不提供 Grant | **DEV/OPS/FIN/RELEASE HOLD**；無真單、無 native；R09/R00/R13 未被此報告碰觸（`[R4]:L502,L6227-L6235,L6484-L6486`） |
| 40/40 AUDIT 修補 vs 原證據 | A01–A40 都列 AUTHOR_DESIGN_PATCHED | 每列 `ORIGINAL_ACK_HOLD`；U4 未語義核；24 合成測試 real_world=0 | **只到作者端**；不可說 40 findings 已由原 Owner 關閉；原40 findings/36 repair/16 product F 分開（`U3-C28–C33`） |
| AES/CKRS 取代命題 | Phase 1 提出 AES thin control+CKRS evidence；R3 no-second-stack | R3 全文無 AES/CKRS 字面，仍以 Hermes v0.23.1 Native-first；未指定誰是唯一 active scheduler | **INFERENCE/CR_OPEN**；可作 Main 推薦方案，但不能說 R3 已選 AES；需 Owner/Architecture 決定並寫進 ADR（`U3-C68–C71`） |
| R4 內部／跨文件 CR | R4 self CR 28條、A01–A40 open | CR19 stale、§09.4 port 候選、5 Clock 欄位、ProductRoot、ICT34/35 等 | **ConflictLedger**；不得用新文件日期或 A01-A40 author patched 靜默關閉 |

**階段性更新／未更新判決**：
- **已更新（作者端）**：r4 把 r3 丟失的 199/440/513/54/378 等逐身份放回 active 正文；A01–A40 40/40 作者端修補；FHS/GENIE bytes 在容器可讀與重算 SHA（但仍與 CR19 不一致）；五窄腰與五 Kernel exact list；PH00–PH04/BL 結構；WnM/B；FHS S1–S5；SWOF official port 表；17 區塊；TQAEP 30+20 設計案例；本地 24 合成測試。`[R4]:L25,L29,L178-L200,L6174-L6220,L6363-L6365`。
- **未更新／仍 HOLD**：原 Reader/Owner U4/T4/T5；Host 探測與 Hermes actual served；真 Repo/Issuer/ECP/WorldRaw；R16/R18；Paper/Shadow/Live/Production；FIN_ORDER；A01–A40 original ACK；CR01–CR28 與各項 CR_OPEN；原 50 Decision、34 Legacy、35/34、H1/H2、MLflow/Qlib requiredness、FHS ABI 綁定。`[R4]:L1-L23,L6221-L6235,L6341-L6358,L6484-L6486`。
- **與 Phase 1 claim ceiling 的關係**：Phase 1 `CORPUS_RESEARCH_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`（`[P1]:L11-L13`）與 R3 `AUTHOR_DESIGN_ONLY` 並無衝突，而是同一個 fail-closed 上限的兩層來源。R3 不能升級 Phase 1 的 corpus/local receipt ceiling，也不能取代 R6 11-21 較晚來源；只能被 Phase 2 Main 當作「升級設計與母數/路線補充」引用。

---

## 9. 對 Phase 1 報告的 patch／upgrade checklist（Main 可直接納入）

### 9.1 P0：必修（不修會被誤讀為實作或基座已綁）

- [ ] **P0-1 世代標記**：於 Phase 1 報告 §4.4 或新增「R3 升級世代」：標明 `[R4]`/`[SOL]` 為 2026-11-15 最新 R3 作者設計，`R6 SST r2` 為 2026-11-21 較晚來源；兩者並列，不以 R3 覆寫 R6，也不以 R6 七根否定 R3 五 Seam 軸。保留 `[P1]:L666-L681` 原有 conflict ledger。
- [ ] **P0-2 五窄腰 gap 改寫**：修補 `[P1]:L680`：加入 `[R4]:L126`、`[S4]:L63`、`[SOL]:L156` 的 exact list：`Intent / Method/Analysis / Risk/NoTrade / External Execution Facts / Evidence/Reconciliation`，以及 5 Kernel list。保留「R2 全文本無 literal、Owner 未正式核定」兩個 caveat；不可寫成 R2 原已明列或已核准。建議新措辭：
  > 「Phase 1 發現 R2 無 literal『五窄腰』且 R6 文件列法不一致；R3 2026-11-05/11-15 升級設計已一致列五語義窄腰 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation，並列五 Kernel；此為 R3 作者設計（AUTHOR_DESIGN_ONLY），不得倒推 R2，仍待 FSDT/R09/R00/R13/R16/R18/Writers Owner 收斂核定。」
- [ ] **P0-3 FHS 模型補丁**：在 Phase 1 §7.4/§10.2 前新增 R3 子節：FHS 在 R3 是 `NAVIGATION_ONLY`、`effect_permission=NONE`、`source_state=PROPOSED_NOT_OWNER_RATIFIED`、`local_native_e2e=NOT_RUN`、`independent_checker=NOT_RUN`；PH00 是 Foundation Fit 具名能力 consumer，五 Typed Seam S1–S5；原 Consumer ACK/Schema `$id` 未取得前 `ABI_BIND_HOLD`；149 Child/39 ModeGate 預設 `NOT_AUTO_APPLICABLE`。保留 Phase 1 R6 七根表，但另開欄位寫「FHS 七根為較晚 R6 工程依賴 Exit 軸；與 R3 五 Seam ABI 接線軸不同；Owner 未定義 mapping」。
- [ ] **P0-4 SWOF ports 雙表裁決**：將 Phase 1 §7.3 的 SW-01..08 以 R3 `[R4]:L1098-L1110`／`[S4]:L991-L1002` 官方表為需求主表，註明 `[R4]:L5764-L5777` 是另一套 `UNVERIFIED_PORT_MAPPING` 作者候選，開 `CR-U3-SW-PORT-MAPPING`；在 CR 關閉前，不建立 SWOF adapter；S1/S2 零依賴、`SWOF_OFF` 第一等、effect 只 NONE、無 R09/R13/R00 寫入或第九 Issuer。
- [ ] **P0-5 母數正交表**：在 Phase 1 §5.1 或新附錄加入 §4.2 表（199 七類分佈、440 五 namespace、513 六項、101 四類、42 7×6、6 WF/18 相位、54 Golden×378 Kind、50 Decision、34 Legacy、40 findings、36 repair、37/43 WP、231 crosswalk）。明言各表不同 namespace/投影，**不可相加為服務/依賴/安裝數**；不要新增虛構合計。保留 199+231≠430 的 NEG。
- [ ] **P0-6 產品路線與兩條 FUO**：把 Phase 1 的「PH0/PH1…」改為/對齊 R3 最新 `PH00 Foundation Fit` + `PH01–PH04`、`BL-01/01S-PROPOSED/02/03`；寫入 `PH01 兩條獨立 FUO`、`PH02 三 S2 Gate`、`PH03 SWOF optional ON/OFF`、`PH04 Full≠Live`；並在表中保留 Phase 1 原 R6 後續階段以免跨世代混淆。
- [ ] **P0-7 WnM/B 與 no-second-stack**：在 Phase 1 §9.3 目標架構下新增 WnM/B 子節，引用 `[R4]:L231-L429`、`[SOL]:L343-L637`：單一 W 主包、B 最小執行包、split 公式、ReadSet、B Return、W Integration/R16/R18 分離；將 AES mapping 標 INFERENCE，加入「全專案只能有一個 active scheduler；AES 只作 Plan/Grant/Lease/EffectAttempt 控制契約與 CKRS read-only evidence，不啟第二 queue/scheduler/DB」。
- [ ] **P0-8 Claim ceiling/ConflictLedger**：保留 Phase 1 `[P1]:L11-L13` claim ceiling；新增本報告 §8 全部衝突 rows，尤其是 (a) R4 §09.4 port 名 vs §3.16，(b) R4 L29 bytes SHA vs CR19，(c) R3 FiveClocks 欄位 vs Phase 1 FSDT alias，(d) R3 五 Seam vs R6 七根，(e) R3 早世代「SWOF 現有 Shared Fabric」vs 最新 SWOF_OFF/optional，(f) R3 無 AES/CKRS 字面。不要把 A01–A40 `AUTHOR_DESIGN_PATCHED` 或 24 synthetic 寫成 Owner PASS。

### 9.2 P1：升級／擴大（讓 Phase 2 報告完整可用）

- [ ] **P1-1 AES/CKRS 取代矩陣補丁**：以 §5.4/§6.5 的推論擴充 Phase 1 `replacement/sw-of-fhs-to-aes-matrix.md`：
  - FHS 五 Seam S1–S5 → AES 控制契約/CKRS manifest 與原 SBL/HGK Reader/Issuer/R16/R18 的邊界；不能取代原 Reader/Issuer。
  - FHS 七根（R6 較晚軸）→ 原 Phase 1 的 AES 七根表保留，補註「R3 無七根字面；與五 Seam 為不同軸」。
  - SW-01..08 → CKRS read-only envelope/report/manifest/challenge；八類負例 (field missing、wrong producer/consumer、rights revoked、known_at future、schema drift、OFF) 全列；不生成/改寫 R09/R13/R00。
  - SWNDF/SWOF shared knowledge → 不重建 SWOF Runtime；需求映射到既有 SQS Knowledge/Provenance + CKRS source-bound retrieval + SQLite FTS5/BM25（R3 候選），vector/graph 只有在 Recall Need 量測成立後才評估。`U3-C70`。
- [ ] **P1-2 17 技術區塊升級**：把 §7.3 表納入 Phase 1 §9.1A/tradeoff；保留 Need→Existing→Native→Fit/Gap→Admission→Exit gate；將 Hermes v0.23.1、Codex、SBL/PIPD、SQLite WAL/FTS5、DuckDB/Parquet/Arrow、GitHub Actions lock、Fabric FDA、R02/R09/R00/R13 等列為 R3 設計目標/既有優先；全部標 `DESIGN_CANDIDATE` 或 `HOST_PENDING/ADMISSION_NOT_GRANTED`；若 Main 依使用者授權另 web 搜索，將外部證據與 R3 SUPPORT 分欄，不覆蓋原 HARD、不自動升級版本。
- [ ] **P1-3 升級需求與 KPI**：在 Phase 1 的 goals 加入 R3 的 W 包減負/B ReadSet、PH00 獨立阻斷、雙 FUO、三 S2 Gate、FHS/SWOF optional、`SWOF_OFF` parity、雙 E2E independent；KPI 使用 §7.4 的 Context/Tokens/重讀/FirstFail/NEG leak/rollback/Checker rework/可重開報告；明示所有數值為 `PILOT_OWNER_FREEZE_PENDING`，不得捏造節省百分比或收益。`[R4]:L6321-L6323`；`[SOL]:L845-L847`。
- [ ] **P1-4 TQAEP/證據矩陣**：把 R3 30+20 設計案例（ACC-01..30、T31..T50）與 24 合成 gate 測試列為「設計/合成」，原 Runner/Checker receipt 全部 NOT_RUN/NOT_GRANTED；把 R4 A01–A40 原 ACK HOLD、CR01–28、原 50 decisions、34 Legacy、35/34、DOC07 H1/H2、MLflow/Qlib/OTel requiredness 等連到 Phase 1 `claims.json`/ConflictLedger。不要把 `T31..T50` 算成已跑。
- [ ] **P1-5 交付 manifest/phase-2 trace**：Main 整合時把 R3 8 份讀取檔（R4/S4/PIPD/SOL/CROSS/MSCEP/K7/SWOFF）的 sha256、line reads、claims.json 71 條、本 lane locator 驗證結果與 lane report 放進 Phase 2 manifest；區分「R3 深度讀 4 檔」「R3 世代對照 4 檔」「全 65 檔 keyword scan」三種 coverage，避免聲稱 65/65 語義核。
- [ ] **P1-6 Owner 決策佇列**：Main 提到頂層的 CR 建議按優先：
  1. 核決 R3 五窄腰 exact list 與 5 Kernel 不變量；
  2. 定義 FHS S1–S5（R3）與七根（R6）的 mapping/axis；
  3. 核決 SW-01..08 官方 Port 表 vs R4 §09.4 候選 mapping；
  4. 核決 FiveClocks canonical alias 與 version；
  5. 核決 AES/CKRS 在 Hermes v0.23.1 Native-first 下的位置（單一 active scheduler，是否替換/Host adapter）；
  6. 關閉或重驗 CR19 FHS bytes vs L29；
  7. 關閉 ProductRoot ID、ICT 34/35、DOC07 H1/H2、MLflow/Qlib/OTel requiredness、BL-01S 正式位階、原 Reader/T4/T5/R16/R18；
  8. 決定 SWOF/SWNDF 在任務前置下的替代：只保留需求由 CKRS/SQS Knowledge 承接，不採 SWOF Runtime（並標 INFERENCE）。

### 9.3 可直接放進 Phase 2 的升級結論措辭（建議）

> 「以 Phase 1 為金融主權與 AES 薄控制面的基準，R3 2026-11-15 最新升級設計提供四 PH（PH00 Foundation Fit、PH01 MVP、PH02 Standalone Proposed、PH03 SWOF optional MVP、PH04 Full）與兩條獨立 FUO、五窄腰、全母數正交表、17 技術區塊與 WnM/B 契約；其五窄腰為 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。R3 的 FHS 只到 NAVIGATION_ONLY/PH00 五 Typed Seam 設計與 ABI_BIND_HOLD，不證明實作或 Owner 核准；R3 最新 r4 亦將 SWOF 降為 PH03/PH04 可選唯讀 Shared Ports，S1/S2 零依賴且 SWOF_OFF 為預設。故 Phase 2 應以 AES 1.0.0 全棧/全內鏈承接原 FHS/SWOF 的工程控制與唯讀證據需求（不新增第二 orchestrator/queue/scheduler，不改寫 SQS 五 Kernel、五窄腰、R09/R00/R13/R16/R18），但把 FHS 五 Seam vs R6 七根、R4 port mapping 自相矛盾、FiveClocks 欄位衝突與所有 R3 HOLD/CR 保留為 Owner 決策與欠證清單。」

---

## 10. Claims／Evidence 表（71 條，locator/短引均已重讀驗證）

> 以下 71 條與同目錄 `claims.json` 一一對應。表格短引皆為原始行內 exact substring、<300 字元；`R3_UPGRADE_PLAN/` 之後為 R3 根下相對路徑。`FACT` 表示來源文字直接陳述；`GAP` 表示來源自相矛盾／未關閉／證據缺口；`INFERENCE` 表示本 lane 跨文件推論，不是 R3 原文事實（尤其 AES/CKRS 映射，R3 全文無 AES/CKRS 字面）。

| Claim | Type | 主張 | Exact locator ＋原文短引 |
|---|---|---|---|
| `U3-C01` | FACT | R3 最新 PLP r4 自限為作者端設計（AUTHOR_DESIGN_ONLY）；原 Reader 未觀測、T4/T5 HOLD、Host 未探測、獨立 Checker 未跑、Release 未授予，金融真單另需原始授權，原檔未修改。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1-L19`<br>「claim_ceiling: AUTHOR_DESIGN_ONLY」 |
| `U3-C02` | FACT | R3 PLP r4 的作者端修補裁決為 WITH_SCOPED_HOLDS，原生、獨立與正式發布均 FAIL-CLOSED。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L23-L23`<br>「**原生/獨立/正式發布**：`FAIL-CLOSED`。」 |
| `U3-C03` | FACT | R3 PLP r4 的核心架構是保留原 SQS 產品與金融/研究/工程源，以 PH00 Foundation Consumer、PH01–PH04、逐 PH 全波次、唯一 WnM 及最小 B 包接入 Hermes v0.23.1 Native-first。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L25-L25`<br>「完整保留 SQS 原產品/金融/研究/工程源；以 PH00 Foundation Consumer、PH01–PH04、逐 PH 全波次、唯一 WnM 及最小 B 包接入 Hermes v0.23.1 Native-first。」 |
| `U3-C04` | FACT | R3 明確禁止新增第二 Scheduler、Queue、Issuer、PolicyDB 或 Proof Store，且單一真人 Owner 不等於安全 Principal 合併。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L40-L40`<br>「不得新增第二 Scheduler／Queue／Issuer／PolicyDB／Proof Store，唯一單人 Human Owner 不等於安全 Principal 合併。」 |
| `U3-C05` | FACT | PH00 是 Foundation Fit，不是發行版、GENIE PH00 或舊技術 PH-00。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L54-L54`<br>「Foundation Fit；**不是**發行版、GENIE PH00 或舊技術 PH-00」 |
| `U3-C06` | FACT | PH01/BL-01 同時要求兩條獨立首個有用成果：金融研究 NoTrade/Paper/Replay/可重開報告，以及原 SBL→HGK→Codex/Runner 的真 Repo patch/test/readback。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L55-L55`<br>「①有權資料→FiveClocks/PIT→Context→ICT/SMC→Scenario→R09→`NO_TRADE` 或 Paper/Replay→可重開報告；②原 SBL→HGK→Codex/Runner→真 Repo patch/test/readback」 |
| `U3-C07` | FACT | PH02/BL-01S-PROPOSED 分三個獨立 Gate：S2_CORE_OFFLINE、S2_XQ_QUALIFIED、S2_OVERALL；缺原 Product Owner 核准不得發正式 Standalone 版。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L56-L56`<br>「三個**分開**門：`S2_CORE_OFFLINE`／`S2_XQ_QUALIFIED`／`S2_OVERALL`；缺原 Product Owner ratification 不發正式 Standalone 版」 |
| `U3-C08` | FACT | PH03/BL-02 在不改寫 SQS 原金融 Writer 的前提下，只做 SW-01..08 唯讀 Shared Port 的具名 ON/OFF 研究增益。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L57-L57`<br>「在不改寫 SQS 原金融 Writer 前提下，八個 `SW-01..08` Read-only Shared Port 的具名 ON/OFF 改善」 |
| `U3-C09` | FACT | PH04/BL-03 Full 仍不自動開啟券商 Live；真單是另案 FIN_ORDER 授權。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L58-L58`<br>「**完整版仍不自動有券商 Live**，真單是另案 `FIN_ORDER` 授權」 |
| `U3-C10` | FACT | R3 r4 明列域內五 Kernel：Financial Contract (fsdt)、Temporal/PIT FiveClocks、Knowledge/Provenance、Harness/WorkOrder/Receiver、Capability/Qualification。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126-L126`<br>「**域內五 Kernel（邏輯分離）**：Finance Contract (`fsdt`)、Temporal/PIT FiveClocks、Knowledge/Provenance、Harness/WorkOrder/Receiver、Capability/Qualification。」 |
| `U3-C11` | FACT | R3 r4 明列五個語義窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation；五對五不是微服務拓撲，也不改原 Source-of-Truth。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126-L126`<br>「**語義五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。五對五不是微服務拓撲，不改原 Source-of-Truth。」 |
| `U3-C12` | FACT | 2026-11-05 四階段 r2 已以同一組文字明列五窄腰，並明言 Kernel 與窄腰非一對一、不是五個微服務。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63-L63`<br>「**五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。Kernel ≠ 窄腰一對一，並非五個微服務。」 |
| `U3-C13` | FACT | 2026-11-15 方案 r1 再次以同一組五個語義窄腰予以承接，且五 Kernel 為邏輯責任而非五套新微服務。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L154-L156`<br>「五個語義窄腰分別管理 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」 |
| `U3-C14` | FACT | 七 Primary Kinds 的唯一正典分類為 PRODUCT / CAPABILITY / ARTIFACT / COMPOSITION / LIFECYCLE / PLATFORM / RUNTIME_UNIT，不得引入第八類。 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md:L17-L17`<br>「The only canonical classification denominator remains exactly seven Primary Kinds: `PRODUCT / CAPABILITY / ARTIFACT / COMPOSITION / LIFECYCLE / PLATFORM / RUNTIME_UNIT`; no eighth taxonomy is introduced.」 |
| `U3-C15` | FACT | 199 canonical SQS rows 的分布為 1 PRODUCT、39 CAPABILITY、94 ARTIFACT、16 COMPOSITION、18 LIFECYCLE、12 PLATFORM、19 RUNTIME_UNIT；199 是追溯分母，不是憲法目標或服務數。 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md:L19-L19`<br>「the distribution is repaired to `1 PRODUCT / 39 CAPABILITY / 94 ARTIFACT / 16 COMPOSITION / 18 LIFECYCLE / 12 PLATFORM / 19 RUNTIME_UNIT`. The number 199 is informative, not a constitutional target.」 |
| `U3-C16` | FACT | r4 將 199 類比為 ProductRoot/OriginalID/Typed IO/Requiredness 的保全，明確不是 199 個服務。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L87-L87`<br>「ProductRoot/OriginalID/Typed IO/Requiredness；不是199個服務」 |
| `U3-C17` | FACT | 440 個技術身份是 Need、本地 BASE、License、Effect 的逐項資格，不是 440 個依賴。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L88-L88`<br>「見原 Need／本地BASE／License／Effect；不是440個依賴」 |
| `U3-C18` | FACT | 513 DOC-17 Admission 是異維准入決策，不可與 440 互相相減推定缺件，並須保留逐項資格語義。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L89-L89`<br>「不是與440互相減出缺件；保留逐項資格語義」 |
| `U3-C19` | FACT | 513 的決策身份由 43 ECP + 24 NOBJ + 62 DCCF + 257 GLOBAL + 73 Workflow Route + 54 TOOL 組成；它是准入身份，不是 513 套工具。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L2764-L2764`<br>「決策身份 `43 ECP + 24 NOBJ + 62 DCCF + 257 GLOBAL + 73 Workflow Route + 54 TOOL = 513`；這是**准入身份**，不是 513 套工具。」 |
| `U3-C20` | FACT | 101 ICT/SMC 技術分為 35 Objects、28 Modules、19 Workflows、19 Grammars；與六金融 WF、73 SWOF Workflow Route 是不同軸。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L90-L90`<br>「Object35、Module28、Workflow19、Grammar19，DOC05 CH12–15，四階段 §9」 |
| `U3-C21` | FACT | DOC-05 的 ICT_OBJECT35 標題與歷史 34-row 主表差額維持 CR-ICT-34-35，禁止生成虛構第 35 物件。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L90-L90`<br>「`ICT_OBJECT35` vs 34-row 歷史差額仍 `CR-ICT-34-35`，不得生成虛構第35物件」 |
| `U3-C22` | FACT | R3 的 42 MS-CEP 是七關係乘六 Fitness 的觀測原子，每格有獨立度量、Window、POS、NEG；無閾值或樣本不可用 0 或 PASS 代填。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L983-L986`<br>「每格自有Measure、Window、POS、NEG；無閾值/樣本不能用0或PASS代填。 [NORMATIVE_CANDIDATE 原位 source：`SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L914–L960`；原文件完整 SHA `632ff4ec2cf6395bb5d8d4df065ef07038eb4aada3700f3aa26334dff8742473`]」 |
| `U3-C23` | FACT | 六金融 Workflow 與 18 相位是季/月/週/日/研究/事故流程及週 W0–W8、日 D0–D8；不能與工程 W0–W6 混同。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1031-L1033`<br>「##### 3.12 六個金融 Workflow」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1043-L1045`<br>「##### 3.13 18 週W0–W8／日D0–D8相位」 |
| `U3-C24` | FACT | 17 個技術區塊是選型的責任區塊，內含 440 工具身份之逐項裁決；兩者不可相加當成安裝數或服務數。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1819-L1823`<br>「## 04｜17 個技術區塊與 440 個逐項工具身份：Need／Owner／四期／Typed IO／POS/NEG／退出全欄當期生效」 |
| `U3-C25` | FACT | 54 Golden 與 378 Tool×七 Primary Kind 是正負/邊/安案例與逐 Kind 適用性；NOT_APPLICABLE 不可視為未提供，亦不可假裝 378 種已安裝。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L2766-L2766`<br>「本版採用**：513 個差異化准入原欄、54 Golden 正/負/邊/安以及 378 Tool×Kind 對應原位接收」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L4265-L4267`<br>「每項 `GOLD-D17-TECH-001..054` 各自保正負例輸入/輸出/首錯/SEC/EDGE；每個 `TECH-001..054::7Kinds` 保原適用性/原 Consumer，不能將 `NOT_APPLICABLE` 誤作未提供，亦不能假裝 378 種已安裝。完整當期行為已在 §05 原 §6.7/6.8 表。」 |
| `U3-C26` | FACT | 50 個 DecisionAtoms 是原 DOC-29 的 Owner 決策保留；Owner 未裁決仍 OPEN，報告或 AI 不得自行關閉。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1417-L1422`<br>「Owner未裁決仍OPEN；狀態不得由報告或AI關閉。 [NORMATIVE_CANDIDATE 原位 source：`SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L1365–L1418`；原文件完整 SHA `632ff4ec2cf6395bb5d8d4df065ef07038eb4aada3700f3aa26334dff8742473`]」 |
| `U3-C27` | FACT | 34 份 Legacy PI/PD 過渡包必須先 Shadow/Parity/Owner Adoption 後才可 Archive，不能因 Hermes Plugin Installed 就切換。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1473-L1478`<br>「先Shadow/Parity/OwnerAdoption再Archive，不能因Hermes Plugin Installed就切換。 [NORMATIVE_CANDIDATE 原位 source：`SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L1421–L1458`；原文件完整 SHA `632ff4ec2cf6395bb5d8d4df065ef07038eb4aada3700f3aa26334dff8742473`]」 |
| `U3-C28` | FACT | 原四階段藍圖的 40 Findings 不等於本輪新 36 Findings/repair codes；每項 FirstFail、Owner、Evidence 都不得遺失。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1513-L1515`<br>「原40 Finding 不等於本輪新36 Finding；原FirstFail/Owner/Evidence不得遺失。 [NORMATIVE_CANDIDATE 原位 source：`SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L1461–L1504`；原文件完整 SHA `632ff4ec2cf6395bb5d8d4df065ef07038eb4aada3700f3aa26334dff8742473`]」 |
| `U3-C29` | FACT | r4 將 40/40 AUDIT findings 納入正文並標 AUTHOR_DESIGN_PATCHED；只代表作者端已提供可審查設計，不代表原 Domain U4、Host、Native、Independent 或 Release 已解。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6174-L6178`<br>「**40/40** 個 AUDIT Finding 已按來源、具名工程改動、負例與停止界線納入本文；標 `AUTHOR_DESIGN_PATCHED` 指當期可審查的文書/原表/程式候選已提供」 |
| `U3-C30` | FACT | 即使已做機械保全，沒有完整原 Reader U0–U4 接收，不可宣稱每筆自動達語義 U4 閉合。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L101-L101`<br>「上述集合各有原 `namespace,source_sha,original_id,owner,requiredness,applicability,producer,consumer,POS,NEG,case`。沒有完整原 Reader U0–U4 接收，不可宣稱每筆機械保全自動完成語義 U4。特別注意 CH-07/CH-19 的 Markdown H2/H1 層級差異仍須 OriginalReader 釐清。」 |
| `U3-C31` | FACT | r4 machine summary 自列 source_semantic_u4=NOT_ORIGINAL_CHECKER_VERIFIED，原 Reader 為 EXECUTOR_UNBOUND、T4/T5 HOLD。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6390-L6396`<br>「  "source_semantic_u4": "NOT_ORIGINAL_CHECKER_VERIFIED",」 |
| `U3-C32` | FACT | r4 machine summary 自列 native=NOT_RUN、independent=NOT_RUN、publisher=NOT_GRANTED、financial_live=FIN_ORDER_DENY。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6397-L6398`<br>「  "native": "NOT_RUN",」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6398-L6398`<br>「  "independent": "NOT_RUN",」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6399-L6399`<br>「  "publisher": "NOT_GRANTED",」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6400-L6400`<br>「  "financial_live": "FIN_ORDER_DENY",」 |
| `U3-C33` | FACT | r4 的本地合成測試只有 24 筆預期結果，real_world=0，不能當原工具正典測試或 R16 獨立驗收。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6402-L6406`<br>「    "real_world": 0」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6363-L6365`<br>「1 筆來源/兩 Batch 正常 fixture、23 筆 MUT，**24/24 得到預期 local PASS/REJECT」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6365-L6365`<br>「不構成原工具正典測試或 R16 獨立驗收。」 |
| `U3-C34` | FACT | FHS 的 PH00 受影響路徑可獨立先行：合法 READ、隔離 DRAFT、合法歷史 Replay 與已准研究可繼續；只對依賴具名 FHS Consumer 的 B 設 BLOCKED_BY，不要求 FHS W0–W4 全完成才展開 SQS PH01。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L140-L140`<br>「**SQS 可獨立先行**：合法來源 READ、隔離 PLP 草稿、離線可取得的歷史 Replay、現有獲准的金融核心研究；只對依賴 FHS 某個原 Consumer 的 *具名 B* 設 `BLOCKED_BY`。不推導 FHS 必須 `W0–W4` 全部 FINISHED 才能展開 SQS PH01。」 |
| `U3-C35` | FACT | R3 r4 定義五條 FHS Typed Seam S1–S5，分別為 Source/Intent/Profile→PI、PI→PD/ECP/TQAEP、PLAN/Policy→HGK Admission、Work→Hermes/Codex→World、Raw/Oracle→Checker/Publisher。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5485-L5485`<br>「### 07.1 五 Typed Seam（逐件在 SQS 中的合法接入）」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5489-L5493`<br>「S1 Source/Intent/Profile→PI \| SQS PLP Phase/B 的受影 Intent/Original Requirement 交 SBL 原 PIPD」 |
| `U3-C36` | FACT | S1–S5 識別符在 FHS L0 定義；在原 Schema $id、版本與 Reader ACK 取得前一律 ABI_BIND_HOLD；不得重分配 Producer/Consumer 或把 FLOW-* 當同軸。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5495-L5498`<br>「`S1..S5` 的識別符在本 L0 **僅於本節定義**；§04.5 的 `FLOW-*` 是不同 namespace 的規劃投影，不能對五 Seam 重新分配 Producer/Consumer。原 Schema `$id`、版本與 Reader ACK 未取得前一律 `ABI_BIND_HOLD`。」 |
| `U3-C37` | FACT | FHS 149 Child 與 39 ModeGate 對 SQS 的預設是不自動適用；只有 SQS 某 PH 原 Requirement 與真 FHS Producer/ABI 同時對應，才加入 SQS_FHS_CONSUMER_MAP。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5510-L5512`<br>「**SQS 准入的預設是 `NOT_AUTO_APPLICABLE`**，只有 SQS 某 PH 原 Requirement 與真 FHS Producer/ABI 同時對應才加入其 `SQS_FHS_CONSUMER_MAP`。」 |
| `U3-C38` | FACT | R3 r4 只證 FHS L0/L1/L2 與 GENIE 原始 bytes 可讀且本輪重算 SHA，明言不表示原有效 Reader 已接受。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5481-L5483`<br>「本輪僅證可重算來源 bytes，**不表示**原有效 Reader 已接受。」 |
| `U3-C39` | FACT | PIPD 微重構 r2 將 Fabric/INTEGRATION/FHS 定義為 NAVIGATION_ONLY source route，不在 Runtime 執行鏈中授權。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L140-L140`<br>「`Fabric/INTEGRATION/FHS` 只是一個 `NAVIGATION_ONLY` source route，不在 Runtime 執行鏈中授權。」 |
| `U3-C40` | FACT | PIPD 微重構 r2 記錄 FHS 原始設計 2026-11-04 仍標 local_native_e2e=NOT_RUN、independent_checker=NOT_RUN；本案需要新 Host 證據時維持 CR_OPEN-HOST。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L141-L141`<br>「2026-11-04 的 FHS 設計文件原文仍標示 `local_native_e2e: NOT_RUN`、`independent_checker: NOT_RUN`。」 |
| `U3-C41` | FACT | 四階段 r2 記錄 FHS-NAV/v2 的 effect_permission=NONE，來源狀態 source_state=PROPOSED_NOT_OWNER_RATIFIED，不得把 FHS 自簽授權或生成 Native WorkOrder。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L25-L25`<br>「`FHS-NAV/v2`、`repository-map.json`、`effect_permission=NONE`（原 GitHub）」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L25-L25`<br>「source_state=PROPOSED_NOT_OWNER_RATIFIED」 |
| `U3-C42` | FACT | r4 將 CR-FHS-ORIGINAL-ABI 列為重要 OPEN：五 Seam、149 Child、39 Gate 未由 SQS 原 Reader 核。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6221-L6223`<br>「`CR-FHS-ORIGINAL-ABI`（五Seam/149Child/39 Gate 未由SQS原 Reader核）」 |
| `U3-C43` | GAP | r4 對 FHS/GENIE 原始 bytes 的 SHA 狀態自相矛盾：L29 說本輪 bytes 實際可讀並重算 SHA，CR19 卻仍列 GENIE/FHS 四上游附件 bytes 無法在本地 SHA 核對。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L29-L29`<br>「FHS L0/L1/L2 與 GENIE 本輪原始位元組在容器實際可讀並有本輪重算 SHA（不沿用 r3 的 Content-only 狀態）」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6349-L6349`<br>「本輪 GENIE/FHS 四上游附件 bytes 無法在本地 SHA 核對」 |
| `U3-C44` | FACT | R3 r4 §3.16 的八個 Shared Port 是 PIPD DOC-14 CH29 原 Typed Ports，S1/S2 零 Shared 依賴，每 Port 的方向、RightEpoch、ABI、OffPath 不可合併；效果只許 NONE。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1098-L1103`<br>「S1/S2零Shared依賴，每Port方向/RightEpoch/ABI/OffPath不可合。 [NORMATIVE_CANDIDATE 原位 source：`SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L993–L1005`；原文件完整 SHA `632ff4ec2cf6395bb5d8d4df065ef07038eb4aada3700f3aa26334dff8742473`]」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1103-L1103`<br>「SW-01 FinancialDecisionProjection — 去識別研究結論」 |
| `U3-C45` | GAP | r4 §09.4 對 SW-01..08 給出另一套作者候選命名並自標 UNVERIFIED_PORT_MAPPING / SWOF_OFF，與 §3.16/四階段 r2 的官方 Port 表語義不一致，不可直接實作。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5764-L5777`<br>「未獲 Original Reader 確認前 **`UNVERIFIED_PORT_MAPPING / SWOF_OFF`**，不可因表格看似具體而推斷原 Port 本來就是這些語義。」 |
| `U3-C46` | FACT | FIN_ORDER 在本輪全部施工禁用，預設 FIN_ORDER=DENY/NO_TRADE；DEV/Paper/GUI 成功不得成為券商實單或 BrokerFill 的授權。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5721-L5729`<br>「\| FIN_ORDER \| 原 R09 veto、R00真人、R13 Broker/BoR，另案 \| 必另有法規/券商/Original Grant（本文不提供） \| **全部本輪施工禁用** \| `FIN_ORDER=DENY/NO_TRADE` \|」 |
| `U3-C47` | FACT | 對 UNKNOWN 效果只允 UNKNOWN→ORIGINAL_RECONCILE→APPLIED/NOT_APPLIED/UNRESOLVED；已應用不重派，未應用須當期有效准入才可重試，未解則 HOLD。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L489-L489`<br>「只允 `UNKNOWN→ORIGINAL_RECONCILE→(ALREADY_APPLIED\|NOT_APPLIED\|UNRESOLVED)`，前者 **不重派**，中者須當期有效准入才可重試，後者 HOLD。」 |
| `U3-C48` | FACT | B 的正式切分是（單一 FUO 或不可拆分 Outcome）交（單一 Owner/Effect/Permission/WriteSet/Repo/Oracle/Recovery）；每 W 必須評估，一批可行即 1，一般從 2 批起步，禁止形式空 B。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L286-L294`<br>「`B≔(單一 FUO 或不可拆分 Outcome) ∩ (單一 Owner/Effect/Permission/WriteSet/Repo/Oracle/Recovery)`。每 W **必評估**批次分配，一批可行就 1（禁止為形式多建一個空 B）；一般從 2 批開始」 |
| `U3-C49` | FACT | WnM 是完整 W 的唯一作者主包（整合 Oracle、Coverage、批次 Registry），B 小包才是 Hermes 最小受限執行輸入；不再產出與 WM 重複的無 M W 大文。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L255-L255`<br>「**WnM 是完整 W 唯一作者主包**（完整整合 Oracle、Coverage、批次Registry），**B 小包才是 Hermes 最小受限執行輸入**；不再另外產出一份與 WM 重複的無 M `Wn` 大文。」 |
| `U3-C50` | FACT | WM 必保留整波 Requirement 分母：每個原 ID/ACC/NEG/Case 必須派到 B、交 W-level Oracle 接收，或具名 NOT_APPLICABLE 並附原 Owner 證據；未處置即 TRACE_HOLD。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L275-L284`<br>「**全波 Requirement 分母**：每個原 ID/ACC/NEG/Case 要么指派唯一/多個 B，要么由 W-level 原整合 Oracle 接收，要么具名 `NOT_APPLICABLE+原Owner證據`；任何未處置 ID → `TRACE_HOLD`。」 |
| `U3-C51` | FACT | 一般 Worker 的最小 ReadSet 只含當前 B、適用 WM Parent、Pinned Original SourceSlice 與必要的真 Repo/Host Readback；長篇正文不進日常 Token Context。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5711-L5717`<br>「一般 Worker 的最小 ReadSet 只含 **當前 B** + 適用 WM Parent + `Pinned Original SourceSlice` + 需要的真 Repo/Host Readback；長篇正文不在日常 Token Context。」 |
| `U3-C52` | FACT | 方案 r1 將 B 控制卡 2k–4k Tokens 定義為非強制初始目標，並禁止因字數上限截斷 Rights、R09、Permission、原 TQAEP、Rollback 或跨批不變式。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L633-L637`<br>「可將 B 控制卡 **2k～4k Tokens** 作*非強制的初始撰寫目標*，但絕不能因字數上限而截斷 Rights、R09、Permission、原 TQAEP、Rollback 或跨批不變式。」 |
| `U3-C53` | FACT | 當 RequiredBatchSet 全部回傳且 W-level IntegrationOracleSet 通過，仍只到 W_INTEGRATION_TESTED；原 R16 與 Publisher 是不同登記。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L427-L429`<br>「當 `RequiredBatchSet` 全部回傳且 W-level `IntegrationOracleSet` 通過**仍只到** `W_INTEGRATION_TESTED`，原 R16 和 Publisher 仍是不同登記。」 |
| `U3-C54` | FACT | PLP r4 明定永不在 PLP 建第二 PIPD Writer、HGK Issuer、Kanban Queue、Risk Veto 或 Broker SSOT。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L543-L545`<br>「永不在 PLP 建第二 PIPD Writer／HGK Issuer／Kanban Queue／Risk Veto／Broker SSOT。」 |
| `U3-C55` | FACT | 工具/技術資格分離：Selected≠Installed≠Loaded≠Invoked≠Qualified；設計選型不是已部署或已合格。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1843-L1843`<br>「Selected≠Installed≠Loaded≠Invoked≠Qualified。」 |
| `U3-C56` | FACT | Hermes v0.23.1 的官方 Release 與 plugin catalog 2→16MiB 修補為設計支援，但 .exe/.dmg Desktop 可能未變更安裝包，故逐入口實測不可省。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5681-L5682`<br>「該 patch 特別修正 Plugin Catalog 客戶端 2→16 MiB cap；官方更新說明 `.exe/.dmg` Desktop 此 patch 可能**沒有變更安裝包**，故逐入口實測不可省。」 |
| `U3-C57` | GAP | R3 r4 的 FiveClocks 欄位用 event_at/observed_at/available_at/known_at/decision_as_of，與 Phase 1 引用 FSDT DOC-06 的 event_time/observed_at/technical_ready_at/authorized_available_at/decision_time 不同；R3 未關閉欄位 alias/版本衝突。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5735-L5739`<br>「用 FiveClocks `event_at/observed_at/available_at/known_at/decision_as_of` 比對」 |
| `U3-C58` | FACT | 四階段 r2 最終裁決為 DOCUMENT_R2_SUBSTANTIVE_PATCH_CANDIDATE / ORIGINAL_OWNER_REVIEW_REQUIRED / NATIVE_E2E_NOT_RUN / RELEASE_FAIL_CLOSED。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L2128-L2128`<br>「**最終裁決**：`DOCUMENT_R2_SUBSTANTIVE_PATCH_CANDIDATE / ORIGINAL_OWNER_REVIEW_REQUIRED / NATIVE_E2E_NOT_RUN / RELEASE_FAIL_CLOSED`。」 |
| `U3-C59` | FACT | PIPD 微重構 r2 分層自標 DESIGN=REPAIRED_CANDIDATE、STATIC=AUTHOR_TESTED、ORIGINAL_READER=UNBOUND、FORMAL_T4_T5=HOLD、NATIVE=NOT_RUN、CHECKER=NOT_GRANTED、RELEASE=FAIL-CLOSED。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L3-L9`<br>「`DESIGN=REPAIRED_CANDIDATE \| STATIC=AUTHOR_TESTED \| ORIGINAL_READER=UNBOUND \| FORMAL_T4_T5=HOLD \| NATIVE=NOT_RUN \| CHECKER=NOT_GRANTED \| RELEASE=FAIL-CLOSED`」 |
| `U3-C60` | FACT | PIPD 微重構 r2 的核心使命是保留原 30 冊及金融原意/主權、不推倒金融 Kernel，三個 BL 為同產品 Parent+Delta；FHS/GENIE 依具名能力證據而非整產品完工作為准入。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L10-L10`<br>「保留原 `SWOF_SQS-THC_PIPD-LS-PKG_DOC-00～29` 與金融領域來源的全部原意及主權，以 `SWOF_SQS-THC_PLP` 建立**單一日常工程入口**、三個產品基線、全 PH 索引與受影 W 施工包；FHS／GENIE 依**具名能力證據**而非整產品完工作為准入，先證明 SQS MVP 的雙切片 Native E2E，再演進至完整產品。」 |
| `U3-C61` | FACT | 199 Native 與 231 Crosswalk 不可加算成 430 功能；NEG 明列只抽樣或把 231 加算成 430 即 FAIL。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1431-L1433`<br>「僅抽樣表或任意把 231 加算成 430 功能則 FAIL \| `OWNER_DECISION_UNBOUND`; `SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L921@f264565f0446` \| DECISION_PENDING_OR_SOURCE_DESIGN_ONLY；不可由本檔關閉原裁決；原Host/原Checker/OriginalOwner依各列負例重查 \| SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L1378 \|」 |
| `U3-C62` | FACT | 七 Kinds 投影 r2 明言任何新型 DB/service/agent/provider 都未被該產物授權；具名技術表只是反降級與適用性台帳，不是安裝清單。 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md:L26-L26`<br>「No new DB/service/agent/provider is authorized by this artifact. Named technology tables are anti-downgrade/applicability ledgers, not install lists.」 |
| `U3-C63` | FACT | MS-CEP/SWN r2 保留身份不變量：R15 != R16 != R18；Risk/Setup/Human/Order/Reality Writer 不互換；DCCF 只回傳計算證據不產生授權；研究與下單熱路徑分離。 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP × SWOF_藍圖_2026-10-10_r2_FULL_REPAIR_FAIL-CLOSED.md:L10-L13`<br>「**身份不變量**：`R15 != R16 != R18`；Risk/Setup/Human/Order/Reality Writer 不互換；DCCF 回傳計算證據，不產生授權；SREM 不轉移權限；F4 OFF 不能阻擋 F1-F3；研究和下單熱路徑分離。」 |
| `U3-C64` | FACT | 2026-11-05 PIPD 微重構 r2 的 567 個來源視圖行不可推導為 567/567 Native/PASS；原分母仍分 TECH54、REQTECH54、ECP43、NOBJ24、DCCF62、GLOBAL257、WF73 等不同集合。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L2339-L2342`<br>「本文的 567 件是 source row projections，**不能**由機器推導 `567/567 NATIVE/PASS`」 |
| `U3-C65` | FACT | SBL U04 將 canonical source 接到 SBL，其歷史 archive 意義只限 Source Writer cutover，不得延伸為 34 legacy PI/PD 也已完成轉移。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md:L2344-L2344`<br>「4. SBL U04 雖把 canonical source 接到 SBL，原 PIPD historical archive 的意義只限 Source Writer cutover，不得延伸宣稱本產品的 34 legacy PI/PD 也完成轉移。」 |
| `U3-C66` | GAP | 較早世代（2026-10-13 升級整合工程藍圖 r4）仍以「SWOF 現有 Shared Fabric」為整合前提、且自標 REPO_NOT_BOUND/LIVE_BLOCKED；此早期假設不得覆蓋最新 r4 將 SWOF 降為 PH03/PH04 可選 Shared Ports 與 SWOF_OFF。 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md:L3-L7`<br>「FAIL-CLOSED / DOCUMENT_PATCHED / AUDIT_FINDINGS_DESIGN_REPAIRED_WITH_OPEN_EXTERNAL_EVIDENCE / REPO_NOT_BOUND / LIVE_BLOCKED」<br>`R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md:L7-L7`<br>「透過 SWOF 現有 Shared Fabric、真正的 Owner 裁決、受影響範圍驗證與 Search-Before-Build」 |
| `U3-C67` | FACT | 2026-09-18 SWOF-F r2 自標 Runtime/Release 為 FAIL-CLOSED / NOT_EXECUTED，並保留 SQS/FSDT/TW-ICT/ECP 金融主權與 1 Root + 6 Workflow 主脊及五窄腰契約。 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md:L8-L10`<br>「**最終 Runtime/Release 裁決：** **FAIL-CLOSED / NOT_EXECUTED**」<br>`R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md:L8-L10`<br>「保留 SQS/FSDT/TW-ICT/ECP 的交易與金融主權與 1 Root + 6 Workflow 主脊」 |
| `U3-C68` | INFERENCE | R3 全文沒有 AES、CKRS 或 PA-ASES 字面，也未見「七根」；因此以 AES/CKRS 取代 SWOF/FHS 是 Phase 2 的設計推論與工程映射，不是 R3 已作成的技術選型或 Owner 決定。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L157-L161`<br>「本輪公開證據：** NousResearch [v0.23.1」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5481-L5485`<br>「### 07.1 五 Typed Seam（逐件在 SQS 中的合法接入）」 |
| `U3-C69` | INFERENCE | 建議把 PH00 五 Typed Seam 與 WnM/B 映到 AES Goal/PlanRevision/LaneMatrix/Grant-Lease/EffectAttempt 及 CKRS 證據/交接，但不建立第二 orchestrator、queue 或 scheduler；AES/CKRS 僅為單一 native scheduler 提供控制契約與唯讀證據投影。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L255-L255`<br>「**WnM 是完整 W 唯一作者主包**（完整整合 Oracle、Coverage、批次Registry），**B 小包才是 Hermes 最小受限執行輸入**；不再另外產出一份與 WM 重複的無 M `Wn` 大文。」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L415-L415`<br>「WorkRef/Goal/JTBD/FUO/Subject/OriginalID/SourceSHA/ParentSHA/Source Rights/Repo/Host/Effect/Permission/Original Receiver/ABI/Runner/WriteSet/Preimage/Runbook/POS/NEG/EDGE/SEC/WorldRaw/Failure Radius/Idempotency/Retry/Timeout/Lease/Fence/Cost/Stop/Resume/Compensate/Checker/Publisher`」 |
| `U3-C70` | INFERENCE | SWOF 八 Shared Port 及 SWNDF/Shared 知識需求在 AES 全棧下應降格為 CKRS 可驗證唯讀 envelope/manifest/challenge 與既有 SQS Knowledge/Provenance + FTS5 的受影投影，不可重建 SWOF Runtime 或再成第九 Issuer。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1595-L1611`<br>「Hermes Memory` 只能持有 Agent 作業脈絡，不能代替來源 SSOT、方法版本或金融來源合法性。`SourceRevocation` 必須令引用、摘要、FTS 索引、已衍生結果與報告讀取經 `RightsEpoch` 再驗證；不存在合法撤銷補償時返回 WITHHELD 而非用舊快取。」<br>`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L1098-L1100`<br>「S1/S2零Shared依賴，每Port方向/RightEpoch/ABI/OffPath不可合。 [NORMATIVE_CANDIDATE 原位 source：`SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L993–L1005`；原文件完整 SHA `632ff4ec2cf6395bb5d8d4df065ef07038eb4aada3700f3aa26334dff8742473`]」 |
| `U3-C71` | INFERENCE | 五語義窄腰在 AES 導入時應只做唯讀邊界與 evidence handoff：Intent=Goal/Plan 投影、Method/Analysis=來源 bound 研究方法引用、Risk/NoTrade=R09 鎖存只讀、External Execution Facts=R13 投影、Evidence/Reconciliation=CKRS manifest+獨立 R16/R18 分流；AES 不成為任何窄腰 Writer。 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126-L126`<br>「**語義五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。五對五不是微服務拓撲，不改原 Source-of-Truth。」 |
