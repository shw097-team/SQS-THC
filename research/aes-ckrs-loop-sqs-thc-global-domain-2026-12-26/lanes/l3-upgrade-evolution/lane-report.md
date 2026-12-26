# l3-upgrade-evolution lane report：SQS-THC 世代演進、全域域與外部技術整合

> **Lane**：`phase3/l3-upgrade-evolution`（`wt-u3`，base `82d610f`）  
> **研究基準日**：2026-12-26（Asia/Taipei）  
> **主來源**：`R3_UPGRADE_PLAN` 65 檔、`R5_LEGACY_ARCHIVE` 82 檔；Phase 1／Phase 2 baseline 與 Phase 3 corpus inventory 作導航與交叉核對。  
> **本報告 claim ceiling**：`CORPUS_RESEARCH_AND_DOCUMENT_SYNTHESIS_ONLY`。各 R3／R5 原文自身只到作者端設計候選；本報告不把它們升格為 Owner 核准、Original Reader ACK、Host 實測、runtime、Production、Release 或實盤授權。  
> **金融與安全邊界**：來源與本研究均維持 `FIN_ORDER=DENY`、`NO_TRADE` 可為合法終態、Paper／GUI ACK 不等於 Broker Fill、CI green 不等於 R16/R18。  
> **重要否定事實**：R3／R5 全語料關鍵詞欄位中 `AES`、`CKRS`、`PA-ASES` 均為 **0**；Phase 1／Phase 2 的 AES/CKRS 取代方案是後續研究映射，不是 R3／R5 已明文採納的歷史決策。

---

## §1 範圍、方法、檔案清單與限制

### 1.1 授權範圍與實際處理規模

| Corpus | 檔案數 | Bytes | Lines | CJK chars | Unique SHA-256 | 內部重複 |
|---|---:|---:|---:|---:|---:|---|
| `R3_UPGRADE_PLAN` | 65 | 23,260,953 | 212,468 | 1,514,240 | 51 | 12 組／26 個路徑，14 個冗餘副本 |
| `R5_LEGACY_ARCHIVE` | 82 | 74,069,457 | 402,920 | 3,440,044 | 82 | 0 |
| **本 lane 合計** | **147** | **97,330,410** | **615,388** | **4,954,284** | **133** | **12 組** |

上述數字取自 `research/aes-ckrs-loop-sqs-thc-global-domain-2026-12-26/evidence/corpus-inventory.json`；它是授權語料的機器盤點，不代表逐句語義已驗收。本輪實際作法是：

1. **全量 metadata 掃描**：147 檔的日期、SHA、bytes、lines、首標題、章節索引與關鍵詞分佈皆核對；全 147 檔另作指定外部工具詞的全檔文字掃描。
2. **原文抽讀 42 檔**：R3 24 檔、R5 18 檔，直接讀 frontmatter、目錄、核心條表與關鍵論證行；其餘檔以 inventory、標題與術語命中作導航，不冒稱全冊逐行深讀。
3. **精確證據抽取**：以原文件行號建立 78 筆 claims（`claims.json`），短引皆為原文連續片段，並以程式逐筆比對行內容。
4. **baseline 交叉核對**：Phase 1、Phase 2 報告僅作角度、已封存發現與上下文核對；凡與 R3／R5 原文同日期的衝突，不以 Phase 2 摘要反過來替代原文。
5. **無本輪外部查核、無 runtime**：本 lane 沒有另跑 web 搜尋、Windows Host、Repo、XQ、券商、MLflow、DuckDB 或任何外部工具；R5 所載版本與 URL 只作 `R5_SECONDARY_DOCUMENT`，不是 fresh verification。

### 1.2 R3 檔案族清單

| R3 目錄族 | 檔數 | 主題與代表文件 |
|---|---:|---|
| `【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合` | 2 | Taleb 總討論、`SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` |
| `同升級/【11】全項藍圖彙整` | 12 | 7K Projection、MS-CEP、AQT、Taleb、FDA/XQ/XS、Three-Lane、SCOPED Convergence、跨藍圖整合等彙整稿 |
| `同升級/【1】SQS-THC 跨藍圖整合` | 3 | `SWOF_SQS-THC_升級整合工程藍圖.md`、整合討論、`SWOF_SQS-THC_跨藍圖整合工程方案.md` |
| `同升級/【2】SWN-AQTDT × MS-CEP_升級` | 9 | SWN-AQTDT、MS-CEP、雙方法整合藍圖與兩份總討論 |
| `同升級/【3】SQS-TW-GOTD` | 2 | `SQS-TW-GOTD_藍圖.md`、總討論 |
| `同升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition` | 2 | 三 Lane／Graduated Autonomy 藍圖與討論 |
| `同升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE` | 2 | Convergence 藍圖與討論 |
| `同升級/【6】SWOF-F_SQS-THC` | 17 | 2026-09-18 `SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md`、升級總討論、討論-1～15（含 SWNDF、GENIE、ECP、FAR、WorkSurface） |
| `同升級/【7】SQS-THC_7_Primary_Kinds` | 2 | `SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` 與總討論 |
| `同升級/【8】XQXS &外部整合` | 2 | XQ/XS 與外部輪子抽取整合藍圖、總討論 |
| `同升級/【9】AQT&外部整合` | 2 | `AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md`、總討論 |
| `【2】PLP_微重構升級/【1】藍圖` | 4 | 11-05 四階段藍圖、PIPD-LS-PKG 微重構藍圖；11-06 技術選型藍圖；11-15 PLP r4 |
| `【2】PLP_微重構升級/【2】設計原意_討論` | 6 | 11-05 能力域鑑定報告、PLP MVP／技術選型／微重構討論、11-15 方案 r1 與 PLP 討論 |

### 1.3 R5 檔案族清單

| R5 目錄族 | 檔數 | 主題與代表文件 |
|---|---:|---|
| `SWOF_SQS-THC_PIPD-LS-PKG/DOC` | 30 | DOC-00～29，2026-10-13 至 10-21 高保留審計修補稿；代表 DOC-00（10-21 r4）、DOC-01、DOC-02、DOC-14、DOC-16、DOC-17（10-19 r2）、DOC-20、DOC-29 |
| `同 PIPD-LS-PKG/P0` | 7 | 不可降級一級章、主體主軸核心角度、專家角色、需求痛點功能 Primary Kinds、SPEC/LEDGER/DELIVER、整合校正十問／回答 |
| `同 PIPD-LS-PKG/藍圖` | 34 | 10-16 總藍圖、全 DOC 藍圖、各 DOC 藍圖+skeleton；及 11-21 `SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` 與證據型附錄 |
| `SWOF_SQS-THC_PLP/P0` | 8 | 11-13/16/17 角色、原意需求、主體軸心、技術選型基座、SPEC 檢測驗收、校正提問／回答 |
| `同 PLP/藍圖` | 3 | 11-17 L2 全階段、L1 PLP、L0 總藍圖 |

### 1.4 限制

- `R3` 中同一內容有多份複本（例如 MS-CEP 三份、SWN-AQTDT 三份、7K Projection 兩份）；65 檔不可當 65 份獨立意見。`R5` 82 檔內部無完全同 SHA，但多冊圍繞同一作者設計系譜，也不是 82 個獨立認證。
- R3／R5 均為 Markdown 設計存檔，沒有本機執行回執。所有「PASS／FOUND／EXPECTED」只證明作者文件有該文字或自我檢查，不是 Host、Owner、Checker 或 Publisher 的收據。
- 日期必須以 frontmatter、封面或訊息時間為主；inventory 的 `effective_date` 以最小 head date 推得，會被內文引用日期污染，存在可重現誤分類（§2.1、§7）。
- 抽讀無法保證 147 檔每一原子條款皆完成語義判讀；任何不在本報告或 claims 明列的細節，應回到原檔，不可用本摘要代替原文。


### 1.5 方法上的分帳與可重檢性

本報告刻意把三種語句分開。第一種是「來源明文」：只指某檔某行可見的字串、數字、狀態或原文自述；即使原文明稱 PASS，本報告仍只記為來源自述，不當真實驗證。第二種是「跨文件綜合」：例如由 R3 r4、R5 L1/L2 與 SST 的不同日期、版本、母數拼出的世代差異；此類一定會帶 locator 與相互關係，讀者應可按同一行號重算。第三種是「研究推論」：例如 AES/CKRS 可承接 FHS 七根與 SWOF 八 Ports、風險與治理邊界如何分列；此類不是任一原文已有的採納決定，標為 inference，並以「未執行、未獲 Owner 簽、待原 Reader」結尾。三種語句在 claims.json 以 kind 欄分為 FACT、GAP、INFERENCE；在報告正文則以「原文」與「本報告建議」措辭區分，避免把推論偷渡成事實。

所謂可重檢，是指同一證據可用三項資料重建：一是 corpus root 與相對路徑，二是單行或跨行的 locator，三是短引與原檔案的 SHA／bytes 清單。因為本報告沒有寫入來源檔，也沒有改動任何原文，任何讀者均可以依 `R3_UPGRADE_PLAN/<rel>:Lx` 或 `R5_LEGACY_ARCHIVE/<rel>:Lx` 回到原檔重讀；若原檔在未來版本中被移動、改寫或替換，則應以本次 inventory 記錄的 SHA-256 辨識是否仍是同一份來源，而不能只因路徑同名就沿用本報告結論。這也是 R3／R5 自己反覆強調的「同一 Subject、Scope、SourceSHA 才可重用」，本報告只是把同樣紀律套用到研究層。

---

## §2 世代時間線：G0 最初原始 → G1 中期升級 → G2 目前最新

### 2.1 G0（≤2026-08）：R3／R5 沒有第一手 G0 設計正文

依任務定義，G0 是 2026-08 以前的最初原始。但經 frontmatter 與訊息時間核對，R3／R5 內 **沒有任何一份 G0 期間首批作者正文**；inventory 標為 G0 的 14 檔（R3 6、R5 8）皆為日誌抽取器把內文引用日或 profile 版本誤當文件名日期：

- R3 `SWOF_SQS-THC_升級整合工程藍圖.md` 正文封面為 `**日期**：2026-10-13（Asia/Taipei）`、版本 `v2026.10.13-r4_AUDIT_PATCH_FULL_BODY`；inventory 卻取到內文 `profile_version: v2026.08.07-final-r2`，誤列 2026-08-07／G0。
- R5 `DOC-17.md` 的 frontmatter 是 `version: 2026-10-19-r2_HIGH_RETENTION_AUDIT_PATCHED_FULL_SUBSTANTIVE_BODY_DESIGN_CANDIDATE`，只因引用 `GRP00...v2026.08.07-final-r2` 而被 inventory 壓成 08-07／G0。`DOC-00.md` 正文版本是 `2026-10-21-r4...`；R5 8 檔 G0 全部實為 10 月。
- R3 `討論-10` 的原始訊息時間是 `message time: 2026-09-18 11:47:43`；文中 2026-08-01 是「外部資料研究截止」，不是文件日期。`討論-11`、`討論-5` 同理。

因此，R3／R5 可用來談 G0 的只有三種痕跡：（a）2026-08-07 的 `GRP00_PORTABLE_MOUNT_PROFILE` 版本 pin；（b）作者討論中以 2026-08-01 後為外部研究窗口；（c）Phase 1 baseline 所整理的 R1／R2 原始意圖（FSDT-first 單一金融產品、PIT／Rights、R09、Paper／Replay、Brownfield 與不 live trade）。本報告在 §6 的 G0 欄僅採 Phase 1 baseline，不假稱 R3／R5 有 G0 原檔。

### 2.2 G1（2026-09～2026-10）：SWOF-F／外部輪子抽取與 PIPD 30 DOC

| 日期（正文／訊息） | 代表文件與版本 | 主題 | 文件層級 |
|---|---|---|---|
| 2026-09-17～18 | `討論-1`、`討論-10/11`、`SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md` | 以 SQS-THC 接 SWOF-F 的 FAR、SWNDF、GENIE、Shared Fabric；FHS/SWOF 此時多為設計供體 | 作者候選；`FAIL-CLOSED / NOT_EXECUTED` |
| 2026-10-05 | `SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md`，`2026-10-05-r2` | 固定 199 七類 Native Entity、231 Crosswalk、43/24/62/257 技術與 73 Route；文中先報 35/35 ICT | `DESIGN_AND_CONSTRUCTION_PROJECTION_ONLY` |
| 2026-10-07 | Taleb 抽取整合藍圖 r2；AQT 抽取整合藍圖 r2 | Taleb 只作 Survival/Ruin 語義供體；AQT 作 contract-hardening donor；skfolio/MAPIE 等條件試點 | 作者設計候選；Runtime 未執行 |
| 2026-10-08～10 | SWN-AQTDT r2、MS-CEP v2.0.0-r2、SWN×MS-CEP×SWOF 整合藍圖（10,209 行） | 方法語義、七關係×六 Fitness 42 格、可控演化；保留 7K、六 WF、18 Phase | `FAIL-CLOSED`、未獨立接受 |
| 2026-10-11 | `SQS-TW-GOTD_藍圖.md` r2 | GOTD／ISG／DPM／FER 的操盤與事故恢復設計；不新增交易真相 | `DESIGN_CANDIDATE / FAIL-CLOSED` |
| 2026-10-13 | `SWOF_SQS-THC_升級整合工程藍圖.md` r4；`SWOF_SQS-THC_跨藍圖整合工程方案.md` r1 | 將 SWOF-F、SWN-AQTDT、MS-CEP、GOTD、XQ/XS、Taleb 等收束；方案自標 `DESIGN_ONLY` | 作者提案，尚無 Owner ratification |
| 2026-10-15～21 | R5 `PIPD-LS-PKG` 71 檔（DOC-00～29、P0、藍圖） | 把規劃做成 30 冊高保留實質正文；DOC-17 工具准入、DOC-25 Brownfield、DOC-29 衝突／TT | 設計候選／`OWNER_APPROVAL UNBOUND` |

G1 的主軸是「抽取、整合、升級」：從 SWOF-F 的共享能力往 SQS 產品接，加入方法與外部工具，再把結果收入 30 冊 PIPD-LS-PKG。這一階段已大量出現 7K／199、231、43/24/62/257/73 等分母，但當時尚未有最新 r4 的 PH00、WnM/B、五窄腰明列與 Hermes v0.23.1 目標。

### 2.3 G2（2026-11）：PLP 微重構、WnM/B、PH00 與 R5 新分枝

| 日期（正文） | 代表文件與版本 | 主要新增／改變 | 狀態 |
|---|---|---|---|
| 2026-11-04 | `SWOF-SQS-THC_微重構升級_討論.md` | 用戶要求修補鏈路、阻斷、治理過重、無法 Native E2E、過度工程；提出 PIPD 微重構升級 | 討論原題，非核准 |
| 2026-11-05 | `SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md` r2；`SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md` | 四階段、三正式 BL + BL-01S PROPOSED、五 Kernel／五窄腰、17 區塊前身、8 Shared Ports、7 XQ 槽、101／42／440／18 BASE；能力報告明言「不足以判定 Production Ready」 | `AUTHOR_DESIGN_ONLY`；`SOURCE_BASED_DESIGN_ANALYSIS_ONLY` |
| 2026-11-05（討論）／11-06（藍圖） | `SQS_PLP_MVP_討論.md`、`SQS_PLP_技術選型／外部輪子_討論.md`、`SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` r2 | 最大化重用輪子、避免自造；當時 Host pin 是 Hermes v0.22.5；17 技術區塊、440／513／54／378 全量台帳 | 設計候選；`FAIL-CLOSED FOR NATIVE/FIN/RELEASE` |
| 2026-11-15 | `SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md`；`...方案_2026-11-15_r1.md`；PLP 討論 | PH00 Foundation Fit、五 FHS Seams、正式納入 WnM 與 B 批次、Hermes v0.23.1 Native-first、18 CR、901 行方案 | `AUTHOR_DESIGN_ONLY`；原 Reader/Host/Checker/Release 全未達 |
| 2026-11-16 | `設計升級原意_需求.md`、`主體_主軸_核心_角度.md`、`技術選型基座.md`、`SPEC檢測驗收.md`（後者封面版本日 11-16） | 將 r4 轉成四軸、需求、技術基座與驗收入口；保留 r4 為主來源；24 WnM、80 B 候選 | `AUTHOR_DESIGN_ONLY`；Host/Reader 未綁定 |
| 2026-11-17 | R5 `L0 總藍圖 r2`、`L1 PLP 藍圖 r2`、`L2 全階段藍圖 r2`；`校正提問／回答` 正文標 11-17 | L0/L1/L2 分層、81 H1、24 Canonical WaveID、440/513 retained、Q01–Q10/H01–H12；校正回答宣稱 Issue 文字可讀但不解 H02/H12 | 作者正文，`OWNER_PENDING`、`HOST_PENDING` |
| 2026-11-21 | R5 `SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`＋證據型附錄 | 最新觀測分枝：92 DOC／81 H1／24 原 WID 保留；FHS 七根退出圖；`GENIE_OFF+FHS_GENERAL_OFF+SWOF_OFF` 仍可用；Hermes 目標推到 v0.23.2；OpenSpec v2.1.1、Spec Kit v1.4.3、Superpowers v7.0.2、gstack v1.102.1.0、GSD v1.22.0 | `AUTHOR_DESIGN_ONLY`；`HOST_PENDING`、`REPO_UNBOUND`、Q01–Q03 pending、H01–H12 hold |

### 2.4 必須明確處理的先後與邊界

1. **11-15 r4 → 11-17 R5 L0/L1/L2 → 11-21 R5 SST r2 是實際日期順序**。R5 11-16/17 文件把 R3 r4 當主要來源之一，但其 `AUTHOR_DESIGN_ONLY` 並不等於原 Domain 核准；R5 11-21 SST r2 只明確取代自己的 r1 作者正文，不能自動說已取代 R5 11-17 L0/L1/L2 或 R3 r4。
2. **不以 r4 覆寫較晚 R5／Phase 1 所引的 SST_PLP r2**。SST 11-21 在 Host 目標（v0.23.2 vs r4 v0.23.1）、FHS 七根退出與 92 DOC/81 H1 覆蓋上更晚；但只是 R5 作者分枝，不因此取得跨 corpus 的正式正典地位。
3. **R5 11-16/17 的 PLP 與 R3 11-15 r4 的關係列 open CR**：r4 是 R5 文件自身宣稱的主來源；R5 又在自己的作者 scope 以 `整合＋覆蓋＋取代` 修補自己的 r1。沒有任何 Original Reader 收據證明 R5 11-17 或 11-21 已正式取代 r4；亦無 R3 文件反向覆寫較晚 R5 的權位。兩者只能並列，按「同 Scope／同 OriginalID 才有資格，否則 AFFECTED_HOLD」。
4. **inventory 的 G0/G1/G2 桶不能直接作世代證據**：14 檔誤列 G0；校正提問／回答的 inventory 日為 11-13／11-16，但兩份正文封面都寫 2026-11-17（`校正提問:L3`、`校正回答:L3-L4`），已列 CR。


### 2.5 世代判定的操作規則與未解時間衝突

為避免把不同時間斷面混成同一世代，本報告採以下次序：先看 frontmatter `version/date`，再看封面「日期」或訊息 `message time`，最後才參考檔名或 inventory 的 `effective_date`；若同一文件同時含歷史引用日與正文日期，以正文自身版本宣告為準。例如 R3 技術選型藍圖的內文同時出現 11-05 與 11-06，但版本列明 `2026-11-06-r2-HERMES0225-SUBSTANTIVE-AUDIT-REPAIR`，故本報告記 G2、11-06；R5 校正提問／回答的庫存日雖是 11-13／11-16，正文封面卻同為 11-17，故只能並列為日期爭議而非逕選其中一天。由此可知，inventory 的 `generation_bucket` 在本次只是候選導航欄，不是世代事實；凡見 14 個「G0」且內容討論 SWOF-F、r4、2026-10 PIPD 修補者，都應先懷疑是內文引用日污染。

世代軸本身有三個層次：文件日期是作者寫下某一版本的時間；內容所指的來源年代是它引用哪一代資料；而正式效力則是原 Owner／Reader 對該 Scope 的接受。三者不能互相取代。舉例說，2026-10-13 的跨藍圖 r4 雖在 11 月前完成，但 r4 的「r4」是同一條作者整合文件的新修補版；2026-11-15 的 PLP r4 又是另一條微重構藍圖的 r4，兩者共享版本字串並不表示同一內容或同一權威。報告因而用「文件系列＋日期＋版本字尾」辨識，例如 `整合工程藍圖 r4（10-13）`、`PIPD-LS-PKG DOC-17 r2（10-19）`、`PLP 微重構藍圖 r4（11-15）`、`SST_PLP r2（11-21）`，不把單獨的「r4」當跨檔主鍵。

同樣地，R3／R5 的 G1 與 G2 不是連續正式版本。G1 的 SWOF-F／AQT／Taleb 系列多在討論「能否抽取共享能力、哪些外部輪子能試點」；G2 則是 11 月起把需求改寫為單一 PLP 入口、PH／WnM／B、PH00 Foundation Consumer 與可測退出。G1 文內許多「採納」字眼（如 ADOPT_SQS_SCOPED、DESIGN_REFERENCE_SEAM、REUSE_SELECTED）都是設計端路由，沒有原 Reader 回執；G2 即使把更多聲明改寫成 typed contract，也未把 G1 升格為已實作。這種「語義密度上升、證據等級未上升」是本研究語言必須特別標明的地方。

---

## §3 R3／R5 的全域產品、技術、功能、能力域素材

### 3.1 五域加治理域的分類框架

| 域 | 定義（依 R3／R5 用語） | 核心對象／數量 | 代表出處 |
|---|---|---|---|
| **產品域** | 單一 SQS-THC 金融產品主根，以 Parent+Delta 分交付階段；不是多套產品或多個 Agent OS | 1 個 ProductRoot；PH00 Foundation（非 Edition）、PH01–PH04；BL-01、BL-01S-PROPOSED、BL-02、BL-03；雙 FUO | r4 L48–126；方案 L33–158；R5 L1 §02–05、L2 §01 |
| **功能域** | 使用者／工程可觀測成果，不是服務或 UI 畫面 | F01–F16；每 PH 可獨立拒收；UX V01–V12 | r4 L60–81；方案 L160–181；R5 SPEC L30–55 |
| **能力域** | 七類 Native Entity 與 39 Canonical Capability，含 typed I/O、Owner、Writer、Requiredness | 7K＝199（1+39+94+16+18+12+19）；39 能力、94 Artifact、16 Composition、18 Lifecycle、12 Platform、19 Runtime；18 BASE | 鑑定報告 L74–133；4stage L98–325；R5 SPEC L258–267 |
| **方法／金融域** | 真正金融真相、時間、權利、風控與外部世界事實；不可由工具或 RAG 升格 | FiveClocks/PIT、R02/R09/R00/R13、6 WF/18 Phase、ICT 35+28+19+19、MS-CEP 42 | 鑑定報告 L350–359；4stage L63–79,L912–960；方案 L154–158 |
| **技術／整合域** | 可重用輪子、Runtime、資料與開發工具、薄 Adapter、外部 Provider、供應鏈 | 17 技術區塊；440 技術身份、513 Admission、54 Golden、378 Tool×Kind；8 SWOF Ports、7 FDA/XQ 槽、5 FHS Seams | 技術選型藍圖 L11–74,L1105–2547；4stage L991–1004；r4 L178–229 |
| **治理／證據域** | 區分唯讀、草稿、DEV、OPS、USER、RELEASE、FIN；分開 Owner/Issuer/Checker/Publisher | 20 Roles、21 Skills、12 WorkSurface、77 EX；Q/H/CR/TT；SourceSHA、OriginalID、POS/NEG、Claim ceiling | 鑑定報告 L381–434；r4 L613–658；R5 SST L976–1056 |

這裡的「域」是便於主報告彙整的分類透鏡，不是新增第八種 Primary Kind。原語料反覆要求原 ID、Requiredness、Owner 與分母不得被摘要壓平；本節所列數量全是登錄／追蹤分母，不是要部署的服務數。

### 3.2 七類 Primary Kinds（199）與能力族

R3 能力域鑑定報告明定：`7 Primary Kinds 是實體分類，不是七個產品`；總數 199 列分為：

- `PRODUCT` 1：SQS-THC canonical product identity（其他為 projection／composition，不另開產品）。
- `CAPABILITY` 39：見下方清單；`HARD=29`、`CONDITIONAL=10`（按鑑定報告各行 Requiredness 統計；不是 runtime 安裝數）。
- `ARTIFACT` 94：typed 產物、狀態與證據物件，各自有 Writer／Reader／effect；完整 94 名稱在鑑定報告 §07 與技術選型藍圖 §3.2。
- `COMPOSITION` 16：組合／工作面貌；`LIFECYCLE` 18；`PLATFORM` 12；`RUNTIME_UNIT` 19：後三類包含平台、生命週期與執行單元身分，不可直接當 49 個服務。完整分表見鑑定報告 §08、4stage §7。

**39 個 Canonical Capability（名稱／Requiredness：H=HARD，C=CONDITIONAL）**：

`001 Authority & Claim Routing (H)`、`002 Mission / Requirement Compilation (H)`、`003 Trading Domain Schema & Contract Versioning (H)`、`004 Taiwan Rule / Eligibility Admission (H)`、`005 PIT / Five-Clocks Data Admission (H)`、`006 Global Regime Context Compilation (H)`、`007 Taiwan Regime Context Compilation (H)`、`008 Evidence Stack Construction (H)`、`009 Universe & Candidate Funnel (H)`、`010 ICT Semantic Interpretation (H)`、`011 ICT Setup Qualification (H)`、`012 Scenario / Hypothesis Compilation (H)`、`013 Independent Risk / Survival Authorization (H)`、`014 Human Approval / Takeover Boundary (H)`、`015 Order Intent & Execution Plan Compilation (H)`、`016 Provider Binding / Parity / Readback (C)`、`017 Effect-Bounded Execution (H)`、`018 Reality Readback & Reconciliation (H)`、`019 Durable Workflow / Checkpoint Recovery (H)`、`020 Role / Skill / Prompt / SoD Binding (H)`、`021 ECP Need → Capability Closure (H)`、`022 Technology / Provider Admission (C)`、`023 Source / Memory / Context Grounding (H)`、`024 Replay / Case Reconstruction (H)`、`025 Quant Research Lifecycle (C)`、`026 PIT/OOS/Walk-Forward Backtest Validation (C)`、`027 Independent TQAEP Qualification (C)`、`028 Traceability / Migration Planning (C)`、`029 Release / Rollback / Drift Governance (C)`、`030 SWNDF Domain State / Data Brain Access (H)`、`031 DCCF Domain Computation (C)`、`032 FDA World Interface (H)`、`033 SRRF Reality Closure (H)`、`034 FAR Research Candidate Factory (C)`、`035 Controlled RSI Candidate Generation (C)`、`036 Controlled Evolution / Active Generation Promotion (C)`、`037 Operational Observability / SRE / DR (H)`、`038 Security / Privacy / Rights / Supply-Chain Defense (H)`、`039 Local Backtest Daily OHLCV Data Layer (C)`。

出處：鑑定報告 §06 L88–133、§07–08 L134–319；技術選型藍圖 §3.1–3.30；R5 L2 L586–693 再列十個 `HotSwap` 能力槽。

### 3.3 F01–F16：產品與工程功能域

| ID | 功能名稱／可觀測結果 | 最低／主要 PH | 重要負例 |
|---|---|---|---|
| F01 | 首次啟用／安全狀態／實例版本 | PH01 | 未測 Host 冒已安裝→`HOST_PENDING` |
| F02 | 資料權利／來源／許可到期 | PH01–04 | 撤權或 UNKNOWN→`RIGHTS_DENY` / `DATA_RIGHTS_HOLD` |
| F03 | FiveClocks／PIT／as-of | PH01–04 | 未來資料／未閉棒→`LOOKAHEAD_REJECT` |
| F04 | TWSE/TPEx 規則、日曆、交易日 | PH01–04 | 未知規則／假日→`MARKET_RULE_HOLD` |
| F05 | Context／Universe／EvidenceStack／空候選 | PH01–04 | 強湊候選→`EMPTY_SET_IS_VALID` |
| F06 | ICT/SMC MethodVariant 與技術解讀 | PH01–04 | 未閉棒／未知版本→`ABSTAIN` |
| F07 | Setup／Scenario／Trigger／Invalidation／Expiry | PH01–04 | 缺反證／期限→`NO_SETUP` |
| F08 | R09 獨立風控／NoTrade／Survival | PH01–04 | AI／Agent 覆寫 veto→`R09_DENY` |
| F09 | Paper／Replay／成本與可回放 | PH01–04 | Paper Fill 冒 Broker Fill→`TYPE_DENY` |
| F10 | 來源可重開報告／撤權關閉 | PH01–04 | 無法重開／撤權仍讀→`REPORT_HOLD` |
| F11 | 真 Repo 工程 E2E、Diff／TestRaw／Undo | PH01–04 | 假 HEAD／缺 Permit→`DEV_HOLD` |
| F12 | SWOF Shared ABI／8 Port ON-OFF parity | PH03–04 | 未證相容／OFF 破核心→`LOCAL_BASELINE_ONLY`／`SWOF_OFF` |
| F13 | SWN-AQTDT × MS-CEP 方法協同／OOS | PH02–04 | 重複證據／自升 Active→`METHOD_HOLD` |
| F14 | Durable／Provider-off／Stop／Resume | PH02–04 | UNKNOWN 盲重試→`OPS_HOLD` |
| F15 | 台股全日曆／XQ/XS 七槽適用 | PH02/04 | GUI ACK 當 Broker Fact→`BROKER_TYPE_DENY` |
| F16 | SRE／Release／Exit／撤回 | PH04 | CI green 當 R18→`NOT_RELEASED` |

出處：r4 L60–81 的原文功能列；方案 L160–181；能力鑑定報告 §04 L51–71。注意 `F01–F16` 的 16 是功能覆蓋面，不是 16 個服務，也不取代 199 產品實體。

### 3.4 產品階段、Kernel、窄腰與 Seam

- **產品階段**：`PH00` Foundation Fit（不是產品 Edition）；`PH01` BL-01 SQS-THC MVP；`PH02` BL-01S-PROPOSED Standalone Complete（不是已核准第四正式 Baseline）；`PH03` BL-02 SWOF_SQS-THC MVP；`PH04` BL-03 SWOF_SQS-THC Full。PH01 的金融 FUO-F 與工程 FUO-E 兩門獨立，不以一條 PASS 抵銷另一條（r4 L48–58、方案 L145–158、R5 L0/L1）。
- **五 Kernel**：`Financial Contract (fsdt)`、`Temporal (FiveClocks/PIT)`、`Knowledge/Provenance`、`Harness/WorkOrder/Receiver`、`Capability/Qualification`。它們是邏輯責任，不是五個微服務。
- **五金融窄腰**：Intent；Method/Analysis；Risk/NoTrade；External Execution Facts；Evidence/Reconciliation。R3 2026-11-15 已明文列出，原 Owner 仍未簽。
- **FHS 五 Typed Seam（R3 方案 §04.3）**：S1 Source/Intent/Profile→PI；S2 PI→PD/ECP/TQAEP；S3 PLAN/Policy→HGK Admission；S4 HGK Work→Runtime→World；S5 Raw/Oracle→Checker/Publisher。這五條是 FHS 的介面流程；Phase 1 多年來所稱的 `startup/build/CI/profile/runtime/GENIE/DEV-admission` 七根是「工程影響／依賴域」，R5 SST L370–382 仍採七根。二者正交，不可互換或硬把「五 Seam 證明七根」。
- **六金融 Workflow／18 Phase**：`WF-01 Quarterly Governance`、`WF-02 Monthly Baseline`、`WF-03 Weekly Intelligence`、`WF-04 TradingDay`、`WF-05 Research/Learning`、`WF-06 Incident/Recovery`。`WF-03` 週相位 W0 規則／來源預檢、W1 全球宏觀、W2 台灣市場、W3 證據、W4 eligibility、W5 Universe/Candidate、W6 ICT 方法、W7 Scenario、W8 WeeklyFreeze；`WF-04` 日相位 D0 時段／規則／PIT、D1 Candidate、D2 ICT semantics、D3 Setup Qualification、D4 Hypothesis、D5 R09 Risk、D6 R00/OrderIntent、D7 Provider/Effect、D8 Readback/Reconciliation（鑑定報告 L350–359；4stage L912–960）。這些 `W0..W8/D0..D8` 與工程 `PH/WnM/B` 不同命名空間。

### 3.5 技術域：17 區塊、440、513、54、378

**17 技術區塊（名稱依 2026-11-06 技術選型藍圖 §1.1 L55–73；R5 基座 §2 同）**：

`01 Native Agent Host`、`02 Coding Executor`、`03 Spec/PI/PD`、`04 Skill/TDD`、`05 Language/Schema`、`06 Local State`、`07 PIT Analytics`、`08 Numeric/ETL`、`09 Quant/Experiment`、`10 Knowledge/Retrieval`、`11 Chart/UX`、`12 GitHub CI`、`13 Agentic CI`、`14 XQ/XS Desktop`、`15 Risk/Finance`、`16 Observability/SRE`、`17 Supply/Scale`。

**五組不可相加的身份分母**：

| 分母 | 組成／定義 | 重要限制與出處 |
|---|---|---|
| 440 技術身份 | `ECP_TECH43 + NOBJ24 + DCCF62 + GLOBAL_TECH257 + TOOL54` | 五個 Original Namespace；有 Requiredness/Action 差異，不是 440 個依賴（方案 L190；技術藍圖 L1105–1111；L2 §06.3） |
| 513 Admission | 440 + 73 SWOF Workflow Routes | 73 Route 與 440 正交；不能與 199 再加總為平台數（方案 L191；技術藍圖 §6；R5 基座 L86） |
| 54 Golden | TOOL54 各工具的 POS/NEG/EDGE/SEC 預期測試型別 | 表列為 DESIGN_ONLY / NOT_QUALIFIED / EXPECTED_NOT_OBSERVED，不是已跑 54 個合格工具（技術藍圖 §6.7 L2110–2166） |
| 378 Tool×Kind | 54 Tool × 7 Primary Kinds | 依每個 Kind 的適用性、條件、不適用與效果邊界分欄，不是 378 個服務或實例（技術藍圖 §6.8 L2167–2547） |
| BASE18×TOOL54=972 | 候選基座與工具配對 | 只是候選組合，不能宣稱 972 份已存在或已合格（R5 基座 §2.1；技術藍圖 L2548–2550） |

另有：18 Brownfield BASE（SQS 五 Kernel／三 Profiles／資料層／XQ Read-watch／Fabric FDA 矩陣、Router、Lease、Adapter 等）；34 Legacy PI/PD＝18 PI＋16 PD；37 SQS Upgrade WP、43 L1 Master WP、50 Decision Disposition、20 Roles R00–R19、21 Skills（SK-T01..15 + EC-T01..06）、12 WorkSurface V01–V12、77 EX。這些均屬追蹤身份，不是安裝或角色部署數。

**12 WorkSurface 名稱**：V01 Mission/Weekly Context；V02 TradingDay Timeline；V03 Global/Taiwan Market Context；V04 Universe/Candidate Funnel；V05 Candidate Detail；V06 Risk/HumanGate；V07 Execution/Reality；V08 Replay/Performance；V09 Research/FAR/TQAEP/RSI；V10 Capability/Provider/Tool；V11 Incident/Ops；V12 Profiles/Sources/Freshness（鑑定報告 L362–379）。

**20 Roles 名稱**：R00 Human Trading Authority；R01 Mission Director；R02 Rule/Data Steward；R03 Regime Analyst；R04 Universe Engineer；R05 Evidence Analyst；R06 ICT/SMC Analyst；R07 Setup Qualifier；R08 Hypothesis Compiler；R09 Independent Risk Officer；R10 Execution Planner；R11 Execution Worker；R12 Position/Incident Controller；R13 Reconciliation Agent；R14 Replay Auditor；R15 Quant Researcher；R16 Independent Validator；R17 Tool/Skill Qualifier；R18 Release/Promotion Owner；R19 Knowledge Curator（鑑定報告 L385–407）。這些是角色身份，不等於 20 個持久 Agent 或 20 個真人。

### 3.6 方法域、外部整合域與 SWOF／FHS／GENIE 接口

- **ICT/SMC 101**：35 Objects + 28 Modules + 19 Workflows + 19 Grammars = 101。R3 能力報告與方案明示 Objects 標稱 35、原表只列 34（其中第 35 為 `RouteBackRecord` 候選），且 4stage 的 F-26..F-36 audit 有 `NO_EXACT_LOCATOR_IN_MICRO_BLUEPRINT`；R5 L1 CH-13 改寫為「34 upstream + 1 Owner Pending」，R5 SST r2 仍是 34/35 差額。名稱與 101 分母保留，不得虛構第 35 列已核准。
- **MS-CEP 42**：七關係 × 六 Fitness＝42 觀測格。七關係：同類互補、跨方法解歧、跨時間尺度、金融資料/結構、演算法與人、多 Agent/Workflow、跨域多模型。六 Fitness：F01 typed_match_rate、F02 latency_ms、F03 OOS_ci_and_n_effective、F04 cpu_seconds_and_TWD_cost、F05 risk_guard_violations、F06 replay_hash_match_rate（4stage L912–960）。每格是合成／設計，不是 42 個已量測風險判決；R3 MS-CEP v2.0.0-r2 自標 `NOT_INDEPENDENTLY_ACCEPTED / BLOCKED_EXTERNAL`。
- **SWOF 8 Shared Ports（4stage L991–1004；R5 SST L555–572）**：SW-01 FinancialDecisionProjection、SW-02 CapabilityResultEnvelope、SW-03 BoundedTaskExchange、SW-04 RiskSummaryProjection、SW-05 ScreenObservationEnvelope、SW-06 DomainOracleProjection、SW-07 ContractHandoffEnvelope、SW-08 ExternalFactProjection。全部只讀、effect `NONE`，S1/S2 零依賴；任 Port 缺 schema／Rights／Consumer ACK 就只降該 Port 至 `SWOF_OFF`，不得拖垮 SQS 核心。R5 技術基座另有一套作者候選語義（Source/ABI、FiveClocks、Method、Trial、Knowledge、Scenario、Stop/Resume、Ops），且自己標明未獲原 ABI；此為 §7 的 CR。
- **FHS 五 Seam／七根**：五 Seam 是 typed interface（S1–S5）；七根是工程影響域（startup、build、CI、profile、runtime、GENIE、DEV-admission）。R5 SST 11-21 把「逐步拆除 FHS 通用工程硬依賴；`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」列為唯一設計命題。FHS／SWOF 本身仍是 archive 作者設計，不可說已實作。
- **XQ/XS 七效果槽**：`watch_ui`、`radar_signal`、`xs_compile`、`xs_backtest`、`at_simulated_order`、`broker_external_event_read`、`broker_live_submit`。七槽分型、各有 Reader／Build／SKU／Session／Lease 限制；最後一槽永遠 `FIN_ORDER=DENY`，Paper／GUI 觀測不得當 Broker Fill（4stage L73,L991–1004；R5 SST L574–590）。
- **Taleb**：2026-10-07 藍圖的定位是「Survival/Ruin/Exposure/Reversibility/Bounded-Trial/Responsibility 語義大多已在既有 SQS/ECP/FSDT；不新增 Taleb Service、Agent、DB、Workflow、第二 IR、第二 Event Truth 或第二 Risk Authority」。候選工具為 skfolio、MAPIE、pyextremes、PyOD，僅研究比較／條件式 slot，不是金融正典。
- **AQT**：AQT v3 作 contract-hardening donor（22 DOC 來源；140 個 named technology disposition）；外部 OSS 為可替換機器，AQT 不做第二 Root／Data Brain／Validation Root／Execution Authority。
- **TW-ICT**：四十卷技術合冊是方法、語義、語法與外部來源，不是新 `TW-ICT-LS` Writer；TW-ICT/ICT/SMC 的 101 身份保留，不能被外部工具名替代。
- **R5 新分枝 92 DOC／81 H1／24 Wave**：SST r2 將 30 PIPD + 13 SQS 工程 + 30 TW-ICT FSDT + 19 Trading ECP = 92 份舊 DOC，及 19 PLP + 62 CH = 81 個不可壓平 H1 作保存目標；24 個 Canonical WaveID 分為 P0/P1/P2/P3/P4 = 3/5/6/5/5。92、81、24 是覆蓋追蹤分母，不是 92 個服務或 24 個已執行工作包。


### 3.7 域與 blocks 的關係：不可相加、不可互代、不可當服務

把 R3／R5 的素材放進統一透鏡時，要同時保有三條防線。第一條是**產品域只有一個根**：`SQS-THC Trading Intelligence Domain OS` 是唯一金融產品，PH01–PH04 是同一 Parent+Delta 的交付節點，BL-01S 只是 Proposed Gate；SWOF、GENIE、FHS、AQT、Taleb、TW-ICT 都是供體、方法、共享能力或消費者，不是並列的第二產品。第二條是**能力域與功能域不可互換**：F01–F16 描述使用者或工程可觀測成果，例如 PIT、R09、Paper／Replay、XQ 觀測；39 Canonical Capability 描述產品內部有 Writer／Consumer、typed I/O 與 Requiredness 的責任契約；94 Artifact 是物件與證據型別；19 Runtime Unit、12 Platform、18 Lifecycle 是執行與生命週期元件。把 F06「ICT/SMC 解讀」直接當成 35 個 ICT Object，或以 F15「台股全日／XQ」吃掉七個 FDA 槽，都會失去原分母。第三條是**技術域與治理域分帳**：17 技術區塊是選型邊界，440 是五個命名空間的具名工具身份，513 是再加 73 條 SWOF Workflow Route 的准入投影，54 Golden 與 378 Tool×Kind 是測試預期與適用性矩陣；它們全部可以拿來追蹤，不是 17、440、513、54、378 個待部署服務。

若以層次重述，這個 domain map 可以看成六層：一、金融 Product/Truth 層（五 Kernel、PIT／Rights、R02／R09／R00／R13、R16／R18 邊界）；二、研究方法層（ICT/SMC 101、MS-CEP 42、Taleb Survival、AQT contract hardening、SWN-AQTDT 方法變體）；三、能力與資料層（39 Capability、94 Artifact、SWNDF、DCCF、Storage4／Memory3 候選）；四、產品交付與工作流層（PH00–04、六金融 WF／18 Phase、12 WorkSurface、F01–F16、24 WnM）；五、工程控制層（Codex、Hermes 候選、SBL/PIPD、HGK、AES 研究映射、HGK/GRANT／Effect 邊界）；六、外部技術與證據層（17 區塊、440/513/54/378、GitHub CI、SBOM／SLSA、XQ／FDA）。R5 SST 11-21 新增的 92 DOC／81 H1、21 Typed Views、7 個薄 Ledger、6 個 Receiver、12 UX Scene、4 Storage＋3 Memory，屬於「舊冊承接與介面契約」層，不是七套新平台或額外產品功能。這個層次映射可讓 Main 的總表把每一列同時標「域類型、原 ID、世代、Requiredness、Owner、目前證據級」而不把異質數量相加。

最後，四個易被誤讀的集合要拆開：`7K＝199` 是產品與能力實體；`INFRA TECH＝440／513` 是工具／技術准入身份；`ICT 101／MS-CEP 42` 是方法語義與 Fitness 観測；`92 DOC／81 H1／24 WnM` 是舊冊和 Program 覆蓋。R5 校正回答 §9.2 已逐行列明 199、231、440、513、54/378、101/42、37/43/50/34、20/77/21/12、FHS 22WP/36Edge/149 Child、PLP19/CH62 均是各原 Namespace，不能以一個總數關閉其他集合。Taleb 與 AQT 只作學派／契約供體；TW-ICT 四十卷只作方法來源 corpus，不新增 `TW-ICT-LS` Writer。此種分帳比再創造一層「總 Domain OS」更符合 R3／R5 自己的最小充分架構原則。


### 3.8 五域資料在後續總表的用法與防重複規則

Main 作 canonical synthesis 時，建議先為每一列定義「域類型」再談是否合併，而不是按名稱相似自動去重。產品域只用一條 `SQS-THC Trading Intelligence Domain OS` 作根，所有 BL／PH／F 只是掛在根下的 Parent+Delta 或可觀測面；能力域則以 `SQS-CAPA-001..039` 等原 ID 為主鍵，並保存它的原 Writer／Consumer／Requiredness；功能域的 F01–F16 在每一個 PH 只是適用性與驗收投影，不能生成新的 F ID；技術域以 440 表的 namespace::ID 為鍵，不可把同名工具在不同 namespace 的角色合併；治理域的 Q、H、CR、TT、Decision 各自是不同資料集，不能拿 Q01–Q03、H01–H12、SST-CR-01–18、50 Decision 互相取代。這種做法的好處是：同一名詞在不同域出現時（例如「NoTrade」同時是功能 F08、五窄腰之一、R09 的輸出與研究合法終態），總表可保留多筆有原 ID 的投影，同時用 relation 欄指明它們的父子／投影／驗收關係，而不是壓成一列。

兩類合併要特別禁止。其一是「依名詞合併技術」：`Temporal` 在 R3 語料可以是 FiveClocks/PIT 的原 temporal Kernel，也可以是外部 Temporal 工作流引擎；`Knowledge` 可以是 SQS Knowledge Kernel，也可以是 SWNDF、RAG、CQRS 或知識圖譜；`Hermes` 可以是 Desktop Host 也可以是 Profile 名稱；若按字面合併，會把金融時間真相與外部編排候選混成同一物件。其二是「依數量合併平台」：把 199、231、440、513、54、378、92、81、24 當成同層規模相加，或將 54 Golden 的測試列當成 54 個可用工具，都會直接違反原檔的反降級規則。正確的 master table 應以「原 ID、原 namespace、來源 SHA、世代、evidence ceiling、conflict/CR 關聯」作聯合鍵，允許同一 substance 在多個 view 重現，但只能有一個 canonical writer 和一個 canonical source。

另外，本 lane 建議將「不變量」單獨建域或建欄，而不要把安全邊界混進一般能力計數。例如 R09 否決、R00 人類批准、R13 Broker Fact、R16 獨立批准、R18 發布、FIN_ORDER DENY、Paper≠Broker、NoTrade 合法、PIT 不可回頭，這些是不隨工具版本或世代改變的產品不變式；它們與 F01–F16 的可觀測面有交會，但不是可任意勾選的 feature。將不變量與 capability 並列時，應標其 source、owner、negative test 與「永不可由 AI/工具替代」的邊界，否則在後續把 AES／外部工具引入時，很容易把治理不變量誤讀成可由新平台重構的舊技術。

---

## §4 目前最新外部技術選型／輪子清單

### 4.1 判讀規則

下表把「最新」分三層：`G1`（R3 2026-10）、`R3 r4/方案`（11-15）、`R5 最新作者候選`（11-16～11-21）。優先呈現較晚 R5 SST r2 的 target，但保留 r4 的版本與任何衝突。Requiredness 只引用原檔：`HARD` 是來源義務，不是今天已安裝；`DESIGN_SELECTED/NOT_INSTALLED`、`OPTIONAL_EVAL`、`RESEARCH_ONLY`、`DEFER_NOFIT`、`FIN_ORDER=DENY` 均沿用原詞。所有實際 Binary、License 全文、Tag/Commit、Host/OS/ACL、First API call、Consumer ACK 均為 **GAP**，不得由 URL 或 Release 頁補齊。

| 類別／工具 | 最新版本或狀態（文件層） | Requiredness／建議 | 證據與缺口 |
|---|---|---|---|
| Native Host｜Hermes | R5 SST 11-21 target **v0.23.2**（TARGET、HOST_PENDING、NOT_INSTALLED）；R5 L1/L2 11-17、r4 11-15 目標 **v0.23.1**；R3 技術藍圖 11-06 G1 是 **v0.22.5** | Native-first 設計首選；不得當唯一必要硬依賴；Windows 真機 Binary／Profile／First API 全 GAP | r4 L138,L161–176；技術藍圖 L7,L57,L74；R5 L1 L4625；R5 SST L23,L426,L503。v0.23.2 與 0.23.1 衝突列 CR |
| Coding Executor｜Codex CLI/SDK | 原 SQS/Codex 既有，版本未 pin；`REUSE_EXISTING_FIRST`；不得以 Hermes 模型名代替 | 工程 FUO-E 首選有界執行器；需真 Repo HEAD、ACL、WriteSet、原 Issuer；License/方案 GAP | 技術藍圖 L58,L77–87；R5 L2 L586–600；R5 SST L432,L611 |
| Specs/PIPD｜原 SBL `integrations/pipd/` | 唯一 Canonical Writer；R5 作者技能 `sbl-tpm-sp` 只做 planning；未執行原 Compiler | 原權威保留；不解爲已安裝；Windows/原 Reader GAP | r4 L147,L186；方案 L259；R5 技術基座 §0（L29–L43）；R5 SST L337,L433 |
| Spec view｜OpenSpec | R3 2026-11-06 是 v2.0.0；R5 11-16 也寫 v2.0.0；R5 11-17 L1 引 v2.0.0；R5 11-21 SST target **v2.1.1 AUTHOR_CANDIDATE** | `OPTIONAL_EVAL`／可選 lossless view；不得第二 PI/PD SSOT；無 Host/License/Install 證據 | 技術藍圖 L202；R5 base L173；R5 SST L434,L460,L504。`/opsx:*` 舊指令與 `.agents/skills/` 版本差需 pin |
| Spec view｜GitHub Spec Kit | R5 11-16 base v1.4.0、校正回答 11-17 記 v1.4.1 可見；R5 11-21 SST **v1.4.3 AUTHOR_CANDIDATE** | `OPTIONAL_EVAL`；只能 draft/plan/tasks 方法，不得 duplicate writer；版本/安裝 GAP | R5 base L174；校正回答 L39；R5 L1 L4631；R5 SST L461,L505 |
| TDD/review 方法｜Superpowers | **v7.0.2**（R5 11-16/17/21 一致） | `OPTIONAL_EVAL`；只借 TDD/RootCause/review；不可自簽 R16 | 技術藍圖 L202；R5 基座 L175；R5 L1 L4632；R5 SST L436,L506 |
| Review 方法｜gstack | R3 r4 引 **v1.99.2.0**；R5 11-16 基座及 R5 11-17 L1 記 **v1.99.5.0**；R5 11-21 SST 候選 **v1.102.1.0** | `REFERENCE/EVAL_ONLY` 或 `RESEARCH_ONLY`；不得當 R16／第二 AgentOS；三版本衝突需 pin | r4 L202；R5 基座 L176,L282；R5 L1 L4633；R5 SST L507 |
| Agent 編排方法｜GSD Core | R5 SST **v1.22.0 AUTHOR_CANDIDATE** | `RESEARCH_ONLY`；不引入第二 queue | R5 SST L439,L508 |
| 其他方法｜mattpocock-skills、Microsoft AutoGenesis | mattpocock-skills `RESEARCH_ONLY`；AutoGenesis `UNPINNED_SOURCE_NAMED`，只 GUI backend research | 不預設安裝；GUI 仍需 FDA/Lease，不走 click 路徑 | R5 SST L438,L509–510；技術藍圖 §5 |
| Python／Schema／測試｜Python、Pydantic、JSON Schema 2020-12、uv、pytest、Hypothesis、Ruff | ECP_TECH01–05 等原 **HARD**；R5 SST 先 Python 3.11 + stdlib unittest，pytest/Hypothesis/Ruff 只在 stdlib 不足時 EVAL；uv 作可回退 lock | `HARD_SOURCE_OBLIGATION + FITGAP_HOLD`；不能因方案寫 EVAL 就降低原 HARD；實際 interpreter/license GAP | 技術藍圖 L61,L1113–1117；R5 基座 L68,L88；R5 SST L431,L483–484,L513–514 |
| Local State｜SQLite/FTS5/WAL、Hermes Kanban SQLite | 原基座，SQLite WAL/FTS5 若既有才沿用，否則 file/grep fallback；Kanban Done≠World Done | 建議重用；不建第二 Canonical Queue/State DB；WAL 非分散式 DB | r4 L189；R5 基座 L438–441；R5 SST L429,L478 |
| PIT Analytics｜DuckDB、Parquet、Arrow、Polars、pandas、NumPy、SciPy、TA-Lib | DuckDB/Parquet ECP **HARD**，Arrow **SOFT/CONDITIONAL**；NumPy/SciPy/pandas 重用；Polars/TA-Lib 條件式 EVAL | 保留原資料層；不默認升級 DuckDB 格式；TA-Lib 非 ICT Truth；版本/License/Windows GAP | 技術藍圖 L63–64,L1120–1121；r4 L151,L190；R5 基座 L442–443；R5 SST L430,L470–471 |
| Quant research｜FAR/AMSE/TrialRegistry、MLflow、Qlib、skfolio、MAPIE、pyextremes、PyOD、vectorbt、NautilusTrader | ECP TECH14/15（MLflow/Qlib）**HARD**，但 DOC17 初選 RESEARCH_ONLY；須原 R17 Fit/Gap；其他工具列研究候選 | **未解 Requiredness 衝突**：不可由作者降 OPTIONAL，也不可預設安裝；OOS/成本/R09 不可被研究工具覆寫 | 技術藍圖 L65,L74,L1126–1127,L1107；Taleb L22；R5 基座 L72,L84,L443；R5 SST L446 |
| Knowledge/Retrieval｜SWNDF、FTS5、BM25、向量／GraphRAG | 原 SWNDF + FTS5/BM25；向量、GraphRAG、pgvector、Neo4j 只在 recall/rights/TTL 實測缺口才試 | 不預裝 GraphDB／第二 RAG；撤權必須 cascade；資料 rights GAP | 技術藍圖 L66；4stage L69,L71；R5 基座 L73,L444；r4 L193 |
| UX／Chart｜Hermes Desktop Plugin SDK、Lightweight Charts、Streamlit | Hermes v0.23.1/0.23.2 Desktop/Plugin SDK；Lightweight/Streamlit 條件式；12 Vxx 是設計不冒已裝 | 首切片 V02/V05/V06/V08；Plugin ESM/Loaded/Host ABI 未證→`UX_NOT_QUALIFIED` | 技術藍圖 L67,L194；R5 基座 L74；R5 SST L445,L484 |
| CI／Agentic CI｜GitHub Actions、Actions Lockfiles、gh-aw | GitHub Actions ECP **HARD**（TECH24）；full SHA pin/lockfile 若已有；gh-aw 只讀 optional triage | CI green≠R16；不得自動 merge/release；Repo/ACL/Runner GAP | 技術藍圖 L68–69,L1136；r4 L195；R5 基座 L75–76；R5 SST L513 |
| Supply-chain｜SBOM、SLSA、Sigstore、OpenSSF、Attestation、Syft/Cosign | ECP TECH27–30（Attestation/SLSA/Sigstore/OpenSSF）**HARD**；R5 SST conditional release；Syft/SPDX/CycloneDX 候選 | Release 適用才逐版本做，不得 SBOM／簽章自嗨成 R18；license/tag/verify GAP | 技術藍圖 L1139–1142,L2161–2163；r4 L200；R5 基座 L80；R5 SST L449,L515 |
| SRE/Observability｜Journal、OpenTelemetry、Prometheus/Grafana | OpenTelemetry ECP **HARD**；Journal/Incident/LastGood 原基座；不預設整套 | 受影可觀測需 scope review；不建第二 Ops SSOT；實裝 GAP | 技術藍圖 L72,L1131；4stage L991? 實為 r4 L199；R5 基座 L79,L450；R5 SST L447–448 |
| XQ/XS/FDA｜Fabric FDA Router/Lease、XQ/XScript、pywinauto/UIA、Cua/UFO² | XQ/XS ECP **HARD**（TECH42）；應使用原 FDA Router，七槽分型；pywinauto 等只可能 backend/adapter | 最後 `broker_live_submit` 永遠 DENY；exact Build/SKU/Session/Lease；原 FDA/Market rights GAP | 技術藍圖 L70,L1154；4stage L73,L991–1004；R5 基座 L77,L448；R5 SST L580–590 |
| 重型編排／儲存｜Temporal、Restate、LangGraph、CrewAI、AutoGen、Kafka、Redis、Kubernetes、Neo4j、PostgreSQL、Docker/OCI | R3 4stage 限原 Reader 證實瓶頸才做互斥試點；r4 明列非單機預設；R5 SST 把 LangGraph/CrewAI/AutoGen/Temporal 列 NOT_ADOPTED | `DEFER_NOFIT`／`NOT_ADOPTED`；不新增第二 queue/scheduler/DB；僅具名 Need、SLO/成本/退出證據才評估 | 4stage L69；r4 L200；R5 基座 L33,L182；R5 SST L450,L516；R3 技術藍圖 L73 |
| 市場資料／Provider｜TWSE/TPEx、FinMind、Shioaji | TWSE/TPEx 官方規則作 RuleSnapshot；FinMind 條件式歷史、Shioaji 條件式歷史/即時；R5 SST 全部 `UNPINNED_SOURCE_NAMED` | 不得以資料商功能推得交易權；Rights/Purpose/Expiry/retention 未授權 GAP；Shioaji 只設計讀路徑 | 4stage L69; R5 基座 L76–78,L440?；R5 SST L511–512,L517–520 |
| 研究映射用語｜AES、CKRS、PA-ASES | R3／R5 文件字面 **0**；只在 Phase 1／Phase 2／本輪研究提出的替換映射 | 只能作後續研究／工程設計候選，不是 R3/R5 已選工具，更不能取代原金融 Owner | inventory keyword counts；Phase 1／Phase 2 baseline；本報告 §5 |

### 4.2 選型上的共同限制

1. **Requiredness 與 Install 分離**：技術藍圖的 440 表以原 Namespace／ID 保留 `HARD`、`SOFT/CONDITIONAL`、`EVAL_ONLY` 等差異；`HARD_SOURCE_FITGAP_HOLD` 表示來源義務衝突尚未由原 R17 解掉，不是已安裝或已合格。
2. **版本漂移不能自動升版**：Hermes v0.22.5 → v0.23.1 → v0.23.2、OpenSpec v2.0.0 → v2.1.1、Spec Kit v1.4.0 → v1.4.1 → v1.4.3、gstack v1.99.2.0 → v1.99.5.0 → v1.102.1.0 都是文件觀測，仍需 Tag/Commit、License、Windows Binary、Host Probe 與原 Owner 決定。
3. **外部工具不取得主權**：所有 `DESIGN_DEFAULT=ON`、`SELECTED`、`REUSE_EXISTING_FIRST` 均不等於 `INSTALLED → BOUND → INVOKED → VERIFIED → ORIGINAL_ACCEPTED`。Prometheus/Grafana/MLflow/Qlib/OpenTelemetry 等不能取代 R09/R13/R16/R18 或建立第二 Trial/Ops SSOT。


### 4.3 目前選型的工程判讀（研究建議，不是批准）

把上述輪子清單分成「可立即重用的既存資產」與「文獻上的候選」會更清楚。**既存／可重用類**是原 SQS/FSDT 五 Kernel、18 Brownfield BASE、SBL `integrations/pipd/`、HGK Issuer、Fabric FDA Router/Lease、原 R09/R00/R13/R16/R18、既有 Python／SQLite／FTS5／DuckDB／Parquet／Arrow／pytest/unittest、Git 與原 CI。這些即使是「建議重用」，仍要由真 Repo HEAD、ACL、版本與 License 探測；R5 反覆使用 `REPO_UNBOUND`、`HOST_PENDING`、`NOT_OBSERVED` 正是為避免把路徑存在當成資格。**條件式候選類**是 Hermes 原生能力（v0.22.5→v0.23.1→v0.23.2 的版本漂移）、Codex CLI/SDK 的 bounded DEV、OpenSpec/Spec Kit 作 lossless view、Superpowers 作 TDD/review 方法、pytest/Hypothesis/Ruff 作 stdlib 不足的測試補強、MLflow/Qlib 作研究比較、pywinauto/UIA/Cua 作 FDA backend、OpenTelemetry 作受影追蹤、SBOM/SLSA/Sigstore/OpenSSF 作 Release 供應鏈。這些的共同狀態是「Need／License／Windows ABI／First API／Consumer ACK 未綁定」，不能因技術藍圖或 GitHub Release 頁面就升級為 `INSTALLED`。**預設延後／不採用類**是 Temporal、Restate、LangGraph、CrewAI、AutoGen、Kafka、Redis、Kubernetes、Neo4j、PostgreSQL、向量 DB 與第二套 Agent OS；除非原 Reader 在明確 Scope 證實吞吐、可靠性、HA 或 Recall 缺口，並由原 R17/Owner 准入，否則不應在單機 MVP 先鋪基礎設施。

就 Requiredness 而言，至少有三種不可混同的陳述：`HARD_SOURCE_OBLIGATION` 是原 ECP／DOC17 的來源義務（例如 Python、Pydantic、JSON Schema、pytest、Hypothesis、Parquet、DuckDB、MLflow、Qlib、OpenTelemetry、GitHub Actions、Attestation、SLSA、Sigstore、OpenSSF、XQ/XS 等表列）；`DESIGN_DEFAULT` 是作者候選配置，只在合法 Need／Host 下提議預設供應者；`Admission State` 是實際是否已安裝、已綁、已調用与已驗證。R3 r4 與 R5 SST 都把這些欄位分開，R5 11-21 更用 `SELECTED→INSTALLED→BOUND→INVOKED→VERIFIED→ORIGINAL_ACCEPTED` 六段，結尾自檢仍列 `HOST_PENDING`、`REPO_UNBOUND`、`8/8_DESIGNED_NOT_BOUND`。因此本 lane 對「最新外部工具」的建議只能是：保留版本觀測、採版本 pin 與條件式評估；對已有原基座先重用；對任何新工具先要求原 ID/Need、License、Tag/Commit、Windows Binary SHA、First API Raw、Negative/ProviderOFF、原 Consumer ACK 與 Exit；缺一維持 HOLD。這既不是拒絕所有工具，也不是把 17 區塊變成 17 個安裝清單。

另外要區分「原始文件所稱的最新」與「本報告日後可能查得的最新」。R5 L1 11-17 的公開研究列 Hermes v0.23.1、OpenSpec v2.0.0、gstack v1.99.5.0；僅四天後 R5 SST 11-21 已是 Hermes v0.23.2、OpenSpec v2.1.1、Spec Kit v1.4.3、gstack v1.102.1.0。這種快速漂移說明版本欄必須帶「作者觀測日與來源」，不能寫成永久的「最新」。本 lane 沒有新跑外網查核，所以 §4.1 的最晚值是「R5 文件中的最新 relevant candidate」，不是 2026-12-26 的 live registry；此點列為 `GAP-WEB-L3`。


### 4.4 選型取捨：為何「最新可讀」不等於「現在要換」

R3／R5 的方法論實質上是一套反過度工程化的選型手冊，而非單純的技術百科。其順序大致是：先讀原 Owner／現有 BASE，再找已合格的原生能力，接著才是有記錄的 OSS／薄 Adapter，只有存在可觀測 FitGap 才新增服務；每進一項都要留下 Need、原 ID、Requiredness、Owner、版本、License、OS/Host、成本、安全、POS/NEG、ProviderOFF、退出與 Rollback。這個順序的重點是讓「不採用」成為合法決策，也讓「先保留原狀」不被誤解為技術落後。例如 R5 技術基座明言先否決單機先架 K8s／Kafka／Redis／Temporal／Restate／Neo4j，不是因為它們沒有功能，而是沒有同 Scope 的瓶頸與維運能力證據；SST 又將 LangGraph／CrewAI／AutoGen／Temporal 放入 `NOT_ADOPTED`，就是同一原則的延續。

對最新工具名單的合理建議因此不是「裝哪個」，而是「以哪個狀態欄記錄」。若工具只是文獻上的 candidate，就記 `SOURCE_NAMED_AUTHOR_CANDIDATE`、`NOT_INSTALLED`、`UNVERIFIED`；若已有專案內使用事實但未經外部 Reader 核，就記 `REPO_EXISTING_UNVERIFIED`，保留原版本、License 與 LastGood；若屬於原 HARD 而找不到合格方案，記 `HARD_SOURCE_OBLIGATION + FITGAP_HOLD`，不得因 MVP 而不列；若只是體驗或效能可能性，則記 `EVAL_ONLY` 或 `REFERENCE_ONLY`，等待有可比 baseline 的 Pilot。R5 基座 §5.2 與技術藍圖 §12.2 都把「減了多少」放在 wall time、CPU/RAM、token、維護行數、新增依賴、更新頻率、資料遷移、NEG/SEC 漏判、權限面與退出分鐘數的實際量測；沒有這些量測，就不宜把新工具列成產品承諾。

另外，R3／R5 的工具目錄是作者研究，不是 License clearance。GitHub repo 的 MIT 只涵蓋該 repo 的可見程式碼，不代表綁定的模型 API、資料 feed、桌面商業 SKU、券商 API、XQ/XS 授權或第三方服務都免費或可用；R5 校正回答 L453 已把這個區別寫明，R5 SST §06.2 也把每一項目列為官方來源的有限推論。故在本報告對外部工具的建議中，一律把 `License/Cost/Windows/Host/FirstCall` 視為未驗 GAP；任何後續工程若要把候選變成實際安裝，必須先由預算與原 R17 權限合作完成，而不是由研究 lane 代替 Owner 承諾。

---

## §5 SWOF／FHS 未證基座 → AES 全棧／全內鏈或外部工具取代分析

### 5.1 baseline 與新增證據的分帳

Phase 1 baseline 已作「AES 1.0.0 薄控制面 + CKRS 0.7.0 證據平面」的七根與八 Port 取代矩陣（`R0_PHASE1_BASELINE/ckrs/research-report.md:L495-L625`）；Phase 2 再加入 FHS S1–S5、`PH00`、WnM/B 與 R3 465 母數的整合（`R0_PHASE2_BASELINE/ckrs/research-report.md:L185-L234,L459-L558`）。本 lane **不重複把 AES 的 local TEST_ENV_ONLY 收據升格**，只回答「R5 11-16～11-21 相較 Phase 1/2 有什麼新證據、變化與衝突」。

R5 新增的關鍵是：11-16 基座正式把 r4 的 PLP 需求往 17 技術區與 24 WnM／B 施工基座收束；11-17 L0/L1/L2 把 24 個 Canonical WaveID、81 個 H1 與 92 DOC 保留，且明說 `OWNER_PENDING` / `HOST_PENDING`；11-21 SST r2 把「移除 FHS 通用工程硬依賴、`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」寫成設計命題，並把 Hermes 目標推進到 v0.23.2。這些是更強的**需求收斂**，不是更能證明 SWOF/FHS 可跑；相反，R5 自己明定尚未綁定原 Reader、Host、Repo，Q/H 仍 open。

### 5.2 FHS 七根 → AES 全棧／全內鏈（承 Phase 1／2，加入 R5）

| FHS 原影響域 | 原需求 | AES／CKRS 承接（研究映射，非 R3／R5 已採納） | 保留的邊界／首錯 |
|---|---|---|---|
| startup | FHS 不可成為啟動硬依賴；SQS 需能 Cold Start | Native Codex Goal + AES GoalCard/GoalBinding + CKRS brief；FHS OFF 仍可 READ/DRAFT | 缺 Host → `HOST_PENDING`；不建第二 scheduler |
| build | 真 Repo build／toolchain／依賴可重播 | Git/Python + AES TRC 工具准入（pin/license/probe/consumer/rollback）+ CKRS evidence | `aes loop audit` 仍是本地 packaged runtime `FAIL_CLOSED`（Phase 1）；不得把 TRC 缺件補成 PASS |
| CI | CI 需真 test/negative evidence，不等 R16/R18 | Verification JIT + Acceptance/ReviewerReceipt + CKRS report-audit/manifest | CI green、作者自測、hash 存在不得冒充獨立 Checker |
| profile | Profile/Role/SoD 不能當 Issuer/Checker | LaneMatrix + bounded subagents + disjoint worktrees；單一 Owner 不等於合併多個保護 Principal | 名稱 `risk` 不等 R09；越 scope/雙 dispatcher → DENY/HOLD |
| runtime | 長任務、DAG、Stop/Resume、未知效果 | Native Codex 唯一 scheduler + AES state ledger + CKRS O0–O8 DAG + ExecutionGrant/Lease/EffectAttempt | 第二 queue、UNKNOWN 盲重試不得；AES local receipt 只 `TEST_ENV_ONLY` |
| GENIE | GENIE 只是另一產品／可選共享能力 | CKRS read-only evidence/handoff + AES providerOFF/optional typed ports | Port 不得成硬依賴或新增 Issuer；`SWOF_OFF`/`GENIE_OFF` 下 SQS Core 仍可用 |
| DEV-admission | WorkOrder/Grant/WriteSet/WorldRaw 受權 | AES PlanRevision(CAS)、HostReceipt、DispatchTicket、Lease、EffectAttempt、Repo readback + CKRS 交付 manifest | 無 Grant/stale plan/未授權寫入 → DENY；AES 不取代 HGK 正式 Issuer 或 R16/R18 |

**FHS 五 Typed Seam（R3 方案 L243–253）→ AES/CKRS**：S1 Source/Intent→PI：AES GoalCard/GoalBinding + CKRS OutcomeContract；S2 PI→PD/ECP/TQAEP：PlanRevision/LaneMatrix + 原 SBL/PIPD Writer/Late Binding；S3 PLAN/Policy→HGK Admission：AES HostReceipt/activation/read-only handoff 僅供 scope proof，HGK Issuer 不轉移；S4 HGK Work→Runtime→World：Native Codex scheduler + DispatchTicket/DelegationReceipt/LaneLease/EffectAttempt + repo readback；S5 Raw/Oracle→Checker/Publisher：CKRS evidence/challenge + AES reviewer/acceptance/manifest，R16/R18 仍由原 Principal 簽。此為 Phase 1／2 與本 lane 的合成，不是 R5 SST 的明文 AES 採用。

### 5.3 SWOF 八 Shared Ports → AES／CKRS read-only

| Port | R3／R5 原義（作者設計） | AES／CKRS 承載（研究映射） | 不可移交的權利 |
|---|---|---|---|
| SW-01 FinancialDecisionProjection | 已去識別研究結論、`no_trade`、狀態 | CKRS report/evidence ledger/manifest/handoff，只讀投影 | 不回寫金融決策；NoTrade 保持 |
| SW-02 CapabilityResultEnvelope | 工具結果、citations、validation_scope、known_at | AES TRC receipt + CKRS evidence/challenge | citations／工具收據不是金融 Oracle |
| SW-03 BoundedTaskExchange | task_id、origin/destination、action、deadline、budget | AES DispatchTicket/DelegationReceipt/LaneLease/budget | 不新增 Issuer；`broker_submit` 永久 DENY |
| SW-04 RiskSummaryProjection | 原 R09 veto 的只讀摘要 | 保存原 R09 scope/constraint evidence 的唯讀卡 | AES 不可生成、解除或投票覆寫 R09 veto |
| SW-05 ScreenObservationEnvelope | FDA/XQ 畫面、lease、window、build | CKRS operator-fed read-only intake（明標非直接抓取）；真 raw 另驗 | GUI ACK ≠ BrokerFill；不放寬 FDA/HITL |
| SW-06 DomainOracleProjection | synthetic fixture、expected predicate | CKRS challenge + AES acceptance/oracle digest | mock／synthetic Oracle 不冒 R16 qualified |
| SW-07 ContractHandoffEnvelope | PI/PD/admission、effect_prohibited | AES GoalBinding/PlanRevision/activation/CKRS binding/DeliveryManifest | Handoff 不是 execution permit |
| SW-08 ExternalFactProjection | R13 已對帳 BrokerFact 摘要 | 只收已授權 read-only raw hash/locator；缺則 HOLD/OUT_OF_SCOPE | 不在 AES 重建 R13 Broker Fact |

八 Port 的最低共同 requirement 是 Producer/Consumer／ABI／RightsEpoch／SourceSHA／KnownAt／Expiry／ProviderOFF／Consumer ACK；每 Port 至少測 field-missing、WrongProducer、WrongConsumer、RightsRevoked、KnownAtFuture、SchemaDrift、ProviderOFF 等負例。R5 SST 11-21 的結尾自檢是 `shared_ports: 8/8_DESIGNED_NOT_BOUND`、`H06` 原 ABI 未得，這正是「不能說已取代」的證據。

### 5.4 新證據、變化與衝突

1. **新證據加強「移除 FHS 硬依賴」的方向**：SST r2 L68 把 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 下 MVP/Full 仍可用寫成唯一命題，L370–382 以七根退出圖要求逐條 `SourceSHA→AST/Config/RuntimeTrace→NativeEquivalent→Shadow POS/NEG→Consumer ACK→ProviderOFF`。這支持 Phase 1 的「FHS 只作需求／影響域、AES 承接工程控制」推論，但仍只是作者設計。
2. **新證據加強「SQS 金融主權不可取代」**：R5 L0/L1/L2 與 SST 均把 `src/kernel/fsdt`、temporal、knowledge、harness、capability、R09/R13/R16/R18 留在原位；SST §09.2 首批不改 `fsdt`。因此 AES 只能被研究為薄控制面／證據面，不能取代金融 Kernel。
3. **新證據使工具邊界更嚴**：SST 11-21 增加 Hermes v0.23.2 Target、OpenSpec v2.1.1、Spec Kit v1.4.3、Superpowers v7.0.2、gstack v1.102.1.0、GSD v1.22.0 的作者候選狀態，逐項標示 Host/License/Install `UNVERIFIED`。R5 base L33 明確反對為熱門度先架 K8s/Kafka/Redis/Temporal/Restate/Neo4j；SST L516 把 LangGraph/CrewAI/AutoGen/Temporal 列 `NOT_ADOPTED`。
4. **新衝突 1：版本目標漂移**。R3 r4 / R5 L1/L2 以 Hermes v0.23.1，R5 SST 11-21 改 v0.23.2；未見同一 Scope 的 Owner 決議或原 Host 實測。不是自動升版。
5. **新衝突 2：兩套 SW Port 語義**。4stage／SST 的 8 個 official-ish 作者候選（FinancialDecisionProjection 等）與 R5 基座 §6.3 的 8 個候選語義（Source/ABI、FiveClocks、Method、Trial…）不同；R5 自己說候選 mapping 未獲上游 ABI，故只能維持 `SWOF_OFF`，列 CR。
6. **新衝突 3：文件層級未正式 supersede**。R5 11-21 SST 自標 `USER_DIRECTED_DESIGN_ACTIVE` 只在作者正文取代其 r1，不改 92 原 DOC、81 原 Reader、R3 r4 或 R5 11-17 L0/L1/L2；`legacy_supersession: SUPERSESSION_PENDING`、`statement` 明確「不聲稱已正式替代」。
7. **literal AES／CKRS 仍為 0**：新證據絲毫不改變「AES/CKRS 是 Phase 1/2/3 研究映射，不是 R3/R5 已選技術」的事實；Phase 1 baseline 亦保留 AES `loop audit FAIL_CLOSED` 與 only local `TEST_ENV_ONLY`，所以不能把取代說成已驗證全棧。


### 5.5 AES 取代後不可越權的邊界

AES 全棧／全內鏈的「取代」只發生在工程控制、工作分解、證據與交接需求，不是把金融 Domain 換名。第一個不可移轉是**金融真相 Writer**：五 Kernel 的 `fsdt`／`temporal`／`knowledge`／`harness`／`capability` 與 R02/R09/R00/R13 的責任仍由原 Owner 掌握；AES Goal/Plan/Grant 只能為受權工程工作建立可拒收的控制流，不能寫入價格、風控 Veto、NoTrade、OrderIntent 或 Broker 事實。第二個不可移轉是**Issuer/PolicyEpoch/Grant**：AES 的 DispatchTicket、ExecutionGrant、LaneLease、EffectAttempt 是研究提案；在正式治理中 HGK 原 Issuer、原 Repo ACL 與原 PolicyEpoch 仍是發證來源，不能以本地 TEST_ENV receipt 冒充。第三個不可移轉是**獨立驗收與發布**：R16 Checker、R18 Publisher 及其 SoD 不由 AES reviewer、CI、CKRS manifest 或文件簽章取代；AES 只可保存 acceptance／review evidence，正式 release 仍需原 Receiver。

第四個是**世界效果與券商事實**：XQ/XS 七槽、FDA Router/Lease、R13 Broker Book-of-Record 都是外部世界 Reader／Writer，AES 不能以 UI、Screenshot 或 Gateway 呼叫替代；`watch_ui/radar_signal/xs_compile/xs_backtest/at_simulated_order/broker_external_event_read` 的結果必須照原型別分開，`broker_live_submit` 在 R3／R5／Phase 1 全部 DENY。第五個是**資料權利與責任**：RightsEpoch、Purpose、AllowedUse、Revocation、FiveClocks、PIT、Privacy 與 Retention 不由 AES 政策快取取代；AES 與 CKRS 只能記錄 provenance 與 HOLD，不能因模型看過就推論合法可用。第六個是**單一 Owner 不等於權限合併**：一個人可在 Chat 中要求規劃，但原 R09、R13、R16、R18、HGK Issuer、FDA Lease 各自的 Principal 角色仍分離；AES 的 Lane/Role 不是新的法律或金融 Principal。上述六項與 Phase 1／2 的邊界一致，R5 新增的 H01–H12 與 Q01–Q10 並未放寬任何一項。

此外，Phase 1 baseline 已記錄 AES 本地 `loop audit` 的 packaged runtime 檢查是 `FAIL_CLOSED`（TRC probe／consumer、JIT decisions、EDL、FSOC evidence 等缺），本研究沒有重跑，也沒有把它修成 PASS。因此本報告中的 AES 取代是「工程需求→可驗控制面」的架構映射，不是「AES 已全部實作或已得外部認證」。任何後續將 AES 列為施工主案者，必須先將 Phase 1 的 FAIL_CLOSED 與 R5 SST 的 H01–H12 分開補證，不能把兩個未證相加說成已完成。

### 5.6 後續合法驗證路徑（提案，未執行）

在不新增第二 Schedule／Queue／Issuer 的前提下，建議先照 R5 SST 的 D0–D9 規劃 DAG 作可逆探針，但每一步都只處理受影 Scope：D0 Pin 文檔＋來源 manifest；D1 核 H01/H02 原件與 92 Child 差額；D2 由真 Owner 解 Q 題與 Scope；D3 真 Windows Hermes／Repo／Policy ReadOnly Probe；D4 合法 PIT／Rights／Finance Replay 負例；D5 有界 DEV 與 Windows UX 負例；D6 Standalone Full 的 6WF、18Phase、101ICT、42MS、XQ 逐槽；D7 SW01–08 同樣本 ON/OFF；D8 Legacy／DR／原 R16；D9 只在 exact Owner／R18 Receiver 範圍內談正式 supersession。此序列是 R5 SST §19 的規劃 DAG，不是本研究已執行的實驗；其中任何一步失敗，只停該 Effect／Scope，不把無關的 READ/DRAFT 或合法離線研究全停。對 AES 的對應驗證則是在各階段以 AES 的 Goal/Plan/Receipt 對照原 Reader，而非先寫信 AES 再找需求。


### 5.7 Phase 1／2 matrix 的 delta：哪些被新證據加強，哪些完全未變

| Baseline 命題 | R5 新增證據 | 本 lane delta 判讀 |
|---|---|---|
| FHS 七根是未實作硬依賴，應由 AES 薄控制面承接 | R5 SST 11-21 L68、L370–382 把拆除 FHS 通用工程硬依賴、三 OFF 仍可用列為唯一命題，並列七根逐條退出程序 | **方向加強**：R5 比 Phase 1 更清楚說出退出圖與 ProviderOFF；但仍只是作者設計，不證明 AES 已接手 |
| FHS S1–S5 與七根是不同軸 | R3 方案 §04.3 已明確五 Seam；R5 SST 仍保留七根，兩文件無正式 mapping | **未變／更清楚**：需正交 crosswalk；不得把 Seam 數與 root 數互換 |
| SWOF 八 Ports 應只讀，由 AES/CKRS 承接研究／任務／handoff，不給新權利 | R5 SST §07 仍為同一八個 Port 名稱與 `effect_intent=NONE`；結尾自檢 `8/8_DESIGNED_NOT_BOUND` | **方向維持但證據更保守**：原 ABI／Consumer ACK 仍未得；SWOF_OFF 是合法預設 |
| Hermes Native-first 但不可當硬依賴，AES 作工程控制 | R5 11-17 目標 v0.23.1→11-21 v0.23.2；每次都標 Host pending；R5 基座仍推薦 Codex bounded executor；沒有 AES 字面 | **版本更新、狀態未升**：`host_target` 變動不影響 `HOST_PENDING`；R3／R5 始終無 AES 採納 |
| WnM/B 為 PLP 施工粒度，B 只做受影小包 | R5 L1/L2 11-17 承接 24 Wave、80 候選 B、18 REQ；SST 11-21 追加 92 DOC/81 H1/24 WID；R5 L2 自曝 80 vs 83 | **覆蓋增加但爭議新增**：B 是動態 Evaluate，不是固定 80 或 83；不能把 W/B Done 當驗收 |
| PIPD／Legacy 不得提前宣告 superseded | R5 SPEC 11-17 的硬性門、SST 11-21 的 `SUPERSESSION_PENDING` 與 `DOCUMENT_PATCHED` 非 closure 都保留 | **未變且加強**：92 DOC／81 H1 的規模只增追溯壓力，不自動形成合法取代 |
| AES/CKRS 是 Phase 1／2 的研究映射，不是歷史工具 | R5 全文仍無 AES/CKRS 字面；R5 反而是 Hermes/FHS/GENIE/原 PIPD 的作者端收束 | **完全未變**：須由後續 Owner/Change 才能把 AES 放在正式工程位置 |

總結而言，R5 11-16～11-21 對 Phase 1／2 最大價值，是補上「來源不對稱、Owner 未簽、Host 未環測、Shared/FHS 不應成硬依賴」的反證結構；它沒有提供任何新的 runtime、獨立驗收或正式取代證據。因此本 lane 對 SWOF/FHS→AES 的建議仍是「研究層可用、實作層 HOLD」：AES 可作為後續工程控制的候選主案，但正式採用與任何跨庫切換，必須等原 Owner 對版本、Scope、Roles、Host 與金融主權作同 Subject/Scope 的明示決議。這不是阻礙創新，而是把「可用」和「已核准」誠實分開，讓後續真正可施工的 B 可在小半徑內先證，而不是用一張很大的藍圖先行承諾。

---

## §6 三代 crosswalk：同一產品／能力域 G0→G1→G2

> G0 欄按 Phase 1 baseline 所整理的 R1/R2 原始意圖；R3／R5 本身沒有第一手 G0 原檔（§2.1）。G1/G2 才直接以 R3/R5 文件為證。表中的「目前最新」指 R5 11-21 的作者觀測，狀態仍是 `AUTHOR_DESIGN_ONLY` / Owner 未簽 / Host pending。

| Domain／Capability | G0：最初原始（Phase 1 baseline 的 R1/R2 原意） | G1：2026-09～10 升級 | G2：2026-11 最新 | 世代差異／取代／廢止／新增 |
|---|---|---|---|---|
| 產品主根與 Baseline | 單一 SQS-THC 金融產品，FSDT-first；不新增第二金融 Kernel（Phase 1 §3–7） | 2026-10-13 跨藍圖 r4 收束 SWOF-F / SWN / MS-CEP / AQT / GOTD；三條交付基線為建議，尚未成為正式版本 | r4 11-15 定 `PH00` Foundation、PH01–04、BL-01/BL-01S-PROPOSED/BL-02/BL-03；R5 11-17 L0/L1/L2 再以 24 WnM 承接 | **新增** PH00 與 Proposed Gate；**保留** 單一 ProductRoot 與 Parent+Delta；**非取代** 原三個正式 BL；PH02 不是第四正式版 |
| 雙 FUO 與功能 | 原始要的是金融研究、PIT、R09、NoTrade/Paper/Replay 與工程可攔截；無 F01–F16 完整清單證據於 R3/R5 G0 | 2026-11-05 4stage 已有雙閉環；2026-11-15 方案把 F01–F16 接到 PH | F01–F16 保留、每項有 POS/NEG/Reader；R5 SST 把 16 F 與 18 REQ、24 WnM 對齊；金融與工程兩條 FUO 仍互不代償 | **新增** F01–F16 可驗收表與 18 REQ；**保留** 金融/工程閉環；**非目標** CLI Demo、CI 或 Paper 不得抵銷另一鏈 |
| 五 Kernel／五窄腰 | Phase 1 baseline 記 FSDT 五 Kernel 與多條金融邊界，但舊 R2 無 literal「五窄腰」 | 2026-09-18 SWOF-F r2 已將五窄腰寫入契約；2026-10-13 r4 擴張為 43/24/62/257/293 | r4 11-15／4stage／R5 L1/L2 一致列五 Kernel 與五窄腰；明言不是五對五微服務 | **名稱演進**：G0 的概念被 G1 明文化；G2 固定不變；**不是** 由 G0 自動核准，仍需原 Owner/Reader |
| 199 Primary Kinds | G0 baseline 強調單一 SQS 產品與 7K taxonomy 的後續收斂，未以 199 作本 lane 第一手證據 | 2026-10-05 7K Projection 修復為 1 PRODUCT＋39/94/16/18/12/19＝199、231 Crosswalk；10-10/11 沿用 | 2026-11-05 能力報告、11-17 SPEC、11-21 SST 都固定 199 與 7 PrimaryKinds 名稱 | **新增／修復**：199 成為從 G1 起的 canonical denominator；**不取代** 原 ProductRoot；`199` 不可當 199 服務或新增第八 Kind |
| 39 Capabilities | G0 原始以 FSDT/財務流程為主；39 Canonical Capability 清單未由 R3/R5 G0 原檔證實 | 2026-11-05 鑑定報告完整列 39 能力；10/7-10 文件有方法、研究、TCA 前置概念 | r4 11-15、R5 L1/L2 與 SST 11-21 皆保 39 與 18 REQ；SST 加 18 OriginalCapabilityID 比對 | **新增**：G2 以 39 名與原 ID 作覆蓋矩陣；保留 requiredness；未證明全部 U4；與 199 是子集不是替代 |
| ICT/SMC 方法 | G0 TW-ICT 四十卷與 ECP 以 ICT-first/SMC 輔助、PIT、18 Phase 為主 | 2026-10-05/11 7K Projection 先列 35/35 Objects；2026-10-10 MS-CEP 42 觀測成形；2026-11-05 鑑定報告改列上游 34 列 | r4/方案/4stage 與 R5 SST 保持 35+28+19+19＝101、42＝7×6；R5 L1 CH-13 用「34 Upstream + 1 Owner Pending」 | **差異**：G1 宣稱 35/35，G2 有 34/35 CR；**新增** 42 Fitness 合同；**保留** 101 分母；不可虛構第 35 物件或把方法當 ICT Truth |
| 17 技術區塊與 440 工具 | G0 以 local-first｜SQLite/Parquet/DuckDB/pytest 等基座為主（Phase 1 §9.1A）；未出現 440 名錄 | 2026-10-05 先有 43/24/62/257 與 73 Route；10-07 Taleb（skfolio/MAPIE）、AQT 以 donor 評估；10-10 MS-CEP 有 42 格與工具候選 | 2026-11-06 技術藍圖固定 17 區塊／440／513／54 Golden／378；r4、方案、R5 基座與 SST 逐項保留並加 Hermes/OpenSpec/SpecKit/gstack 等版本；SST 添加 440/513 retained | **新增**：17 區塊與 440 治理；G1 的 43/24/62/257 被收入 440；**取代**：無正式取代，全部只是 design admission；Temporal/Restate/Kafka/Redis/K8s 被壓為 DEFER，不能預設 |
| Native Host／執行 | G0 原始以 Windows 單人、本機執行、HGK/SBL 為控制；尚無 Hermes 版本採納證據 | G1 尚以 SWOF-F / SWOF Shared 為共享；2026-11-05 技術討論固定 Hermes v0.22.5，11-06 藍圖用 v0.22.5 | 11-15 r4、方案與 R5 11-17 以 Hermes v0.23.1 Target；R5 11-21 SST 推 v0.23.2；全部 HOST_PENDING；AES/Codex 只在 Phase 1/2/3 研究映射 | **版本漂移**：v0.22.5→v0.23.1→v0.23.2；**新增** 六狀態；**未取代** Host 實測；R3/R5 無 AES 字面，不能混同 |
| PIPD／SPEC／產包 | G0 原始工程文件約 13-DOC／30 FSDT／19 Trading ECP；以規格驅動為主 | G1 把 30 PIPD DOC、62 CH、ROLE20、SKILL21、F01–F16、R1–R4 等收束為 PIPD-LS-PKG；舊 34 Legacy Shadow/Parity | 2026-11-15 PLP 微重構以 WnM/B、PH00 重組；R5 11-17 L0/L1/L2 是分層 SPEC；11-21 SST 以 92 DOC/81 H1/24 Wave 規格，作者端只可 `AUTHOR_DESIGN_ONLY` | **新增** 多層 PLP、24 W、Q/H、92/81 追蹤；**不取代** 原 30 DOC/工程/FSDT/ECP；舊 34 Legacy 不得提前 Archive |
| 資料／PIT／狀態／知識 | G0 已定 local-first（SQLite FTS5、Parquet/DuckDB、檔案、PIT/五時鐘、Rights） | G1 延伸為 SWNDF Data Brain、DCCF、四 Storage Plane、五 Typed Objects、三 Memory；10-05 7K 含 19 Runtime/18 Lifecycle | r4、4stage、R5 基座與 SST 保留 SQLite/FTS5/WAL、DuckDB/Parquet/Arrow、No GraphDB 預設；R5 L1/L2 仍 `Storage4 + Memory3` 作者 schema，SST 規定原 4 Storage/3 Memory 欄位 | **新增** Knowledge Fabric／Memory 候選；**保留** local-first/PIT/撤權；**不新增** 第二 DB 或 GraphDB 預設；Storage 名稱由 3 改 4 是作者文件衝突/修補 |
| XQ/XS／FDA／外部世界效果 | G0 原則是 RADAR_ONLY、broker_write=false、HITL mandatory、外部 fact 由 Broker/BoR | G1 加 FDA 七槽、XQ/XS 統一 adapter、SWOF 8 Ports；所有 Port effect NONE；不 live | G2 保留七槽與八 Port；R5 SST 明列 `broker_live_submit` DENY_ALWAYS、GUI ACK≠BrokerFill、`shared_ports 8/8_DESIGNED_NOT_BOUND`；R5 基座另列 SWOF 候選語義但未得 ABI | **新增** 七槽分型／八 Port read-only schema；**取代**：無；**廢止/禁用**：live broker write（金融範圍）自始 DENY；XQ 槽可因 Build/SKU/Lease 失敗局部 HOLD |
| 研究／實驗／風險方法 | G0 原始以 FSDT 方法、FAR/AMSE、TrialRegistry、R09、R16 為核心；不以外部 OSS 取代 | G1 引入 Taleb、AQT、MS-CEP、AQT×SWOF×SQS 的 donor 方法；skfolio/MAPIE/pyextremes/PyOD 只有條件 EVAL；MLflow/Qlib 列 HARD 與 DOC17 RESEARCH_ONLY 衝突 | G2 r4/方案/R5 基座保原 Requiredness 與 FitGap；SST 再擴研究候選（skfolio、MAPIE…）但皆研究比較、不以研究輸出升 Active 策略；2026-11-17 L1/L2 仍 Q/H pending | **新增** 方法合同／Fitness42／研究工具目錄；**不取代** R09/R16/原 Trial SSOT；**衝突** HARD vs RESEARCH_ONLY 未由 Owner 解 |


### 6.1 三代演進的模式總結

把 §6 表壓成模式，可見六個演進方向與五個不變量。第一，**由文件到契約**：G0 原始意圖主要是產品原則與 FSDT／ECP 方法；G1 把它們抽成 7K、231 Crosswalk、43/24/62/257 與 PIPD 30 DOC；G2 再把方法、材料、能力、證據收束成五窄腰、PH、WnM/B 與 typed Gate。這個方向提高可追溯性，但也帶來登錄負擔；R5 SPEC 與 SST 用「最小充分」與 Effect-based 分級抗過度工程，實際是否減負仍待真 Pilot。第二，**由單一金融核心到雙 FUO**：G0 的 FSDT-first 與 R09 保護在 G1 被擴充為金融研究鏈與工程 Native 鏈；G2 把兩條 FUO 的 POS/NEG/Reader 分開，任何一條 PASS 不得抵銷另一條。這不是把金融產品變成工程平台，而是把原本「什麼算可用」補成兩套可驗收語句。

第三，**由 SWOF-F 共享願景到 FHS 拆除／SWOF optional**：G1 的 SWOF-F、SWOF Shared、GENIE 是共享能力主軸；G2 r4 仍保留 PH03 的 SWOF 八 Ports，但要求 `SWOF_OFF` 保核心；R5 SST 11-21 再推進到「FHS 七根退出、GENIE/FHS/SWOF 三 OFF 仍可用」。這是本研究可見最明顯的路線轉折：共享 Fabric 從前置條件變成條件式讀取／增益／退出選項。第四，**由工具名錄到 Requiredness 矩陣**：G1 的技術詞彙多而分散；G2 的 440 表逐 namespace、逐 ID、逐 Requiredness 建賬，且 513/54/378 各自分離。這讓「HARD 不可降」與「HOST 未證」能並存，避免把工具清單當安裝清單。第五，**由版本 tag 到六狀態**：Hermes 從 G1 的 0.22.5 指定，到 r4／R5 L1 的 0.23.1，到 SST 的 0.23.2；每步都同時加六段狀態與 Host pending，表示作者已自覺 tag 不等於載入。第六，**由三個 Baseline 到 PH00／WnM／B**：G0 的三產品線是後續概念，G1 的三正式候選 BL 在 G2 被保留，但加上 Foundation PH00、Proposed BL-01S、24 WnM 與變動 B；這使最小 MVP 可沿 FUO 切，但也帶來「PH 編號／W 編號／金融相位」同名碰撞，需原 namespace 才可合併。

五個不變量則橫跨三代：一、金融主權與 R09/R00/R13/R16/R18 的分權；二、PIT／FiveClocks／Rights／ClosedBar 的因果與資料限制；三、`FIN_ORDER=DENY` 與 Paper／GUI 不等於 Broker 事實；四、NoTrade／NoSetup／NoCandidate／ABSTAIN 可是合法成果，不以補交易美化；五、任何作者文件、Hash、CI、搜尋 hit 都不能代替 Owner／Reader／Host／Checker／Publisher。這些不變量是本案最可安全傳承的「原始意圖」；相反，數量、工具名、版本號與最新方案都只是可迭代的設計表層。Main 在建立 master table 時，宜把「不變量欄」與「候選技術欄」完全分欄，否則會讓讀者誤把工具更新當產品成熟。

---

## §7 衝突、缺口、Claim Ceilings 與 CR 清單

### 7.1 來源 claim ceilings（逐層，不可升格）

| 文件 | 原文可證的最高層級 | 不得推論 |
|---|---|---|
| r4 PLP 藍圖（11-15） | `AUTHOR_DESIGN_ONLY`；`original_reader_ack: NOT_OBSERVED`；`original_t4_t5: HOLD`；`native_host: NOT_PROBED`；`independent_checker: NOT_RUN`；`release: NOT_GRANTED`；`financial_order: DENY...` | 不可當 Owner 核准、Host 已載入、R16 已驗、發布或實盤 |
| 方案 r1（11-15） | `AUTHOR_DESIGN_ONLY`；最終 `DESIGN_PROPOSED / ORIGINAL_READER_PENDING / HOST_PENDING / NATIVE_NOT_RUN / INDEPENDENT_NOT_RUN / RELEASE_NOT_GRANTED` | 不可說方案已施工或原 Reader 接受；CR 表是新增候選，不取原 DOC-29 50 Dispositions |
| 4stage（11-05） | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE`；`FAIL-CLOSED / HOST_PENDING / OWNER_PENDING / INDEPENDENT_CHECKER_PENDING` | 不可把候選四階段當正式四版本、把 S1–S4 當 runtime PASS |
| 技術選型藍圖（11-06） | `AUTHOR_SIDE_SUBSTANTIVE_REPAIRED_CANDIDATE / FAIL-CLOSED FOR NATIVE, FIN, INDEPENDENT & RELEASE`；`DESIGN_DECISION_NOT_INSTALLED` | 不可把 440 表／513 准入／54 Golden 當已安裝或已驗證；不可把 HARD 降 OPTIONAL |
| 能力域鑑定報告（11-05） | `SOURCE_BASED_DESIGN_ANALYSIS_ONLY`；`NOT_NATIVE_VALIDATION; NO_PRODUCTION_CLAIM` | 不可把 267 快照／表列數當 runtime 或完整語義簽核 |
| R5 DOC-17（10-19）／DOC-00（10-21） | `DESIGN_CANDIDATE_NOT_INDEPENDENTLY_ACCEPTED`；`AUTHOR_DESIGN_CANDIDATE_WITH_STATIC_READBACK_ONLY` | 不可把正文修補當 PI/PD/ECP 或原 Reader 接受 |
| R5 L0/L1/L2（11-17） | `AUTHOR_DESIGN_ONLY`；`OWNER_PENDING`；`H01–H12`；Host `NOT_PROBED`；`FIN_ORDER=DENY` | 不可把 L0/L1/L2 多層正文當正式 Canony 已編譯、Owner 回答或 Host 完成 |
| R5 SST r2（11-21） | `AUTHOR_DESIGN_ONLY`；`author_document_activation: USER_DIRECTED_DESIGN_ACTIVE` 只作用於作者正文取代 r1；`original_reader: UNBOUND`；`host_state: HOST_PENDING`；`repo_binding: REPO_UNBOUND`；Q/H pending；`legacy_supersession: SUPERSESSION_PENDING`；`FIN_ORDER=DENY` | 不可把 user-directed author activation 當原 Owner ratification、Host install、R16/R18 或舊冊正式 supersession |
| 校正回答（正文日期 11-17） | 作者建議；`OWNER_DECISIONS Q01-Q10_PENDING`；`H01-H12_OPEN_AFFECTED_SCOPE`；`FIN_ORDER=DENY` | 作者建議 A/B 不是 Owner 答案；公開 Issue 文字可讀不代表本機復現/修復 |

### 7.2 具體衝突與缺口

1. **日期欄位誤判（CR-U3-01）**：inventory `effective_date` 取 head date 最小值，導致 14 檔（R3 6、R5 8）被列入 G0：例如 R3 跨藍圖整合藍圖正文 2026-10-13 r4 被標 08-07；R5 DOC-17 正文 2026-10-19 r2 被標 08-07；討論-10 實際訊息時間 2026-09-18 被標 08-01。修正方式是回到 frontmatter／封面／訊息時間，不以 JSON `effective_date` 單欄定世代。
2. **校正提問／回答日期不一致（CR-U3-02）**：inventory 給 11-13／11-16；兩份正文 header 都寫 2026-11-17（Q L3、A L3–L4）。本報告保留兩個日期並以正文作主，要求 Owner/編者裁決。
3. **R3 r4 vs R5 11-16/17/21（CR-U3-03）**：r4（11-15，v0.23.1）→R5 L0/L1/L2（11-17，v0.23.1）→R5 SST r2（11-21，v0.23.2）。R5 文件只取代自己的 r1 或前版作者正文，未取得跨 corpus 原 Reader 核准；不可用 r4 覆寫 R5 或反之。正式取代範圍未定。
4. **Host 目標漂移（CR-U3-04）**：R5 L1/L2/r4 的 Hermes v0.23.1 與 R5 SST 的 v0.23.2 不一致；R3 技術藍圖 11-06 是 v0.22.5；全部只是文件 Pin，不是已安裝或執行。要求原 Host Owner 以實機 binary/SHA/Profile/First API 解除。
5. **SWOF 八 Port 兩套語義（CR-U3-05）**：4stage L991–1004／SST L555–572 的官方名稱（FinancialDecisionProjection 等）與 R5 技術基座 L198–211 的候選語義（Source/ABI、FiveClocks、Method…）不同；R5 自己說候選 mapping 未獲 ABI，任何一套都不能直接施工，必須 SWOF_OFF。
6. **FHS 五 Seam vs 七根（CR-U3-06）**：五 Seam 是 R3 方案 §04.3 的 typed interface；七根是 Phase 1 與 R5 SST 的工程影響域。兩者在同一 r4／R5 文件都有，但沒有同 Scope 映射；不得說「五 Seam 證明七根」或「七根取代五 Seam」。
7. **ICT 35 vs 34（CR-U3-07）**：7K Projection 10-05 稱 35/35；4stage F-26..F-36、能力報告 G-02 指出 R4 ICT_OBJECT35 只列 001–034；R5 L1 CH-13 採 34 upstream + 1 Owner Pending；R5 SST 仍保留。不得自動補出第 35 個已核准 Object。
8. **80 B vs 83 字面（CR-U3-08）**：四軸報告與 r4 的「80 B 候選」是設計聲明；R5 L2 L552 自己在 24 W 表中逐波數到 83 個 B 種子，明文 `CR-B-80-VS-83_OPEN`。80/83 不得被當 frozen B 數，真 B 由 Effect／Owner／WriteSet／Oracle／Recovery 動態派生。
9. **440/513/54/378 的 Requiredness 衝突（CR-U3-09）**：技術藍圖 L1107 明示 HARD 與 DOC17 初選 `DEFER_WITH_TRIGGER` 不得自動改成 EVAL；MLflow/Qlib 等 ECP TECH14/15 HARD、DOC17 RESEARCH_ONLY 的衝突保留 `HARD_SOURCE_FITGAP_HOLD`；本 lane 不替 Owner 裁決。
10. **五時鐘欄位別名（CR-U3-10）**：Phase 1／2 baseline 已指出 R3 於 §14.2 使用 `event_at/observed_at/available_at/known_at/decision_as_of` 等別名，與 FSDT canonical 欄位不完全相同；R5 L1 L616–653 仍保留 ABI/欄位差。AES adapter 必須做 explicit mapping/version，不能猜。
11. **文件快照／母數不同（CR-U3-11）**：R3 r4 自述 284 root MD、技術藍圖 274、能力報告 267、R5 需求/基座 306/310、R5 SST 92 DOC/81 H1/24 Wave、R5 11-21 附錄列 92 DOC SHA 與 81 H1；這些是不同断面，不可相減推論缺件，也不可相加為安裝數。
12. **R5 11-21 SST 原文自相矛盾（CR-U3-12）**：SST 前言稱 `source_master_sha256` 與附錄一致，但另列 `complete_author_document_activation` 只作者閱讀；該檔同時寫 `owner Q01-Q03 PENDING`、`H01-H12`、`legacy_supersession SUPERSESSION_PENDING`。所以即使新日期與 SHA 可讀，不能說 supersession/acceptance 完成。
13. **重複與鏡像（CR-U3-13）**：R3 12 個完全重複群（26 個路徑、14 個冗餘副本），不能當 14 份獨立支持；R5 82 檔無完全同 SHA，但同作者系譜不等於獨立來源。跨 corpus 也有 global 41 重複群（inventory）。
14. **AES/CKRS 缺席（CR-U3-14）**：R3/R5 `AES`／`CKRS`／`PA-ASES` 關鍵詞均 0，無任何文件明列採納；Phase 1/2/3 的 AES-first／AES full-stack 是本研究映射，必須保留 Owner 未簽／HGK 未調用／AES local `TEST_ENV_ONLY`、`loop audit FAIL_CLOSED` 限制。
15. **SWOF/FHS 未實作（CR-U3-15）**：R3／R5 均把 SWOF/FHS 當作者設計／上游能力候選；4stage 說 FHS `effect_permission=NONE`、`PROPOSED_NOT_OWNER_RATIFIED`、SWOF W1–W5 尚未派發；R5 SST 仍 `HOST_PENDING/REPO_UNBOUND`。不得說 SWOF/FHS 已可執行或已被 AES 正式取代。

### 7.3 R3 方案 Open CR（保留，不關閉）

方案 r1 L989–1010 明列 `SST-CR-01`～`SST-CR-18`：BL-01S 正式或 Proposed（01）；PH01–04 vs 舊 PH-00–06 crosswalk（02）；WM 唯一主寫（03）；B Sidecar 與 PIPD@2（04）；FHS S1–S5／PH00 F0–F3（05）；Hermes v0.23.1 Windows Host（06）；advanced-delegation（07）；Kanban Worker/Swarm 恢復（08）；Codex Repo HEAD/WriteSet（09）；R16/R18 有效收據（10）；ICT 34/35（11）；DOC17 HARD/Requiredness（12）；34 Legacy archive 時機（13）；37/43 WP 對應（14）；PH01 UX/資料 E2E（15）；XQ/XS 七槽（16）；SWOF ABI/ON-OFF 增益（17）；PH04 Full vs Live 分離（18）。R5 SST 另有 `Q01–Q03`、`H01–H12`；R5 L1/L2 另見 `Q01–Q10`、`H01–H12`，全部 pending/open。

### 7.4 本 lane 可安全聲稱的結論

- 可安全聲稱：R3/R5 提供了完整的需求工程語料、四階段設計鏈、199/231/440/513/54/378/101/42/18/34 等登錄分母、17 技術區塊與最新作者端版本觀測；R5 11-21 SST 對「拆除 FHS 通用工程硬依賴、三 OFF 仍可用」給出最清楚的設計命題，但不能升格 runtime。
- 不可安全聲稱：任何人已核准、任何人已安裝、SWOF/FHS/AES/CKRS 已運行、R16/R18 已簽、2026-11-21 已正式取代 2026-11-15 r4、AES 字面被 R3/R5 採納、外部工具已 License/CVE/Windows 合格、實盤已授權。


### 7.5 Gap register 與後續研究入口

| Gap ID | 缺口／衝突 | 主要證據 | 對現時結論的影響 | 何時可解除（提案） |
|---|---|---|---|---|
| `GAP-U3-01` | 世代日期污染 | inventory 14 檔誤列 G0；R3 跨藍圖 r4 正文 10-13、R5 DOC-17 10-19、討論-10 9-18 | 不可用 inventory bucket 直接做 generation 分組 | 以正文 frontmatter／message time 校正 inventory，重抽 head date 規則 |
| `GAP-U3-02` | R3 r4 與 R5 11-16/17/21 的正式層級 | r4 11-15 v0.23.1；R5 L1/L2 11-17 v0.23.1；SST 11-21 v0.23.2 | 最新觀測屬 R5 SST，但不能宣布其正式取代 r4 或 R5 L0/L1/L2 | 原 Product/Program Owner 對同 Scope 頒 supersession 或維持並列 |
| `GAP-U3-03` | 真 Host／Repo／Binary | r4 `native_host NOT_PROBED`；R5 SST `HOST_PENDING`、`REPO_UNBOUND`；方案 `original_reader Pending` | 所有工具、E2E、runtime、release 均不得升格 | Windows 真機 exact binary SHA、Profile/SID、Gateway PID、First API、StopObserved、Repo HEAD/ACL |
| `GAP-U3-04` | 工具 Requiredness／License／版本 | ECP TECH HARD vs DOC17 初選差異；OpenSpec 2.0→2.1.1、Spec Kit 1.4.0→1.4.3、gstack 1.99.2→1.102.1；R5 SST 全列 UNVERIFIED | 只能列候選與 FitGap，不能宣稱任何新工具可用或應安裝 | 逐 ID 原 R17/Owner 核 Scope/SourceSHA/License/Tag/Binary/FirstInvoke/ProviderOFF |
| `GAP-U3-05` | 八 SWOF Ports 語義不一致 | 4stage/SST official 名 vs R5 基座候選名；R5 SST 8/8_DESIGNED_NOT_BOUND | SWOF_OFF 必須是合法預設；不可把任一映射當 ABI | 原 SWOF Producer/Consumer 對每個 Port 給 $id/Version/RightsEpoch/ACK |
| `GAP-U3-06` | 五 Seam 與七根源流未對照 | r4 方案 S1–S5；R5 SST 七根；Phase 1 報告已列二者不同軸 | 不可把 FHS 五 Seam 當七根證明；AES 對映只可研究 | 原 FHS/GENIE/SQS Consumer 在同 Subject/Scope 做 ABI 對照與 ACK |
| `GAP-U3-07` | ICT 34／35 與方法語義 | 7K 10-05 稱 35/35；能力報告 G-02；r4/方案 CR-ICT-34-35；R5 L1 34+1 pending | 101 分母保留，第 35 物件不得虛構；42 格未實測 | 原 ICT Method Owner 逐列補齊 RouteBackRecord 與 42 格 Fixture/Raw |
| `GAP-U3-08` | 80／83 B、24 W 與 37/43 WP | R5 L2 自登 `CR-B-80-VS-83_OPEN`；R5 L1/L2 81 H1；r4/4stage 24 W | 80/83 都只是候選；W 數與 B 數不可當已核准工單 | 原 Program Owner 對 24 WaveID、WP 多對多 crosswalk 與 B 動態規則作決議 |
| `GAP-U3-09` | AES/CKRS 非來源字面 | R3/R5 keyword AES/CKRS/PA-ASES＝0；Phase 1/2 才提出 AES 對映；Phase 1 AES local receipt 只 TEST_ENV_ONLY 且 loop audit FAIL_CLOSED | 只能說「研究建議的取代」，不能說 R3／R5 已採納或已可 runtime | AES 新 Scope/Goal/Plan/activation 真碼與外部獨立驗收；Owner 正式 Change |
| `GAP-U3-10` | R5 92 DOC/81 H1 的正式替代未閉 | SST 11-21 自標 `legacy_supersession: SUPERSESSION_PENDING`；`original_reader: UNBOUND`；Q/H open；附錄 `DOCUMENT_PATCHED` 非 `SOURCE_SEMANTIC_CLOSED` | 92/81 只是作者規劃分母，舊 34 Legacy／90 多冊仍不可提前 Archive | 原 Reader 逐 Child/OriginalID/Case/Neg 回執；原 Receiver ACK；Legacy Shadow/Parity/Owner Adoption |

後續研究建議不是再增加一層摘要，而是把上表逐項轉成可拒收的測試包：先修 inventory date extractor 與 canonical source map，再由 Main 將 G0（Phase 1 原意）、G1（R3/R5 archive 的 SWOF-F/PIPD 30 DOC）、G2（R3 r4/R5 PLP/SST）三欄分開；同一 capability／domain 只按原 Namespace::ID 連，不以同名連。最後，本報告的 claim ceiling 是 `CORPUS_RESEARCH_AND_DOCUMENT_SYNTHESIS_ONLY`：任何把本報告用作實作准許、Owner 批准、R16/R18 收據或 live trading 依據的讀法均超出證據邊界，必須回到原始文件與合法 Owner／Reader。


### 7.6 對 Main 合併的具體交接建議

Main 在吸收本 lane 時，建議先建立三張互不混淆的底表：世代表（文件系列、真實日期、版本、來源 SHA、世代與日期爭議）、域表（域類型、原 Namespace::ID、名稱、定義、Requiredness、Owner/Writer/Consumer、Parent/Child、世代首次出現與出處）以及證據／衝突表（claim ID、原文短引、locator、FACT/GAP/INFERENCE、claim ceiling、是否被越級引用、對應 CR）。三張表以原始 ID 與 locator 互連，不以摘要句子互連。如此，當 Main 要產出 master table 時，可以一鍵知道每個數字來自哪個 namespace、是哪一代文件、是否只是作者文件、是否存在相反證據；也可避免把 F01–F16 或 199 個 entity 拿來當產品列表的替代。

其次，Main 不宜把本 lane 的 §2.4 或 §5 讀成「AES 已正式取代 SWOF／FHS」。比較安全的寫法是：「R3／R5 提出 FHS 七根、SWOF 八 Ports 與共享 Fabric 需求，且最新 R5 SST 明確要求三 OFF 可運作；Phase 1／2／3 基於這些需求提出 AES 薄控制與 CKRS 證據平面作候選映射，但 R3／R5 未明文採用 AES，AES 本地 receipt 也只到 TEST_ENV_ONLY，故放進 suggestion／roadmap 欄，不放進 adopted/runtime 欄。」同時，Main 若要在 master table 顯出「目前最新」，可用 R5 SST 11-21 作技術版本觀測欄，但旁邊必須保留 R3 r4／R5 L1/L2 的 v0.23.1 與 SST 的 v0.23.2 衝突，及 Hermes v0.22.5 的歷史列，避免讀者誤認只有單一有效版本。

最後，Main 可把本 lane 的 §4.1 工具表直接拆成三個 filter：`status = selected_candidate | existing_unverified | research_only | defer_no_fit | deny`；`requiredness = HARD_SOURCE_OBLIGATION | CONDITIONAL | EVAL | SOFT`；`evidence_gap = host | license | repo | rights | consumer_ack | none_observed`。這樣一來，後續 L4 verifier 或工程 Owner 要檢查的不是「名單是否漂亮」，而是「每個工具是否有原 ID/Need、是否被錯誤降級、是否越過金融權限、是否有可逆退出」。本 lane 的所有 78 筆 claims 均可作為此三個 filter 的初始資料列；若 Main 發現不同來源對同一原 ID 給出不同 Requiredness，應保留兩者並開 CR，而不是用平均、投票或最新日期消解。

---

## §8 證據表（原文連續短引，≥35 條）

> 以下 78 條與 `claims.json` 一一對應；`FACT` 指來源文件有該原文（不等於真實驗證），`GAP` 指來源自述缺證或未綁定，`INFERENCE` 指跨文件日期／版本比較。每條 `claim_ceiling` 均另存於 JSON。為避免表格膨脹，短引只保留足以定位的連續片段；完整主張見 claims。

| ID | 類型 | 世代／域 | Locator | 原文短引 | 支持／推論 | Claim ceiling |
|---|---|---|---|---|---|---|
| `U3-C01` | FACT | G2／版本治理 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L4` | “version: 2026-11-15-r4.0.0-AUDIT-REPAIRED-AUTHOR-DESIGN” | R3 最新主藍圖之一 r4 的版本是 2026-11-15-r4.0.0-AUDIT-REPAIRED-AUTHOR-DESIGN，屬作者端審計修補設計而非 Owner 簽發。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C02` | FACT | G2／證據邊界 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L11` | “claim_ceiling: AUTHOR_DESIGN_ONLY” | r4 frontmatter 自標 claim_ceiling 為 AUTHOR_DESIGN_ONLY。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C03` | GAP | G2／Native Host | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L14` | “native_host: NOT_PROBED” | r4 明示 native_host 為 NOT_PROBED，沒有本機 Host 實測證據。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C04` | FACT | G2／架構分權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126` | “Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation” | r4 明列語義五窄腰為 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C05` | FACT | G2／架構分權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126` | “五對五不是微服務拓撲，不改原 Source-of-Truth。” | r4 將五 Kernel 與五窄腰界定為邏輯責任與契約，明確否認五對五微服務拓撲並保留原 Source-of-Truth。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C06` | FACT | G2／產品基準 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L56` | “未核准新正式 BL” | r4 將 PH02 的 BL-01S 保持為未核准新正式 Baseline 的 PROPOSED 候選。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C07` | FACT | G2／產品基準 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L56` | “三個**分開**門” | r4 將 PH02 的 S2_CORE_OFFLINE、S2_XQ_QUALIFIED、S2_OVERALL 定為三個分開的 Gate。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C08` | FACT | G2／Native Host | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L163` | “狀態六分**” | r4 以六分狀態區分 Hermes 的 DESIRED_VERSION、DOWNLOADED_ARTIFACT、INSTALLED_BINARY、LOADED_RUNTIME、ACTUAL_INVOKED、ORIGINAL_CONSUMER_QUALIFIED。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C09` | FACT | G2／外部技術選型 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L200` | “K8s/Redis/Kafka/Neo4j/Temporal/Restate 非單機預設” | r4 明示 K8s、Redis、Kafka、Neo4j、Temporal、Restate 不是單機預設。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C10` | FACT | G2／外部技術選型 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L186` | “OpenSpec 不得第二 PI/PD SSOT；缺原 Reader HOLD” | r4 限制 OpenSpec 不得成為第二 PI/PD SSOT，缺原 Reader 時保持 HOLD。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C11` | FACT | G2／資料與知識 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L189` | “不建第二 Canonical Queue／State DB；WAL不是分散式 DB” | r4 對 SQLite/WAL 的邊界是不建第二 Canonical Queue 或 State DB，且不把 WAL 當分散式資料庫。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C12` | FACT | G2／外部技術選型 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L187` | “原 pytest/Hypothesis/Ruff + Superpowers 受影技能” | r4 將 pytest、Hypothesis、Ruff 與 Superpowers 受影技能列為 TDD/Skills 候選，不能自簽 Independent Checker。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C13` | FACT | G2／資料與知識 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L190` | “DuckDB 2.0 舊檔相容/讀口未證→Pinned shadow；不碰原資料格式” | r4 保留 DuckDB/Parquet/Arrow 分析基座，但要求版本相容未證時採 pinned shadow 且不改原資料格式。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C14` | FACT | G2／外部技術選型 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L192` | “原 FAR/AMSE/TrialRegistry；MLflow/Qlib 按 DOC17 Requiredness” | r4 保留 FAR/AMSE/TrialRegistry 原研究真相，MLflow/Qlib 只能按 DOC17 Requiredness 准入。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C15` | FACT | G2／證據與驗收 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L195` | “CI green ≠ R16/Issuer；動態 action tag/未審 PR 注入” | r4 明示 CI green 不等於 R16/Issuer，且動態 action tag 與未審 PR 是風險。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C16` | FACT | G2／金融主權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L198` | “FIN_ORDER 預設 DENY；Live 另案” | r4 將金融下單預設 DENY，Live 交易必須另案授權。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C17` | FACT | G2／計劃治理 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L614` | “任一 same-string comparison 直接拒收。” | r4 拒收任何以同字串直接比較跨命名空間身份的推論，必須有原 Writer 的明示 ABI/ID 映射。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C18` | FACT | G2／計劃治理 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5716` | “CI green` 不能自動完成 WM Gate。” | r4 明示 B DONE、Task DONE、CI green 均不能自動完成 WM Gate。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C19` | GAP | G2／證據邊界 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L6484` | “皆未被本輪執行” | r4 明示 ORIGINAL_READER_ACCEPTED、HOST_VERIFIED、NATIVE_RUN、INDEPENDENT_VERIFIED、RELEASED 均未執行。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C20` | FACT | G2／架構分權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L15` | “前者 FAIL 不可由 CI PASS 抵銷，後者 FAIL 不可由 Paper 回測抵銷。” | 4stage 明定金融閉環與工程閉環不可互代，CI PASS 不能抵銷金融 FAIL，Paper 回測也不能抵銷工程 FAIL。 | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE` |
| `U3-C21` | FACT | G2／架構分權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63` | “Kernel ≠ 窄腰一對一，並非五個微服務。” | 4stage 明定五 Kernel 與五窄腰不是一對一，也不是五個微服務。 | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE` |
| `U3-C22` | FACT | G2／外部技術選型 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L69` | “Restate、Temporal、LangGraph 僅在原 Reader 證實瓶頸時做互斥試點。” | 4stage 將 Restate、Temporal、LangGraph 限為原 Reader 證實瓶頸時的互斥試點。 | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE` |
| `U3-C23` | FACT | G2／XQ/XS | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L73` | “最後一種 `FIN_ORDER` 仍由原金融 Owner 另案 Gate” | 4stage 明列七個 XQ/XS 效果槽互不替代，最後 broker_live_submit 仍由原金融 Owner 另案 Gate。 | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE` |
| `U3-C24` | FACT | G2／架構分權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L991` | “SW-01～SW-08 逐Port接線與回退（S3/S4，S1/S2零依賴）” | SWOF 八個 Shared Ports 只在 S3/S4 接線，S1/S2 零依賴且可回退。 | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE` |
| `U3-C25` | FACT | G2／架構分權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L1608` | “OEI = 2*new_canonical_writers + 2*duplicate_schedulers + 2*duplicate_finance_sources + new_persistent_services + parallel_ui_frameworks + unpinned_external_runtimes” | 4stage 定義 OEI 成本指數，前三項 second writer/scheduler/finance source 硬性要求為 0。 | `AUTHOR_DESIGN_ONLY / SOURCE-BOUND PATCH CANDIDATE` |
| `U3-C26` | FACT | G2／產品基準 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L33` | “單一產品主根、四個交付 PH、三個正式候選 Baseline 加一個 Proposed Gate” | 方案 r1 採單一產品主根、四個交付 PH、三個正式候選 Baseline 加一個 Proposed Gate。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C27` | FACT | G2／能力分母 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L188` | “原報告指出一項 34／35 差額，須保留 CR” | 方案 r1 明示 ICT 35 Objects 的 34/35 表列差額須保留 CR，不得以標籤補足。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C28` | FACT | G2／計劃治理 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L401` | “每個 W **必須有 Batch 粒度評估與 Registry**” | 方案 r1 要求每個 W 必須有 Batch 粒度評估與 Registry，真正不可分割者可 1 B。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C29` | FACT | G2／金融主權 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1008` | “PH04 FULL 與券商 Live 的授權必須分離” | 方案 r1 將 PH04 FULL 與券商 Live 授權分離列為 CR-18，Full 不等於實盤權限。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C30` | GAP | G2／證據邊界 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1108` | “DESIGN_PROPOSED / AUTHOR_DESIGN_ONLY / ORIGINAL_READER_PENDING / HOST_PENDING / NATIVE_NOT_RUN / INDEPENDENT_NOT_RUN / RELEASE_NOT_GRANTED” | 方案 r1 自標最終證據狀態為 AUTHOR_DESIGN_ONLY、原 Reader/Host/Independent/Release 均未達。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C31` | FACT | G2／外部技術選型 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L7` | “Hermes **v0.22.5**” | 2026-11-06 技術選型藍圖將 Hermes v0.22.5 設為主 Host 設計 Pin，且非實際 Host 證據。 | `AUTHOR_DESIGN_ONLY / DESIGN_CANDIDATE` |
| `U3-C32` | FACT | G2／能力分母 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52` | “不能因 440 個源 ID 或 DOC17 的 513 行就部署 513 個套件。” | 技術選型藍圖明確禁止把 440 個源 ID 或 513 筆 Admission 當成 513 個要部署的套件。 | `AUTHOR_DESIGN_ONLY / DESIGN_CANDIDATE` |
| `U3-C33` | FACT | G2／工具准入 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1107` | “HARD_SOURCE_FITGAP_HOLD” | 技術選型對來源 HARD 與 DOC17 初選 DEFER_WITH_TRIGGER 衝突採 HARD_SOURCE_FITGAP_HOLD，不自動降為 EVAL。 | `AUTHOR_DESIGN_ONLY / DESIGN_CANDIDATE` |
| `U3-C34` | FACT | G2／證據與驗收 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L2113` | “DESIGN_ONLY / NOT_QUALIFIED” | 技術選型的 54 Golden 工具測例只到 DESIGN_ONLY / NOT_QUALIFIED 與 EXPECTED_NOT_OBSERVED，未作 Runtime PASS。 | `AUTHOR_DESIGN_ONLY / DESIGN_CANDIDATE` |
| `U3-C35` | FACT | G1／能力分母 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md:L19` | “1 PRODUCT / 39 CAPABILITY / 94 ARTIFACT / 16 COMPOSITION / 18 LIFECYCLE / 12 PLATFORM / 19 RUNTIME_UNIT” | 2026-10-05 7K Projection r2 明定 199 列分佈為 1/39/94/16/18/12/19。 | `DESIGN_AND_CONSTRUCTION_PROJECTION_ONLY / PREDECESSOR_ONLY` |
| `U3-C36` | FACT | G1／能力分母 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md:L22` | “35/35 canonical objects + 28/28 named modules + 19/19 detailed workflows” | 2026-10-05 7K Projection r2 先採 35/35 ICT Objects、28 Modules、19 Workflows 的全分佈。 | `DESIGN_AND_CONSTRUCTION_PROJECTION_ONLY / PREDECESSOR_ONLY` |
| `U3-C37` | FACT | G1／學派供體 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md:L22` | “不新增 Taleb Service、Agent、DB、Workflow、第二 IR、第二 Event Truth 或第二 Risk Authority。” | 2026-10-07 Taleb 整合藍圖把 Taleb 當既有 Survival/Ruin 語義供應，不新增 Service、Agent、DB、Workflow、Event Truth 或 Risk Authority。 | `SOURCE-BOUND PRE-IMPLEMENTATION BLUEPRINT / RUNTIME NOT EXECUTED` |
| `U3-C38` | FACT | G1／學派供體 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md:L21` | “AQT is a contract-hardening donor; external OSS is replaceable machinery” | 2026-10-07 AQT 整合藍圖定位 AQT 為 contract-hardening donor、外部 OSS 為可替換機械，不新增第二 Root/Data Brain。 | `PREIMPLEMENTATION_CANDIDATE / REPO_IMPLEMENTATION_BLOCKED_EXTERNAL / RELEASE_FAIL_CLOSED` |
| `U3-C39` | GAP | G1／證據邊界 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/MS-CEP_藍圖.md:L6` | “NOT_INDEPENDENTLY_ACCEPTED / BLOCKED_EXTERNAL” | 2026-10-10 MS-CEP v2.0.0-r2 自標 NOT_INDEPENDENTLY_ACCEPTED 與 BLOCKED_EXTERNAL。 | `FAIL-CLOSED / AUTHOR_BODY_REPAIR_COMPLETED / NOT_INDEPENDENTLY_ACCEPTED / BLOCKED_EXTERNAL` |
| `U3-C40` | FACT | G1／世代日期 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md:L4` | “**日期**：2026-10-13（Asia/Taipei）” | R3 跨藍圖整合工程藍圖正文標示日期為 2026-10-13，版本 r4，而非 inventory 誤判的 2026-08-07。 | `AUTHOR_DESIGN_ONLY / FAIL-CLOSED / DOCUMENT_PATCHED` |
| `U3-C41` | FACT | G1／世代日期 | `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-10_SQS × SWNDF AI量化 Data Brain／Knowledge／Memory Fabric.md:L3` | “message time: 2026-09-18 11:47:43” | 討論-10 訊息時間為 2026-09-18；文內 2026-08-01 是外部研究截止日，不是該文件日期。 | `HISTORICAL_AUTHOR_DISCUSSION` |
| `U3-C42` | FACT | G2／能力分母 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L13` | “7 Primary Kinds 是實體分類，不是七個產品” | 2026-11-05 能力域鑑定報告明示 7 Primary Kinds 是實體分類，不是七個產品。 | `SOURCE_BASED_DESIGN_ANALYSIS_ONLY` |
| `U3-C43` | FACT | G2／證據邊界 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1340` | “但工程可執行與對外效果資格目前不足以判定 Production Ready。” | 2026-11-05 鑑定報告最終裁決認為規劃結構化但工程可執行與對外效果資格不足以判定 Production Ready。 | `SOURCE_BASED_DESIGN_ANALYSIS_ONLY` |
| `U3-C44` | FACT | G2／計劃治理 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L17` | “是否該包會過於龐大?是否要進一步在W波次之下，再規畫各波次的「B 批次」” | 2026-11-15 PLP 微重構升級討論的用戶原題要求評估 W 包過大並在 W 下規劃 B 批次。 | `AUTHOR_DESIGN_ONLY / HISTORICAL_DISCUSSION` |
| `U3-C45` | FACT | G2／需求意圖 | `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md:L16` | “進行「微重構升級修補」” | 2026-11-04 微重構升級討論的用戶要求對 PIPD 全冊做缺口/阻斷/Native E2E 的微重構升級修補，並避免遺漏、壓平、漂移。 | `AUTHOR_DESIGN_ONLY / HISTORICAL_DISCUSSION` |
| `U3-C46` | FACT | G1／世代日期 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md:L9` | “version: 2026-10-19-r2_HIGH_RETENTION_AUDIT_PATCHED_FULL_SUBSTANTIVE_BODY_DESIGN_CANDIDATE” | R5 DOC-17 的正文版本是 2026-10-19-r2 設計候選，不是 2026-08-07 文件。 | `DESIGN_CANDIDATE_NOT_INDEPENDENTLY_ACCEPTED` |
| `U3-C47` | FACT | G1／世代日期 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md:L5` | “version: 2026-10-21-r4_SUBSTANTIVE_AUDIT_REPAIR_DESIGN_CANDIDATE” | R5 DOC-00 的正文版本是 2026-10-21-r4 設計候選，非 2026-08-07。 | `AUTHOR_DESIGN_CANDIDATE_WITH_STATIC_READBACK_ONLY` |
| `U3-C48` | FACT | G2／需求意圖 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L35` | “先讓 SQS MVP 真有用，再完整化 Standalone，最後讓 FULL 可接 FHS/SWOF-GENIE/SWOF Shared。” | R5 2026-11-16 設計升級原意採先 SQS MVP、再 Standalone、最後 FULL 接 FHS/GENIE/Shared 的推進順序。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C49` | FACT | G2／計劃治理 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_主體_主軸_核心_角度.md:L40` | “共有 **24 個候選 Wave Master 與 80 個 B 切片**” | R5 2026-11-16 四軸報告稱有 24 個候選 Wave Master 與 80 個 B 切片，並明示尚未 Owner 核准。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C50` | FACT | G2／技術基座 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md:L33` | “Brownfield Modular Monolith + source-bound typed ports + thin adapters + local file-first state” | R5 2026-11-16 技術選型基座首選 Brownfield Modular Monolith、typed ports、thin adapters、local file-first state，反駁先堆 K8s/Kafka/Redis/Temporal/Restate。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C51` | FACT | G2／能力分母 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md:L86` | “513=440+73 SWOF Workflow Routes” | R5 技術選型基座保留 440 技術身份與 73 SWOF Workflow Routes 組成 513 的公式。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C52` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md:L290` | “舊技術藍圖主 Hermes 0.22.5；r4 以 0.23.1” | R5 技術選型基座明確記錄舊 Hermes v0.22.5 與 r4 v0.23.1 的版本差，保留舊資料為歷史。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C53` | GAP | G2／架構分權 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md:L298` | “SW-01..08 候選語義未獲上游原 ABI” | R5 2026-11-16 技術基座指出 SW-01..08 的候選語義未獲上游 ABI，暫保持 SWOF_OFF。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C54` | FACT | G2／證據與驗收 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_SPEC檢測驗收.md:L282` | “不得宣布舊 30 DOC、工程/FSDT/ECP 全冊已正式 superseded” | R5 2026-11-17 SPEC/檢測/驗收明定：OriginalID、安全 veto、Receiver、Legacy Adoption 等任一條缺件，就不得宣布舊冊已正式 superseded。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C55` | FACT | G2／能力分母 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_SPEC檢測驗收.md:L260` | “PRODUCT1/CAPABILITY39/ARTIFACT94/COMPOSITION16/LIFECYCLE18/PLATFORM12/RUNTIME19 = 199” | R5 2026-11-17 SPEC/檢測/驗收再次固定 7 PrimaryKinds 的 199 分母與 1/39/94/16/18/12/19 分配。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C56` | FACT | G2／Owner 決策 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_校正提問.md:L11` | “若 Owner 不答，僅受影範圍保留 `OWNER_PENDING`” | R5 2026-11-17 校正提問明示：Owner 不答時只對受影範圍保留 OWNER_PENDING，不停止其他合法 READ/DRAFT/REPLAY。 | `AUTHOR_DESIGN_ONLY / OWNER_ANSWERS_PENDING` |
| `U3-C57` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_校正回答.md:L39` | “2026-11-16 已可見” | R5 校正回答在 2026-11-17 記錄 Spec Kit v1.4.1 於 2026-11-16 已可見，較 11-10 的 v1.4.0 新但不代表要安裝。 | `AUTHOR_DESIGN_ONLY / OWNER_DECISION_PENDING` |
| `U3-C58` | FACT | G2／計劃治理 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_全階段藍圖_r2.md:L15` | “waves: 24_CANONICAL_IDS” | R5 2026-11-17 L2 全階段藍圖固定 24 個 Canonical WaveID。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C59` | FACT | G2／衝突 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_全階段藍圖_r2.md:L552` | “80 的歷史候選聲明與逐波 83 個索引字面” | R5 L2 自己登記 CR-B-80-VS-83_OPEN，指出 80 B 歷史聲明與逐波 83 個字面種子不一致。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C60` | GAP | G2／Owner 決策 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_全階段藍圖_r2.md:L1438` | “Q01～Q10 一律 pending” | R5 L2 明示 Owner 尚無同 scope 回執，Q01～Q10 一律 pending，不佔用 R17/HARD 事項。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C61` | GAP | G2／證據邊界 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L4618` | “AUTHOR_DESIGN_ONLY / SOURCE_READ_AND_AUTHOR_STATIC_CHECK” | R5 2026-11-17 L1 自標只到 AUTHOR_DESIGN_ONLY / SOURCE_READ_AND_AUTHOR_STATIC_CHECK，不是 U4、Host 或 Release。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C62` | FACT | G2／證據邊界 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_總藍圖_r2.md:L31` | “所有本輪主張均限 `AUTHOR_DESIGN_ONLY`；實單一律 `FIN_ORDER=DENY`” | R5 2026-11-17 L0 總藍圖把全輪主張限制在 AUTHOR_DESIGN_ONLY，並固定金融實單 FIN_ORDER=DENY。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C63` | INFERENCE | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L23` | “host_target: Hermes v0.23.2” | R5 2026-11-21 SST 作者藍圖把 Host 目標更新為 Hermes v0.23.2；與 R3 r4 的 0.23.1 形成跨文件版本漂移，沒有正式 supersession。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C64` | FACT | G2／證據邊界 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20` | “claim_ceiling: AUTHOR_DESIGN_ONLY” | R5 2026-11-21 SST_PLP r2 自標 claim_ceiling 為 AUTHOR_DESIGN_ONLY。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C65` | FACT | G2／架構分權 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68` | “讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用” | R5 SST r2 將「GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF 下 SQS 仍可用」寫成唯一設計命題。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C66` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L504` | “OpenSpec` \| `v2.1.1 AUTHOR_CANDIDATE” | R5 SST r2 將 OpenSpec 記為 v2.1.1 AUTHOR_CANDIDATE、OPTIONAL_EVAL、no install、不得第二 Canonical PI。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C67` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L505` | “GitHub Spec Kit` \| `v1.4.3 AUTHOR_CANDIDATE” | R5 SST r2 將 GitHub Spec Kit 記為 v1.4.3 AUTHOR_CANDIDATE、OPTIONAL_EVAL、不得 duplicate writer。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C68` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L506` | “Superpowers` \| `v7.0.2 AUTHOR_CANDIDATE” | R5 SST r2 將 Superpowers 記為 v7.0.2 AUTHOR_CANDIDATE，只借有界 TDD/review 方法且不代 R16。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C69` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L507` | “gstack` \| `v1.102.1.0 AUTHOR_CANDIDATE” | R5 SST r2 將 gstack 記為 v1.102.1.0 AUTHOR_CANDIDATE、RESEARCH_ONLY，不得成為第二常駐 Agent 團隊。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C70` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L508` | “GSD Core` \| `v1.22.0 AUTHOR_CANDIDATE” | R5 SST r2 將 GSD Core 記為 v1.22.0 AUTHOR_CANDIDATE、RESEARCH_ONLY，未證前不引入新 queue。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C71` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L516` | “LangGraph / CrewAI / AutoGen / Temporal” | R5 SST r2 將 LangGraph、CrewAI、AutoGen、Temporal 列為 NOT_ADOPTED / DEFER_NOFIT 的外部編排替代品。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C72` | GAP | G2／架構分權 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L2150` | “shared_ports: 8/8_DESIGNED_NOT_BOUND” | R5 SST r2 的結尾自檢把八個 Shared Ports 標為 8/8_DESIGNED_NOT_BOUND，不是已綁定或已驗收。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C73` | FACT | G2／證據邊界 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L25` | “本檔只供稽核／追溯、來源摘要與靜態反例” | R5 SST 證據型附錄自限只供稽核/追溯/來源摘要/靜態反例，不能替代實質正文或原 Reader。 | `AUTHOR_DESIGN_ONLY / EVIDENCE_ONLY` |
| `U3-C74` | FACT | G2／證據邊界 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L58` | “DOCUMENT_PATCHED” | R5 SST 證據附錄區分 DOCUMENT_PATCHED 與 SOURCE_SEMANTIC_CLOSED，未取得原 Reader/Host 時仍為 AFFECTED_HOLD。 | `AUTHOR_DESIGN_ONLY / EVIDENCE_ONLY` |
| `U3-C75` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L4625` | “2026-11-09 Release，GitHub 標記 11-10 UTC” | R5 2026-11-17 L1 公開研究表記錄 Hermes v0.23.1 的 Release 日期為 2026-11-09（GitHub 標記 11-10 UTC），但 Release tag 不等於本機 Installed。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C76` | FACT | G2／外部技術選型 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L4633` | “2026-11-15 v1.99.5.0 commit” | R5 2026-11-17 L1 公開研究表記錄 gstack v1.99.5.0 於 2026-11-15 的 commit，版本漂移需再 pin 而非自動更新。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C77` | GAP | G2／證據邊界 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L2148` | “protected_h1_cards: 81/81_AUTHOR_DESIGN_NOT_PH_MATERIALIZATION” | R5 SST r2 自檢標示 81 個 H1 卡只是作者設計，不等於 PH 物理材料化。 | `AUTHOR_DESIGN_ONLY` |
| `U3-C78` | FACT | G2／能力分母 | `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L45` | “ALL_SOURCE_ROWS_RETAINED” | R5 SST 證據附錄對 440/513/378/54 的修補只達 ALL_SOURCE_ROWS_RETAINED，原 R17 approval/Host install 仍 pending。 | `AUTHOR_DESIGN_ONLY / EVIDENCE_ONLY` |
