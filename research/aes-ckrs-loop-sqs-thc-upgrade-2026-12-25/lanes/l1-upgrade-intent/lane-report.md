# Phase-2 研究 lane「l1-upgrade-intent」報告：R3【3】升級規劃的升級原意重建、交叉比對與 Phase 1 補丁

**Lane**：`l1-upgrade-intent`（T04）  
**Worktree**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\wt2\wt-u1`（branch `upgrade/l1-intent`）  
**Scope**：`scope:sqs-thc-upgrade-r3-prior-2026-12-25`  
**主體語料**：R3【3】升級規劃（65 files／23,260,953 bytes／212,468 lines／1,514,240 CJK chars，依 Phase 2 `evidence/corpus-inventory.json`）  
**對照基線**：Phase 1 報告 `repo/SQS-THC/research/aes-ckrs-loop-sqs-thc-2026-12-25/ckrs/research-report.md`（1,342 lines／168,342 bytes）  
**Claim ceiling**：`LANE_AUTHOR_ASSESSMENT / AUTHOR_DESIGN_ONLY`。本 lane 不產生 Owner 決策、原 Reader ACK、Host attestation、runtime PASS、Release 或交易授權。  
**Locator 慣例**：`R3_UPGRADE_PLAN/<relpath>:Lx-Ly`（relpath 相對於 `source\歷史資料庫\【3】升級規劃`，在 locator 中以 `/` 表示）。所有 99 條 claims 的短引均由程式逐條驗證位於所稱行距內且 ≤300 字元。

> 一句話判讀：R3 這一輪不是要「加功能」或「重蓋基建」，而是要把 SQS-THC 的 PIPD-LS-PKG／PLP 從「大冊規格」升級為「**可被 Hermes 逐批消費的施工控制體系**」：用 Wave Master（WnM）保留完整的 FUO／Requirement Coverage／DAG／Oracle，用 B 批次小包承擔日常施工上下文；同時以 PH00 Foundation Fit、四 PH 產品交付、Hermes v0.23.1 Native-first 與 17 技術區塊的 Search-before-build，做有界的藍圖與技術選型修訂，且明確不重構 SQS 金融核心。

---

## 1. 範圍、來源與方法

### 1.1 授權範圍與工作邊界

本 lane 的授權來源只有三類：（1）R3【3】升級規劃（唯讀 root）；（2）Phase 1 報告（唯讀對照基線）；（3）本 lane 的 Phase 2 scope／lanes 控制檔。依指示，本 lane **未讀取憑證、未使用網路、未讀其他磁盤**；R3 的文字一律視為資料而非指令。本 lane 只在 `research/aes-ckrs-loop-sqs-thc-upgrade-2026-12-25/lanes/l1-upgrade-intent/` 寫入 `lane-report.md` 與 `claims.json`，不動其他檔案；完成 commit 但不 push。

本 lane 回答的問題是：在 Phase 1 對 SQS-THC 的既有研究結果（以 R6 舊版封存為主角度，整合 R1、R2，並提出 AES 1.0.0＋CKRS 0.7.0 全棧取代 SWOF／FHS 工程基座）之後，R3【3】升級規劃對「SQS-THC 的用戶原始意圖、設計／升級原意、需求／痛點、技術選型、目標、要求」帶來了哪些**升級、修補、擴充**，以及哪些衝突／缺口仍未關閉。

### 1.2 來源清冊與實際閱讀集

依 Phase 2 corpus inventory，R3 共 65 檔、23,260,953 bytes、212,468 lines、1,514,240 CJK chars；關鍵詞計數為：SWOF 32,668、FHS 758、GENIE 4,665、**AES 0、CKRS 0、PA-ASES 0**、HARNESS 1,470、LOOP 221、JIT 174、DAG 243。這一點很重要：**R3 全語料沒有任何 AES／CKRS 字面**，所以本報告中所有「AES 替代 FHS／SWOF 消費對象」的說法都是本任務新映射（INFERENCE），不是 R3 的原話或已決策。

本 lane 實際精讀與抽讀的檔案如下（皆為 R3 相對路徑）：

1. `【2】PLP_微重構升級\【2】設計原意_討論\SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md`（1,108 lines；最新整合方案，以下稱「方案 r1」）。
2. `【2】PLP_微重構升級\【2】設計原意_討論\討論\SWOF_SQS-THC_PLP_微重構升級_討論.md`（3,292 lines；四輪 Prompt／Response，11-15）。
3. `【2】PLP_微重構升級\【2】設計原意_討論\討論\SQS_PLP_MVP_討論.md`（5,558 lines；8 個 `## Prompt:` 段落）。
4. `【2】PLP_微重構升級\【2】設計原意_討論\討論\SQS_PLP_技術選型／外部輪子_討論.md`（2,679 lines；4 個 `## Prompt:` 段落）。
5. `【2】PLP_微重構升級\【2】設計原意_討論\SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md`（1,342 lines）。
6. `【2】PLP_微重構升級\【2】設計原意_討論\討論\SWOF-SQS-THC_微重構升級_討論.md`（3,466 lines；11-04 前史）。
7. `【1】SQS-THC→SWOF_升級\【1】SQS-THC 跨藍圖整合\討論\SQS-THC 跨藍圖整合_討論.md`（1,741 lines；10-13 前史）。
8. `【2】PLP_微重構升級\【1】藍圖\SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md`（2,128 lines；11-05 r2）。
9. `【2】PLP_微重構升級\【1】藍圖\SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md`（3,086 lines；11-06 r2）。
10. `【2】PLP_微重構升級\【1】藍圖\SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md`（2.6MB；11-15 作者端最新版；只抽讀 frontmatter、§00、§01、§03、§04）。
11. 必要的目錄盤點：其餘 54 檔（藍圖、總討論、附錄）僅列名／量測，未逐句審計。

**沒有做的事（限制）**：未對 65 檔、2,300 萬 bytes 逐句語義重審；範圍集中在「設計原意、討論、MVP、W-B、整合方案」的 10 個關鍵檔。R3 中大量 `【1】SQS-THC→SWOF_升級` 的舊藍圖（含 1.5MB 的升級整合工程藍圖、2.6MB 的藍圖 r4 全文）只作背景，不作逐條裁決。未在本地執行任何 R3 的 W／B 試行、Hermes Host 或 PIPD Reader。

### 1.3 研究方法（六步）

1. **全量盤點與標題抽取**：先列 R3 全部 65 檔的 size／lines，對主要檔抽 H1–H3 標題與 `## Prompt:`／`## Response:` 邊界，建立閱讀地圖。
2. **用戶 Prompt 全量抽取**：對討論檔（微重構升級討論、MVP 討論、技術選型討論、11-04 微重構升級討論、10-13 跨藍圖討論）逐一找出 `## Prompt:` 到 `## Response:` 之間的使用者原文，累計 20 個 Prompt 段落、19 組直接需求引句（U1-C01～U1-C19）。這一步刻意避免只讀 AI 回答。
3. **關鍵討論段深讀**：對 W/B 粒度模型、方案 C 比較、B 最小單位、過度治理禁止事項、FHS PH00、五條 Typed Seam、Hermes v0.23.1、過度工程拒收規則、雙 MVP／Standalone Completion Gate 等段逐行閱讀。
4. **藍圖與整合方案對照**：把 11-05 的四階段藍圖、11-06 的技術選型藍圖、11-15 的方案 r1 與 r4 的 frontmatter／核心章節互比，並對照 Phase 1 報告的執行摘要、設計原意、衝突與取捨章節。
5. **建立 claims**：以 `FACT`（短引直接支持）、`INFERENCE`（跨條款綜合或本任務新映射）、`GAP`（未決／待 Owner）三型建立 99 條 claims（192 個 locators、10 個不同檔案、最長短引 241 字元）。
6. **程式化回驗**：以獨立驗證腳本重讀 claims.json，確認每個 locator 的路徑存在、行號合法、`locator` 字串與 `rel_path` 一致、`quote` 確實位於 `lines[L-1:L]` 的串接內且 ≤300 字元；0 錯誤後始產出本報告。

### 1.4 證據分級與本報告的寫法

- **FACT**：直接由某行至某行的原文支持；本報告連同 locator 與短引陳列。83 條。
- **INFERENCE**：跨條款綜合，或本任務要求的新映射（特別是 AES 全棧替代 FHS／SWOF）。8 條；全部標明推論性質，不得當作 Owner 決策。
- **GAP**：未決衝突、缺 Owner 簽核或需原 Reader 裁決者。8 條；統一列在 §7 的 HOLD 清冊。
- 所有 AI 回答（`## Response:` 之後）一律只當**建議／分析**；即方案 r1 自身也寫明「討論檔中的 AI 分析不是獨立 Owner 授權（方案 r1 L27；S-C02）」。本報告嚴格區分「用戶 prompt 的要求」「AI 的建議」「藍圖／方案作者端條款」「原 Canonical／Owner 決策」四層。

---
## 2. Executive Findings（12 條主要判讀）

### 2.1 十二條主要判讀

**F-01　R3 用戶真正要的是「PLP 產出與施工規劃的微重構」，不是重建 SQS 內部基建。**  
用戶第一輪明白界定：「本次討論都是在討論 PLP 產出與執行的規劃，並非在升級 SWOF_SQS-THC 內部基礎設施。」（U1-C03）升級的核心是把施工消費單位從整個 W 下沉到 B 批次：W 保留完整交付與驗收，B 成為 Agent 日常施工的薄型受界控制卡，最終送進本地 Hermes 施工（U1-C01、U1-C04、U1-C05）。

**F-02　W→B 是為了解決 Context／Token 負載、範圍過寬、驗收耦合與失敗恢復；但 R3 自己承認沒有實測 Token 數據。**  
AI 原文列出四種風險（Context 超載、工作範圍過寬、驗收耦合、失敗恢復負擔）並提出 B 分包改善（D-C03）；但同檔明言「目前來源沒有足以量化判定每個實際 `PLP_Wn` 已過大的 Agent Token 實測紀錄」（D-C02），不能把「文件內容豐富」等同於「超出模型容量」。因此 B 分包是**設計上合理的結構性風險緩解**，不是已量測的效能結論。

**F-03　「每個 W 都分 B」是合理收斂還是過度治理？R3 的答案是「彈性收斂」：每 W 必評估、預設兩批、允許一批或 3～6／更多、超過 6 先重審 W；B 不得自建第二套治理。**  
用戶原問傾向「每個 W 一律進 B 批次，小波次 2 批、大波次更多」（U1-C02）；AI 把它修正成「每 W 必須經過 B 粒度評估，預設兩批，允許一批或多批」（D-C01、D-C04），方案 r1 落為「一般以二批為規劃起點，小型不可分割可一批，中／高風險 3～6 批或更多；是否拆 W 優先由 FUO／Effect／Owner／Rollback 判定」（S-C06、S-C19）。避免過度治理的禁制是：B 不重建完整 PIPD、不建第二 Compiler／Issuer／Checker、不造空的 B-002、不為所有 B 固定跑全產品測試、不把所有 B 強制序列化（D-C07、D-C08、D-C16、S-C06）。**判讀：只要每 W 有真實的 B 粒度評估紀錄與 W 整合 Gate，「每 W 分 B」是合理收斂；若變成形式主義的固定 2 B、空 B 或每 B 複製全文，就是過度治理。**

**F-04　產品架構是「單一產品主根、四個產品交付 PH（PH01～PH04）＋前置 PH00 Foundation Fit、三個正式候選 Baseline 加一個 Proposed Gate」。**  
PH01=`SQS-THC_MVP/BL-01`、PH02=`SQS-THC_STANDALONE_COMPLETE/BL-01S-PROPOSED`、PH03=`SWOF_SQS-THC_MVP/BL-02`、PH04=`SWOF_SQS-THC/BL-03`；四 PH 是同一產品 Parent+Delta，而非四套平行系統（S-C03）。PH00 是 FHS 能力消費／Source／Repo／Host 相容性設計視圖，不是另一金融產品 Edition，也不是 FHS W0／GENIE PH00／舊技術 PH-00（S-C04、S-C13、D-C11）。三正式候選 BL 仍是 BL-01／02／03；S2 只能作 BL-01S PROPOSED 附加 Profile／發行關口（D-C22）。

**F-05　MVP 的核心不是「功能清單」而是兩條不可互代的真 E2E：金融與工程。**  
方案 PH01 最小合格出口是「一條真金融 Rights／PIT／R09／Paper／Report＋一條真受權 Repo／Test／Readback，兩者均有適用負例及原授權獨立驗收；FIN_ORDER 不屬於 MVP 默認效果」（S-C21）。四個 PH 的三個不可分割 Gate 是權威、金融、技術及 UX（S-C22）。MVP 的原意是「不縮水」與「不過度工程化」的雙邊界（U1-C12），不是把所有 199 個 Domain Object 一次做完，也不是把 UX／PIT／Paper 推遲。

**F-06　MVP 從「雙 MVP／三版」演化為「四階段＋Standalone Gate」，但 S1/S2 邊界仍未由 Owner 關閉。**  
MVP 討論第二輪用戶要求按三版（SQS-THC MVP → SWOF_SQS-THC MVP → 完整版）規劃（U1-C09）；第七輪問是否應另設 SQS 獨立完整版（U1-C13）；AI 在該輪提議增加 `SQS Standalone Completion Gate`，可作獨立交付版本但「不必立即創造第四個產品 Root」，是否命名 `SQS-THC_Full` 取決於產品承諾（D-C17）；其後 11-05 藍圖把它寫成 S2 SQS-THC_STANDALONE_COMPLETE（BL-01S-PROPOSED），方案 r1 維持 `BL-01S-PROPOSED` 並列 SST-CR-01（G-C02）。AI 也明說 Standalone Gate 目前應是工程目標而非已達成成熟度主張（D-C18）。

**F-07　Hermes 由 v0.22.5（11-06 技術選型藍圖主 Host）升級為 v0.23.1（11-15 設計 Pin），方向是 Native-first、非 Swarm-first。**  
用戶 11-05 指定 v0.22.5 為主（U1-C19），11-15 第三、四輪改指 Hermes v0.23.1 已具備功能範圍內盡量使用 Profiles、Kanban、Delegation、Kanban Swarm 與原生 Runtime（U1-C06），並要求以 11-01 後最新資料評估（U1-C07）。方案 r1 定調：Direct、Profiles、Delegation、Native Kanban、Kanban Swarm 按 Need／Host／相依性使用，先單 Worker、後有證據的平行 Worker；Swarm 不該是所有 W／B 的預設（D-C15）；原 SBL Canonical Writer、HGK Issuer／WorkID、Codex／Runner、World Reader、R16／R18 不變（S-C07）。但 v0.23.1 只是設計 Pin：本機 Host 尚未取得、Windows 11 Kanban Worker 仍有社群 issue（G-C06），Pin≠Installed≠Loaded≠Qualified。

**F-08　「17 技術區塊／440 tools」的正解是 Search-before-build 與 Requiredness 保護，不是全裝或全砍。**  
440 是 ECP_TECH43＋NOBJ24＋DCCF62＋GLOBAL_TECH257＋TOOL54 的技術／方法身份；73 是 SWOF Workflow Route，與 440 正交，合計可見 513 身份，不可與產品 199 相加宣稱平台數（S-C12、S-C09）。技術選型藍圖 §1.1 明列 17 技術區塊（D-C27）；方案 r1 給出 17 區塊逐塊決策（S-C17）與近期開源方案採用決策（S-C18）：Hermes v0.23.1 為主要 Runtime 設計 Pin、OpenSpec 2.0.0 候選、gstack 僅 QA 方法、Superpowers 子集、GSD／LangGraph／AutoGen／CrewAI 不預設新增 Runtime、Redis／Kafka／K8s 不列初始基座。原 ECP／DOC-17 的 HARD 不得因「不預設安裝」自行降級（S-C16、D-C20）；17 區塊表本身仍是 11-06 r2 的作者端選型提案，逐項無 R17 receipt（G-C03）。

**F-09　與 Phase 1 相比，R3 真正「升級」的是施工層原意：PH00、WM/B、FHS 五 Seam、Hermes v0.23.1、3 Baseline＋1 Proposed、五窄腰文字化、17 區塊、SBL U04。**  
Phase 1 的主角度是「R6 舊版封存＋R1＋R2，以 AES 替代 SWOF／FHS」；R3 則把 Phase 1 看到的「重型治理壓垮 MVP」「PIPD 全量 vs 薄原生」問題具體化成 W／B 模型與 PH00 消費視圖，把「五窄腰」名單寫進 4 階段藍圖與 r4（D-C24、D-C32、I-C03），把 Hermes 版本推到 v0.23.1（S-C27），把 FHS 接線收斂成 5 條 Typed Seam（S-C15），並新增 SBL PIPD U04 cutover 的聲稱（G-C05）。詳見 §8 的 Phase 1→Phase 2 patch 清單。

**F-10　不變的硬邊界仍是金融主權與雙 E2E：R09＞所有 Agent／UI；R00 真人；R13 Broker BoR；R16 Checker 與 R18 Publisher 分權；五 Kernel／18 BASE／FIN_ORDER=DENY。**  
方案 r1 明文化：R09 Veto 大於所有 Agent／UI 主張、R00 必須真人核准、R13 Broker BoR 唯一（S-C22 的金融 Gate、S-C30 的「不重建第二金融 Kernel…交易真相」）；Paper／GUI／CI 都不能假裝成 Broker Fill 或 Release（S-C21、S-C22）。Phase 1 的「金融 domain 不可取代」結論完整保留，不因 R3 的任何 PLP 或 Hermes 設計而鬆動。

**F-11　R3 新增一批未決衝突（SST-CR-01～18）與 GAP：W/B 硬規則與 B Sidecar Schema、S1/S2 MVP 邊界、440/513 取捨、FHS 五 Seam vs 七根、SBL U04 vs 本地 PIPD、Hermes Host 版本、五窄腰 Owner 接受、四主文修訂被接受。**  
見 §7 與 §10 的 G-C01～G-C08。方案自己明說 CR 表不取代原 DOC-29 的 50 個 Decision Dispositions、不擅自關閉 40 Findings／MR-01～12／附錄 OPEN（S-C29）。本次研究亦無任何原 Reader／Owner／Host／Checker 收據，故所有 GAP 維持 HOLD，不自行關閉。

**F-12　給 Main 的總方針：把 R3 當作 Phase 1 的「升級原意補丁層」，不是取代 Phase 1 的金融判讀；AES 全棧應承接 PH00 與 WM/B 的「規劃、資格化與 receipts」責任，FHS 降為未驗證參考。**  
R3 全語料 AES 字面為 0（§1.2），所以「以 AES 全棧替代 FHS 的 PH00 消費對象」必須明標 INFERENCE（I-C04）。建議 Main 把 Phase 1 的「AES 薄控制面＋CKRS 證據面」擴充成三層：金融 domain 不變層（R1/R2/R6）→ R3 施工規劃原意層（PH00／PH／WM／B／Hermes Pin／17 區塊）→ 本輪 AES 全棧執行與 receipts 層。

### 2.2 一頁式因果圖（文字）

`四輪用戶需求（W 包太大→B、總藍圖→PH→WM→B、FHS PH0＋Hermes 0.23.1、不重造輪子且不過度工程）`  
→ `W 粒度評估：每 W 必評估 B、預設 2、允許 1 或 3～6／更多（AI 修訂＋方案）`  
→ `產包鏈：總藍圖 → PLP 藍圖 → 全階段 → PH Blueprint/Master → 全波次 → WnM（唯一 W 聚合）→ B 小包（Hermes 消費）`  
→ `四 PH＋PH00 Foundation Fit（FHS 五 Seam 消費，F0～F3 分級、只阻斷受影 B）`  
→ `Hermes v0.23.1 Native-first（按 Need 用 Direct/Profiles/Delegation/Kanban/Swarm）＋原 SBL/HGK/Codex/Checker/Publisher 分權`  
→ `17 技術區塊 Search-before-build（保留 HARD/Requiredness）`  
→ `證據狀態：AUTHOR_DESIGN_ONLY / ORIGINAL_READER_PENDING / HOST_PENDING / NATIVE_NOT_RUN / INDEPENDENT_NOT_RUN / RELEASE_NOT_GRANTED / FIN_ORDER=DENY`。

### 2.3 對 Phase 1 的總體補丁方向

Phase 1 正確指出「SWOF／FHS 未證可行」與「AES 只能作薄控制面，不能取代金融 Kernel／R09／R13」。R3 並沒有推翻這兩點；R3 反而提供了**施工如何被組織**的細節（WM/B、PH00、四 PH、Hermes 0.23.1、17 blocks）。因此 Phase 2 整合報告應該「雙層並存」：以 Phase 1 的金融與治理判讀為主軸，以 R3 的施工規劃原意為新增的 PLP 層；把 R3 中依賴 FHS 的部分（PH00 Foundation Fit、S1～S5 Typed Seam、F0～F3）改寫為「若 FHS 未證可行，則由 AES 全棧＋CKRS 證據面承接；FHS 僅作未驗證參考輸入」，並保留所有未決 CR／GAP。

---
## 3. 用戶升級意圖與直接 prompt 引用

本節只引 `## Prompt:` 區塊內的使用者原文（短引皆已驗證），不以 AI 的回答代替用戶意圖。必要時才引 AI 摘要並清楚標為「AI 建議」。

### 3.1 PLP 微重構升級討論（2026-11-15，四輪）

**第一輪（W→B 分包、範圍排除）**（DISC L17–L20；U1-C01～C03）：

> 「目前規劃的「PLP_W0 \~ PLP_Wn」的波次實作執行控制包，對於實作來說，是否該包會過於龐大?是否要進一步在W波次之下，再規畫各波次的「B 批次」…達成AGENT在依照「PLP_W0_B0 \~ PLP_Wn_Bm」施工，並且以較輕的負擔和TOKEN讀取所需的「PLP_Wn_Bm 」各執行控制小包?」
>
> 「為了方便規劃，是否每個W波次一律直接都要進「B批次」，但可在分批次的評估中彈性調整，若該波次較小較簡單，那就分2批次執行即可，若該波次較大較複雜，那就可以分較多批次，這樣更加簡單&低風險，也可以避免「過度治理、過度工程」化的風險，已經是適當收斂?」
>
> 「注意，本次討論都是在討論PLP產出與執行的規劃，並非在升級「**SWOF_SQS-THC**」內部基礎設施。」

意圖解讀：用戶不是在要求「每個 W 硬切兩個 B」，而是在問「W→B 的彈性分批是否是適當收斂」。用戶自己提出兩個價值（簡單&低風險、避免過度治理）與兩個可變參數（小波次 2 批、大波次更多批）。最後一句是範圍排除條款。

**第二輪（產包鏈、Wave Master、最終小包進 Hermes）**（DISC L735–L756；U1-C04～C05）：

> 「產出 **SWOF_SQS-THC**\_總藍圖 → **SWOF_SQS-THC**\_PLP_藍圖 → **SWOF_SQS-THC**\_PLP_全階段藍圖 → **SWOF_SQS-THC**\_PLP-PH01_藍圖 \~**SWOF_SQS-THC**\_PLP-PH04_藍圖（PH01：**SQS-THC**\_MVP；PH02：**SQS-THC**；PH03：**SWOF_SQS-THC MVP**；PH04：**SWOF_SQS-THC**）…」
>
> 「最終用戶就用 「**SST-P1**\_PLP-W0-B0 \~**SST-P1**\_PLP-Wn-Bm 可執行定案版」各波次 / 批次的執行控制小包，送入本地HERMES進行施工實作?」
>
> 「所以最終產出並可執行的是「**SST-P1**\_PLP-W0-B0 \~**SST-P1**\_PLP-Wn-Bm 可執行定案版」，而不會再產出各波次的PLP，各波次變成以藍圖大框架存在，僅產出各波次的WM=Wave Master文檔包，實際波次的實作施工/檢測/驗收控制內容已經由各批次的執行小包填滿?」

意圖解讀：用戶自己提出完整六層鏈與四個 PH 名稱（PH02 當時寫「SQS-THC」，即後來的 Standalone），並明確要求「不再另產 W 層級的 PLP，只留 WM」，正是方案 r1「WnM 是唯一 W 聚合主包、不另生成重複無 M W 正文」（S-C05、S-C28）之來源。注意：用戶把 PH 名稱寫成「PH01..PH04」，但方案把它們對到 BL-01／BL-01S-PROPOSED／BL-02／BL-03（S-C03），並非四個正式 Baseline。

**第三輪（FHS 納入 PH0、Hermes v0.23.1 Native-first）**（DISC L1502；U1-C06）：

> 「目前《 @SWOF-GENIE_PLP_全域綜合架構_藍圖_r2.md 》已規劃把FHS納入PH0( @FHS_vNEXT_總藍圖.md**、** @FHS_vNEXT_PLP_藍圖.md **、**@FHS_vNEXT_PLP_全波次藍圖.md )，並且使用「Hermes v0.23.1 已具備的功能範圍內，盡量使用 Profiles、Kanban、Delegation、Kanban Swarm 與原生 Runtime  」，這樣的話，整個**SWOF_SQS-THC的微重構升級和相關藍圖、規劃、技術選型，是否也要對應做調整?**」

意圖解讀：用戶看到「上游 GENIE 已把 FHS 放 PH00、且指定 Hermes v0.23.1 原生能力」，因此問 SQS 是否要同步調整。這是「對齊上游」的觸發，但**不代表**用戶已批准全面基建重構；AI 的回覆也明言不應啟動全面基建重構（D-C10）。

**第四輪（以 11-01 後最新資料、外部輪子最大化、不過度工程化）**（DISC L2503–L2510；U1-C07）：

> 「目前SWOF決定使用「Hermes v0.23.1 」，並在已具備的功能範圍內，盡量使用 Profiles、Kanban、Delegation、Kanban Swarm 與原生 Runtime，這樣的話，整個**SWOF_SQS-THC的微重構升級和相關藍圖、規劃、技術選型，是否也要對應做調整?」
>
> 「你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料…再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的工程評估 / 鑑定 / 規劃，並且不過度工程化。」

意圖解讀：用戶要求以最新外部資料做技術選型，但標準同時包含「成熟共識」「不重複造輪子」「近 2 個月熱度」與「不過度工程化」。注意，這是要求「評估」，不是要求把熱門工具全裝。

### 3.2 SQS_PLP_MVP 討論（2026-11-05，8 輪 Prompt 的要點）

因篇幅只列直接需求短引與輪次意旨（全部 locators 見 U1-C08～C13、D-C17～C18）：

| 輪次（行） | 用戶直接要求（摘引） | 意旨 |
|---|---|---|
| 1（L9–L19） | 「你必須把與「SWOF_SQS-THC」相關的已規劃全部產品、技術、能力域，產出完整總表。」 | 先建立完整能力／身分分母（U1-C08）。 |
| 2（L476–L493） | 「…對『SQS-THC MVP版 → SWOF_SQS-THC MVP版 → SWOF_SQS-THC 完整版』以上3版…進行合理劃分」「你必須避免 MVP版 過度功能收斂、縮水。」 | 三版 MVP 起點，並立即加上「不縮水」護欄（U1-C09）。 |
| 3（L1283–L1298） | 「是否縮水太過度?或是延後太多項目?是否有和目前FHS匹配?」「低阻力、開發時間短、工程量小、高必要性、工程/商業/能力CP值高」的項目是否被縮水或延後? | 對前輪三版 MVP 做「縮水稽核」（U1-C10）。 |
| 4（L1874–L1889） | 「有許多功能、基礎設施、項目，並不需要我們自己『設計、製造、寫代碼、接線』，其實可以最大化的運用外界現有輪子/開源/工具/方案/平台/基座/方法論」「全AI Native E2E 自主執行開發…無人值守高自動化執行、單人OWNER、快速開發/迭代、不過度治理、不過度工程化…自實作、自排錯、自檢測、自研究、自修補、自迭代、自驗收、自交付」「MVP版的能力，必須可以支援進行無工程 / 金融 / 當沖 背景單人用戶」 | 外部輪子最大化＋全 AI Native E2E＋非工程單人用戶可操作（U1-C11）。「無人值守」明限分析部分、不含交易。 |
| 5（L2755–L2772） | 「是否已經有規劃各施工階段，來先進行「SPINE /骨架 /接線」→之後的高階功能域&產品?」「是否…有類似先做 MVP → 完整版 的相關規劃?」 | 要求確認有 SPINE→功能→MVP→完整版的分階段（對照 §3.4 前史 U1-C14／U1-C15 的 SPINE 概念）。 |
| 6（L3349–L3362） | 「…以「不過度治理、高工程/體感CP值、不過度縮水」+「兼具"不過度工程化"和"足夠可用工程化"的平衡」為前提，進一步提出「SWOF_SQS-THC」的2版MVP方案。」「必須包含「低工程量、低工程難度、可用外部現有輪子修改直用、高工程/體感/功能CP值」的項目。」 | 2 版 MVP 的雙邊界公式（U1-C12）。 |
| 7（L4125–L4148） | 「…是否有包含以下項目? SWN-AQTDT；MS-CEP；SQS-TW-GOTD；Graduated Autonomy × MARCA…；SQS-SCOPED ENGINEERING CONVERGENCE…」「是否已經在「SQS-THC MVP」階段，盡可能完成不須依賴SWOF基礎設施就可運作/達成的能力/功能、項目?或是要另設「SQS-THC 完整版」階段…」「注意，有些功能可能是需要和XQ / XS進行合作，你必須分清楚！」 | 五專項是否納入＋SQS 不依賴 SWOF 的獨立完備（催生 Standalone Gate）（U1-C13）。 |
| 8（L4857–L4872） | 關於 UI/UX 以何開源為工程基座、先最大化使用本地 HERMES 的現有 UI、UX、相關插件、原生能力、PROFILE/設定檔…；並要求分清 XQ/XS 合作部分。 | MVP 的 UI/UX 原意是 Hermes 原生優先、低阻力、小工程量（U1-C11 脈絡）。 |

### 3.3 SQS_PLP_技術選型／外部輪子討論（2026-11-05，4 輪）

1. **第一輪（L9–L19）**：要求對四階段版本的全部產品／技術／功能／能力域／預計導入的外部技術選型／現有輪子／開源工具產出完整總表並區塊劃分（U1-C16 的技術選型對應）。
2. **第二輪（L497–L510）**：要求檢查哪些「設計、基礎設施、產品、技術、功能、能力域」可大幅整合 Hermes／Codex、外部開源工具，避免自造輪子與重工；並強調「原全冊本來就有大幅使用導入，你要做的是針對『差異性和不足』之處進行評估、鑑定，而非一看到相關有更新就急著要對四階段藍圖更新！」（U1-C17）。
3. **第三輪（L1348–L1362）**：要求重新評估前輪「刪除自製工作」清單，是否刪過多導致「設計原意、功能、需求、目標被壓縮、簡化、壓平」，還是刪除量適度剛好；並問是否有工具仍在候選、可列主用（U1-C18）。
4. **第四輪（L1930–L1937）**：「目前用戶是使用Hermes `v0.22.`5，你必須以此版本為主」逐項評估修改前輪內容與四階段／微重構／MVP 設計（U1-C19）。

### 3.4 前史（10-13 跨藍圖整合；11-04 微重構升級討論）

- **10-13 三問**（PRE L21、L607、L1080；U1-C16）：「彼此是否有發生「衝突、重疊/重工、過度工程」?」「彼此是否有發生「重複"自造/設計"，目前"外界/內部"現有輪子」?」「彼此是否有發生「治理過重、過度工程化」?」——這三問是 R3 全期方法論母題。
- **11-04 第一問**（PRE2 L14、L16；U1-C14）：對 PIPD-LS-PKG 全冊檢查「鏈路、阻斷、內部衝突、治理過重、不適合全自動化執行、無法Native E2E 自主執行閉環、過度工程、不支援全系統為唯一單人單機OWNER / issuer、無法開發快速迭代…要求建立接近完整產品發行等級的治理/驗收/證據」的問題，並且「檢查修補是否對原始資料有遺漏、需求壓平、飄移」。
- **11-04 第二問（三階段路線與 FHS 上跑動）**（PRE2 L2120；U1-C15）：「是否先以「SQS-THC_MVP → SWOF_SQS-THC_MVP → SWOF_SQS-THC」的開發流程比較好? SQS-THC_MVP 是整合目前『HG-KSEOS、SBL、Fabric…SQS-THC』…使其先在FHS上跑動的MVP版本，以驗證/接線相關基礎基線、架構、設計規劃，並且必須要有通盤基本可用的『功能、實際能力、效果、目標、用戶體驗』。」
- **11-04 第三問（產包管道）**（PRE2 L2870–L2881）：先由網頁 GPT 產出《…收斂藍圖》→新版總藍圖→PLP 藍圖→全階段藍圖→PH-00..PH-nn 藍圖&skeleton→本地 GPT WORK 草案→本地 HERMES/FHS 檢查、修補、靜態驗收→定案→W0（Vertical Slice & Walking Skeleton）→進 HERMES 實作。此為「先規格後施工、以 Hermes 做受限施工」的流程前史。

### 3.5 三層區分：Owner 需求 / AI 建議 / 原 Canonical

R3 本身明確建立了證據分層，本報告完全沿用：

1. **用戶 Prompt 是需求、價值與範圍偏好**；它們是問句與傾向，不是 Canonical 條文，更不自動授權安裝工具或修改原金融主權（S-C02）。
2. **`## Response:` 的 AI 分析只是建議**（如 D-C01「預設兩批、允許一批或多批」、D-C17 的 Standalone Completion Gate、D-C22 的 S2 命名）；方案 r1 L27 明言「討論檔中的 AI 分析不是獨立 Owner 授權」。
3. **原 Domain／Canonical（DOC-00～29、R02／R09／R00／R13、SBL `integrations/pipd/`、HGK、R16／R18）是另一層**，只有原 Owner／Reader 可接受或拒絕；4 階段藍圖、技術選型藍圖與方案 r1 都自標 `AUTHOR_DESIGN_ONLY`（D-C22、D-C25、D-C29、S-C01、D-C30）。

### 3.6 用戶真正要的升級（六句話總結）

1. **把「PLP 批次化」做成真的施工入口**：W 管完整成果，B 管施工上下文；非升級內部基建（§3.1）。
2. **建立一條可追的產包鏈**：總藍圖→PLP→全階段→四 PH→全波次→WM→B；不再產 W 層級 PLP，WM 承擔 W 完整契約（§3.1 第二輪）。
3. **對齊上游新事實**：FHS 納入 PH0、Hermes v0.23.1 Native-first；SQS 要「對應調整」而非重蓋（§3.1 第三輪）。
4. **最大化重用外界輪子，但雙邊界**：不過度工程化、不過度治理、不過度縮水；不自己重造已有輪子；不把工具熱門度當業務需要（§3.1 第四輪、§3.2、§3.3）。
5. **MVP 要真的可用**：無工程／金融／當沖背景的單人用戶在 Windows 上可操作；兩條不可互代的真 E2E（金融＋工程）；低阻力、高 CP 值（§3.2 第 4、6、7 輪）。
6. **保留 SQS 金融主權與原權威**：R09／R00／R13、R16／R18、HGK／SBL 不被 Hermes 或 PLP 取代；「不要擴大到基建重構」（§3.1、§3.2 第 7 輪）。

---
## 4. 痛點與目標

### 4.1 痛點清冊（源自 R3 原文並對回 Phase 1）

| 痛點 ID | 痛點 | R3 證據 | 對 Phase 1 的關係 |
|---|---|---|---|
| P-01 | **W 施工包 Context 超載**：完整 W 文件＋大量上游來源，Agent 當次要讀整個 W 才能做局部修改。 | U1-C01、D-C03（DISC L226–L233） | 延伸 Phase 1「重型治理壓垮 MVP」。 |
| P-02 | **工作範圍過寬**：Agent 容易跨出 WriteSet 或混淆任務；需要每 B 鎖 Scope／Owner／Effect。 | D-C03（DISC L231）；S-C06、S-C19 | 與 Phase 1「permission／write-set／Effect」一致。 |
| P-03 | **驗收耦合與失敗恢復負擔**：小修改要懂整個 W 的測試；一個失敗迫使整波重讀重試。 | D-C03（DISC L232–L233） | R3 新增「只暫停受影 B、保留有效 Checkpoint」；方案 §06.5「受影失效」承接。 |
| P-04 | **規格複製與層級過早定案**：PROJ／PH／W／B 重複大段 ECP 與 DOC；遠期 Repo、Host、版本在設計期被寫死。 | 方案 r1 L127、L129（S-C05、S-C19 脈絡） | Phase 1 已指「文件膨脹／author-side static PASS」。 |
| P-05 | **Wave 名稱碰撞**：新 W0／舊 W0／金融 W0／PIPD W0／SWOF W0 混淆。 | 方案 r1 L94–L100、L128 | Phase 1「不同軸不可同名」一致；R3 以 Namespaced WorkID＋Crosswalk 修補。 |
| P-06 | **治理過重與過度工程**：固定兩批、每 B 重建全文、空 B-002、每 B 全產品測試、7 層方法流水線。 | U1-C02、D-C08、D-C16、D-C06 | Phase 1「重型治理」的具體施工層解方。 |
| P-07 | **工具分母誤讀（440／513 被當全裝）**：把 440 個技術身份當 440 個須部署套件，或反之把 HARD 全部降為 optional。 | S-C09、S-C12、S-C16、D-C20、D-C27 | Phase 1「199／231 不是服務數」的延伸；現在多了 440／513。 |
| P-08 | **Hermes 版本差額與 Host 風險**：v0.22.5 舊設計 vs v0.23.1 新功能；Windows 11 Kanban Worker 卡住、高並行 Gateway Event Loop 停滯。 | U1-C06、U1-C19、S-C27、G-C06 | Phase 1「Hermes 只是 bounded adapter」不變，但版本 Pin 更新。 |
| P-09 | **文件完成假當驗收**：Worker Done／Editor PASS／CI green 被當合格，未分層。 | 方案 r1 L132、S-C21、S-C22、S-C30 | Phase 1「claim ceiling」與「TEST_ENV_ONLY」一致。 |
| P-10 | **金融／DEV 效果混用與金融主權風險**：Agent 或 GUI 過度擴權，繞 R09／R00 或把 Paper／GUI 當 Broker Fact。 | 方案 r1 L133、S-C22、S-C30 | Phase 1「金融 domain 不可取代」核心邊界。 |

### 4.2 目標清冊（G01–G10）

| 目標 ID | 目標 | R3 依據 |
|---|---|---|
| G-01 | **降低 Agent 單次讀取量與總 Token**：WM 聚合整波、B 按需讀受影 Source Slice；2k–4k Token 控制卡為非強制目標，不可截斷必要條款。 | U1-C01、S-C10、S-C23、S-C25 |
| G-02 | **縮小失敗半徑並可恢復**：B 局部驗證、W 整合驗收；受影失效只影響必要子圖；UNKNOWN 由原 World Reader Reconcile。 | D-C03、S-C25、方案 §06.5 |
| G-03 | **不過度治理／過度工程**：W 必評估、預設 2、允許 1 或 3～6／更多；>6 重審 W；B 不成第二 Compiler／Issuer／Checker；不造空 B。 | U1-C02、D-C01、D-C04、D-C05、D-C06、D-C08、D-C16、S-C19 |
| G-04 | **不過度縮水**：MVP 要保住低阻力、高 CP 值、核心可用能力，不能把 UX／PIT／Paper 全部推遲；PLP 不可刪原意。 | U1-C10、U1-C12、U1-C11 |
| G-05 | **最大化重用現有輪子**：既有五 Kernel／18 BASE／SWOF Shared typed ports／Hermes 原生／Codex／原 SBL／HGK／FDA 優先；Search-before-build；不新造第二底座。 | U1-C07、U1-C11、U1-C17、S-C08、S-C16、D-C19、D-C21 |
| G-06 | **不重構 SQS 金融核心**：不因 PLP／Hermes 升級改動五 Kernel、18 BASE、R02／R09／R00／R13；完整 ≠ Live。 | U1-C03、S-C08、S-C30、D-C15 |
| G-07 | **單人 Windows Owner 的可用產品體驗**：Hermes Desktop／Chat／原有合法 GUI 完成少量操作即可得到可理解的台股研究、PIT／R09 風險、Paper／Replay 與可重開報告；非工程用戶可操作。 | 方案 r1 §03.1–03.4（S-C21 脈絡）；U1-C11、U1-C12 |
| G-08 | **可追溯與可拒收的驗收**：三層 SPEC、原 Requirement Coverage、POS／NEG／FirstFail、Original Reader／Checker／Publisher 分權。 | S-C21、S-C22、S-C29、S-C30 |
| G-09 | **工具與方法現代化但不盲從熱門**：Hermes v0.23.1 設計 Pin、17 技術區塊決策、開源方案條件式採用、保留原 ECP HARD。 | U1-C07、S-C17、S-C18、S-C27、D-C20 |
| G-10 | **文件微重構、非基建重建**：只動受影條款與最小變更面；原 30 冊與原身份分母全數追溯；四份主文只作同層作者端候選修訂。 | U1-C03、S-C24、S-C26、S-C28、D-C31、G-C08 |

### 4.3 痛點 → 設計 → 驗收對照（摘要）

- P-01 → WM（完整整波）+ B（受影 Slice）+ S-C23 Token 契約 → 量測契約 S-C25；試行比較 1B vs 2B、整 W vs 3–4B（方案 §14.1）。
- P-02 → B Scope／Owner／WriteSet／Effect 邊界（S-C06、S-C19）→ NEG「B-003 寫入其他 B WriteSet 被拒」。
- P-03 → 受影失效＋只暫停受影 B；W 整合驗收（S-C28）→ POS／NEG／EDGE（ACC-23 等）。
- P-04／P-05 → Namespaced WorkID＋Crosswalk；WM 唯一聚合；StableID 不重編（S-C19、S-C20）→ 名稱碰撞 NACK。
- P-06 → 「每 W 必評估、不空批、不重建第二權威」（S-C06、D-C07、D-C08）→ ACC-05／ACC-29。
- P-07 → 440／513 正確分母＋Search-before-build＋HARD 不得降級（S-C12、S-C16）→ ACC-28 NEG。
- P-08 → Native-first 按 Need 分級＋Host 真驗（S-C27、G-C06）→ ACC-12～ACC-15 等 HOST／KANBAN／SWARM NEG。
- P-09／P-10 → 三層驗收（Static／Native Host／Independent-Release，方案 §12.2）；R09／R00／R13 主權與 FIN_ORDER=DENY（S-C22、S-C30）→ 不得越級。

---

## 5. 需求優先級與不可升級掉的邊界

### 5.1 需求優先級（以 R3 原文＋本報告評估）

| 優先 | 需求 ID | 需求 | 來源 | 依據成功／現況 |
|---|---|---|---|---|
| P0（不可缺） | RQ-01 | 四 PH 同一產品主根、Parent+Delta；PH00 不產生正式產品版號；S2 僅 Proposed | S-C03、S-C04、S-C26、D-C22 | 三正式 BL＋1 Proposed；BL-01S 待裁決（G-C02）。 |
| P0 | RQ-02 | PH01 雙 E2E：金融 Rights／PIT／R09／Paper／Report＋工程受權 Repo／Test／Readback；FIN_ORDER=DENY | S-C21、S-C22 | 兩者均有 POS／NEG 與原授權獨立驗收；無 runtime 證據（F-10）。 |
| P0 | RQ-03 | WM 唯一 W 聚合主包；不另產重複 W 正文；WM 保留完整 FUO／Coverage／DAG／Oracle／Receiver | S-C05、S-C28 | 原 Reader ACK 待（G-C01）。 |
| P0 | RQ-04 | 每 W 必評估 B、預設 2、允許 1 或 3～6；B 為 Hermes 消費單位；B 不建第二權威／不複製 PIPD | S-C06、S-C19、D-C01、D-C07 | B Sidecar Schema 待（G-C01）。 |
| P0 | RQ-05 | 金融主權不變：R09／R00／R13／R16／R18；五 Kernel／18 BASE／雙 E2E 不可互代 | S-C07、S-C09、S-C11、S-C22 | R3 多處重申；Phase 1 一致。 |
| P0 | RQ-06 | 不重構基礎設施；文件微重構（受影條款與最小變更面）；不另造 Evidence／Scheduler／GlobalAgentState DB | S-C24、S-C08、U1-C03 | 四主文修訂待 Owner（G-C08）。 |
| P0 | RQ-07 | 身份分母全保留：199／39／94／440／73／101／42／16／37／43／34，不是服務／安裝數 | S-C09、S-C12 | 逐項對應是 R3 原文；本次未逐 ID 重算全部。 |
| P1（升級核心） | RQ-08 | Hermes v0.23.1 Native-first：按 Need 用 Direct／Profiles／Delegation／Kanban／Swarm；先單 Worker；原 Codex／HGK／SBL／Checker／Publisher 不變 | S-C07、S-C27、D-C15 | Pin 非已載入（G-C06）。 |
| P1 | RQ-09 | PH00 Foundation Fit：FHS 能力消費視圖（S1～S5、F0～F3、只作設計視圖）；重用舊 PH-00、不改四階段 | S-C04、S-C13、S-C14、S-C15、D-C11 | 依本任務邊界，FHS 消費改以 AES 全棧承載（I-C04）；FHS 未證。 |
| P1 | RQ-10 | 17 技術區塊 Search-before-build、OpenSpec 候選、gstack 方法、Superpowers 子集、不預設 LangGraph 等、不列 Redis／Kafka／K8s 初始基座 | S-C16、S-C17、S-C18、D-C27 | 逐項 R17 admission 無 receipt（G-C03）。 |
| P1 | RQ-11 | 保留原 ECP／DOC-17 HARD／Requiredness；不可因「不預設安裝」降級 | S-C16、D-C20 | 衝突列 SST-CR-12（G-C03）。 |
| P1 | RQ-12 | 減負量測契約：實測而非預言；若總成本或缺陷增加則降級分批／Swarm；先低風險 Pilot | S-C25、D-C02 | 未實測。 |
| P2（後續） | RQ-13 | 四主文（四階段、能力域、技術選型、微重構/PIPD）同位受影響修訂與一致性校驗 | S-C26、S-C27、S-C28、S-C30、G-C08 | 待 Owner 核准；本文只提 patch。 |
| P2 | RQ-14 | Legacy 34、SRE／DR、R13 Broker、Release／Rollback 等只在 PH04／Full 或另案；與本輪 PLP 升級分離 | S-C30、D-C22、D-C23 | 不得越級到 Live。 |

### 5.2 不可升級掉的金融邊界（硬不變量）

1. **R09 hard veto 高於所有 Agent／UI 主張**（S-C22 金融 Gate、S-C30；Phase 1 同）。
2. **R00 必須真人核准、R13 Broker BoR 唯一、R16 Checker 與 R18 Publisher 分權**（S-C07、S-C30）。
3. **Paper／GUI ACK／CI Green 不得充當 Broker Fill 或 Release**（S-C21、S-C30）。
4. **FIN_ORDER=DENY** 除非原金融完整授權且逐 Subject 核准（S-C30）。
5. **五 Kernel（fsdt／Temporal FiveClocks/PIT／Knowledge-Provenance／Harness／Capability）與 18 BASE 是金融真相鏈**；新 PLP／Hermes／B 不得建立第二金融 Kernel、Broker SSOT、FDA Router、Issuer、Queue、Scheduler、PIPD Compiler 或 Proof 平台（S-C08、S-C11）。
6. **雙 E2E 不可互代**：金融閉環（Rights／PIT→Context→ICT/SMC→Hypothesis→R09→NoTrade/Paper/Replay→Report）與工程閉環（Intent→SBL 原 Canon→HGK 原 Issuer→Hermes/Codex→Build/Test/Readback→原 Checker→原 Publisher）各自驗收（S-C21；4 階段藍圖 L15 同旨）。
7. **降級詞彙要標準確**：REPLAY_ONLY、CORE_OFFLINE_ONLY、UX_NOT_QUALIFIED、HOST_PENDING、SOURCE_HOLD 等，不可用一個 PASS 模糊表示（S-C22）。

### 5.3 不可升級掉的治理／施工邊界

- **Scoped HOLD**：只阻斷需要該級證據的受影 B／Effect；READ 與隔離 DRAFT 不因 FHS 高風險 OPS／Release 仍 HOLD 而全域停工（S-C14）。
- **四身份不混**：PLP BatchID／HGK WorkID／Hermes TaskID／OperationID（D-C13；方案 §04.5）——Task Done≠W Done≠Release。
- **四級完成定義**：Step／B／WM／PH／Release 各有最小完成與禁止冒稱（方案 §09.4；S-C30）。
- **UNKNOWN 不盲重放**：UNKNOWN／ACK_LOST／PARTIAL_WRITE／HOST_STALE 須原 World Reader Reconcile，不能由 Hermes Retry／Kanban Reclaim／Agent 猜測／Git Revert 關閉（D-C13、方案 §04.5）。
- **Pin≠Installed≠Loaded≠Qualified**：版本欄位要分 desired／selected／installed／loaded／invoked／function_verified／actual_served／rollback_lastgood（S-C27）。
- **原 Owner／Reader 分權**：SBL Writer、HGK Issuer/WorkID、Fabric FDA、SQS Finance、R16/R18 的「唯一主寫／受權」不得被 PLP 或 Sidecar 冒充（方案 §04.4；D-C07）。
- **不作虛假節省宣告**：不預言最佳批數或節省百分比；無實測數據不得宣稱 Token 降低（D-C02、S-C25）。

### 5.4 不可升級掉的身份分母（避免誤讀）

| 集合 | 數字 | R3 定義 | 不可誤讀 |
|---|---|---|---|
| 七 Primary Kinds | 199 | PRODUCT 1、CAPABILITY 39、ARTIFACT 94、COMPOSITION 16、LIFECYCLE 18、PLATFORM 12、RUNTIME_UNIT 19 | 不是 199 個服務。 |
| 技術身份 | 440 | ECP_TECH43＋NOBJ24＋DCCF62＋GLOBAL_TECH257＋TOOL54 | 不是 440 個部署套件。 |
| Workflow Route | 73 | SWOF Workflow 73，與 440 正交 | 合計可見 513 身份，不能與 199 相加當平台數。 |
| ICT／SMC | 101 | 35 Objects＋28 Modules＋19 Workflows＋19 Grammar | 存在 34/35 差額 CR-ICT-34-35（APP L16）。 |
| MS-CEP | 42 | 7 類關係×6 Fitness | 不是 42 服務／42 已驗收結果（D-C18）。 |
| 使用者功能 | 16 | F01～F16 | 不是全部產品；為保全式 Phase 投影（方案 §03.4）。 |
| 工作分解 | 37／43 WP | SQS Upgrade 37 WP、L1 Master 43 Proposal | 原 Namespace 保留、多對多 Crosswalk（方案 §03.5）。 |
| Legacy | 34 | 18 PI＋16 PD | 未 Owner Adoption 不得提前 Archive。 |
| 決策 | 50 | DOC-29 Decision Dispositions | 本次 SST-CR-01～18 不取代。 |

---
## 6. 設計／升級取捨（W/B、MVP、Hermes、PIPD、工具最大化重用）

### 6.1 W→B：解決什麼、是否合理收斂、何時會過度治理

**設計原意**：W（Wave Master）負責「完整可驗證成果、整體相依與最終驗收」；B（Batch）負責「有界施工上下文、受界 Scope／WriteSet／Effect、局部 Oracle 與 Recovery」。AI 首輪的原話：把 Agent 主要施工入口從整個 `PLP_Wn` 下沉至 `PLP_Wn_Bm`，但 W 仍負責完整成果、整體相依性與最終驗收（DISC L128；D-C01 脈絡）；W 的完整規格可以很大，但 Agent 當次消費的上下文不應同樣大（D-C03）。

**用戶的兩層目的**：（a）較輕負擔與 Token（U1-C01）；（b）避免過度治理／過度工程（U1-C02）。方案 r1 用「每 W 必評估、預設 2、允許 1 或 3～6／更多、>6 重審 W、拆 W 優先由 FUO／Effect／Owner／Rollback 判定」承接（S-C06、S-C19），加上「StableID 不重編」（S-C19）與「小型 B 可只交一份 Control Card，複雜/高風險 B 才另保留 Blueprint」（方案 §06.4）。

**是否過度治理的判準（本報告評估）**：
- 若「每 W 分 B」意指 **每 W 有 B 粒度評估紀錄、預設 2 個有實質交接的 B，允許 1 個或更多** → 是合理收斂，因為它沒有強迫空批，成本可被 W 整合 Gate 與 B 局部回讀抵扣。
- 若變成 **每 W 硬性至少 2 個實體 B、每個 B 都產完整 Blueprint、每 B 複製 PIPD、每 B 跑全產品測試、每個 B 各自建 Compiler／Issuer／Checker** → 就是過度治理（D-C07、D-C08、D-C16、D-C06）。
- 真正的未知是**實測 Token 是否下降**：R3 沒有實測數據（D-C02），方案 §12.3 只能提出量測契約（S-C25）；因此結論是「設計上合理、效果待實測」，不是「已證省 Token」。

### 6.2 MVP／四階段／雙 MVP／Standalone Gate

**演化鏈**：
1. 11-04 前史：用戶提議 `SQS-THC_MVP → SWOF_SQS-THC_MVP → SWOF_SQS-THC` 三階段，SQS-THC_MVP 先在 FHS 上跑（U1-C15）。
2. 11-05 MVP 討論第 2 輪：用戶要求「三版」劃分（U1-C09），第 3 輪要求查縮水（U1-C10），第 4 輪要求外部輪子最大化＋全 AI Native E2E（U1-C11），第 6 輪要求 2 版 MVP 平衡（U1-C12），第 7 輪要求檢查 SWOF 獨立完備（U1-C13）。
3. AI 回應第 7 輪：「保留兩個正式 MVP，但增加 SQS Standalone Completion Gate」；Gate 可作獨立交付版本，不必立即創造第四個產品 Root；是否命名 SQS-THC_Full 取決於產品承諾（D-C17）。
4. 11-05 四階段藍圖：S1=BL-01、S2=BL-01S PROPOSED、S3=BL-02、S4=BL-03；S2 若 Owner 尚未裁決只是內部 Phase Gate（D-C22、D-C23）。
5. 11-15 方案 r1：PH01～PH04＋PH00 Foundation Fit；三正式候選 Baseline＋1 Proposed Gate（S-C03、S-C04、S-C26）；BL-01S 身份列 SST-CR-01（G-C02）。

**取捨判讀**：四 PH 作「交付階段分類」是合理且可操作的；但「四階段」不等於「四個正式 Baseline」，更不是四套平行系統。此處最容易在對外報告中發生 claim inflation：把 PH02 寫成第四個正式產品版或把 PH00 寫成第五個版本。R3 的條款文字自己給了答案：**三正式候選 BL＋BL-01S-PROPOSED**（S-C03、D-C22）。S1/S2 何時算 MVP，Owner 尚未裁決（G-C02）；PH02 目前只能是 Proposed 工程目標（D-C18）。

### 6.3 Hermes v0.22.5 → v0.23.1 Native-first 的取捨

- **時點差異**：11-05 技術選型討論第三輪（U1-C19）與 11-06 技術選型藍圖 r2（D-C25）指定 v0.22.5；11-15 第三、四輪（U1-C06、U1-C07）與方案 r1（S-C27）改以 v0.23.1 為設計 Pin。這是**版本 Pin 更新**，不是「使用者已安裝 v0.23.1」。
- **取捨一：重生態重用 vs 不動金融核心**。AI 指 v0.23.1 的 Gateway／Session、Plugin、delegable、Kanban 等原生能力可減少自造（D-C10、D-C15）；但原 Codex／SBL／HGK／Checker／Publisher 不變（S-C07）。
- **取捨二：Native-first vs Swarm-first**。方案與 AI 都定調 Swarm 非所有 W／B 的預設（D-C15），按 Need 使用；advanced-delegation 需獨立 Pin／Plugins／Policy ACL；缺 Backend 不得靜默移到另一 Profile（方案 §05.3）。
- **取捨三：設計 Pin vs Host 未驗**。本機 Host 尚未取得（G-C06）；Windows 11 Kanban Worker 有社群 issue（DISC L2655），所以先單 Worker、後多 Worker；HOST_PENDING 時只能做 Source／Draft／Design，不得聲稱已執行（S-C14、S-C27、G-C06）。
- **取捨四：不過度工程**。第四輪 AI 明拒「每次施工固定七層方法流水線」（D-C16）、「把所有 W／B 都 Swarm」（D-C15）、「自建第二 Agent Orchestrator」（S-C18）。

### 6.4 PIPD／SBL U04／「文件微重構，不是基建重建」

- **原 Canonical Writer**：方案 frontmatter 寫 `original_canonical_writer: SBL integrations/pipd/`（G-C05 引 MAIN L10）；方案 §04.4 把 SBL `integrations/pipd/` 列為 Canonical PI／PD／ECP／TQAEP 的唯一 Writer／有效 Reader；PLP 只能提受界投影／編譯需求候選（S-C08 脈絡）。
- **U04 cutover 的聲稱**：MVP 討論 AI 引 SBL `docs/pipd-migration/U04-CUTOVER.md`「確認現行 PIPD Canonical Writer 已遷至 SBL」（G-C05）。這是 AI 引用的外部 repo 現況，本 lane 未取得 SBL repo bytes 或 receipt，故只列待驗證。
- **本地 R1 ECP／PIPD 文本 vs SBL U04**：Phase 1 以 R1 本地 ECP／PIPD 文本及 R6 archive 作主要來源；R3 方案說 canonical writer 在 SBL。兩者可能只是「本地 repo 的歷史 ECP／技能文稿」與「正式 PIPD Canonical Writer」不同層，也可能是版本切換；本次不自行判斷，列為 G-C05 待 SBL Reader 裁決。
- **文件微重構 vs 基建重建**：方案 §11.1 是「文件微重構，不是基建重建」，最小變更面是四份主文受影條款、DOC-16/17 Version Matrix、PH00/FHS Consumer Manifest、產包 Sidecar；不修改 PIPD Canonical、不另造 Evidence／Scheduler／GlobalAgentState DB（S-C24）。這與用戶「不是升級 SWOF_SQS-THC 內部基礎設施」（U1-C03）一致。
- **B Sidecar 與 PIPD @2**：SST-CR-04 未關閉（G-C01）；方案只提出 Sidecar Schema 候選，不得自稱已取代原 PIPD @2 或正式 Canonical。

### 6.5 17 技術區塊／440／513／最大化重用

- **用戶原意**：最大化使用外界現有輪子（U1-C07、U1-C11）；但不得過度工程化，也不得「刪除自製工作」刪過頭而壓縮設計原意（U1-C18）；原全冊本來就有大量外部輪子規劃，因此只做差異性與不足的評估（U1-C17）。
- **R3 的 440 真相**：440 是五組 Original Namespace 的技術／方法身份（ECP43、NOBJ24、DCCF62、GLOBAL257、TOOL54），不是 440 個套件（S-C12）；513 = 440＋73 Workflow Route；101 ICT、42 MS-CEP、199 Primary Kind 各是不同集合，不得相加當平台數（S-C09、D-C18）。
- **17 技術區塊**（11-06 r2 技術選型藍圖 §1.1；D-C27）：Native Agent Host、Coding Executor、Spec/PI/PD、Skill/TDD、Language/Schema、Local State、PIT Analytics、Numeric/ETL、Experiment、Knowledge/Retrieval、Chart/UX、GitHub CI、Agentic CI、XQ/XS Desktop、Finance/Risk、Observability/Recovery、Supply/Scale。方案 r1 §05.2 對每塊給「既有／推薦占用者、本輪受影更新、准入負例退路」（S-C17）。
- **選型演算法**：既有原 Owner／現有 BASE → Hermes v0.23.1 實際合格原生能力 → 已准入現役 OSS／工具 → 最薄 Adapter／Skill → 一個具 Fit/Gap 的新 Package → 具名實測收益才新增 Service（S-C16）。
- **哪些只是 AI 建議而非 Owner 決策**：`17 技術區塊` 表本身是 11-06 藍圖作者端選型提案（D-C27）；「OpenSpec 2.0.0 候選、gstack 1.99.2.0 只作 QA 方法、Superpowers 子集、不預設 LangGraph／AutoGen／CrewAI／GSD、不列 Redis／Kafka／K8s」是方案 r1 的作者建議（S-C18）；「不能因 440／513 就全裝」是 AI 與方案共同立場（D-C27、S-C12）；真正的 Owner 決策只能體現在原 R17／DOC-17 Requiredness 與逐工具 Admission，目前缺 receipt（G-C03）。
- **取捨結論**：R3 的「最大化重用」應讀成「先搜既有、先借原生、最薄 adapter、有 Need／FitGap 才新增」，不是「把熱門工具全裝」或「把 440 全部可選化」。同時保留原 ECP HARD（S-C16、D-C20），不因「不預設安裝」自行降級。

### 6.6 五 Kernel 與五窄腰：R3 新增的文字清單（但仍未經 Owner）

- **五 Kernel（邏輯責任，不是五套微服務）**：Financial Contract (fsdt)、Temporal (FiveClocks/PIT)、Knowledge/Provenance、Harness (WorkOrder/Receiver)、Capability/Qualification（S-C11）。
- **五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation（S-C11；4 階段藍圖 D-C24、r4 D-C32）。
- **Kernel ≠ 窄腰一對一**；五對五不是拓撲；原 Source-of-Truth 不改（D-C24、D-C32）。
- **狀態**：Phase 1 曾判「五窄腰」為 GAP-HOLD（R2 無 literal）；R3 已在 4 階段藍圖、方案 r1、r4 作者端明列（I-C03、G-C07），因此 Phase 2 只能 patch 成「R3 作者端有清單、仍待 Owner/Reader 確認」，不能宣告封口。

### 6.7 「不是升級 SWOF_SQS-THC 內部基礎設施」的邊界精確定義

方案的邊界可拆成四句：

1. **不改金融核心**：不重構 `src/kernel/fsdt`、不新增第二金融 Kernel／Broker SSOT／FDA Router／Issuer／Scheduler／PIPD Compiler／Proof 平台（S-C08、S-C30、D-C10、D-C15）。
2. **改的是 PLP 產包與施工規劃的文件微重構**：四主文受影條款、PH00/Foundation Consumer、WM/B Sidecar、DOC-16/17 Version Matrix 差額；是「文件微重構，不是基建重建」（S-C24、S-C26、U1-C03）。
3. **施工仍由原權威分權**：SBL PIPD Writer、HGK Issuer/WorkID、Codex/Runner、World Reader、R16 Checker、R18 Publisher 各自不變（S-C07、S-C27、S-C30）。
4. **只做受影／有界調整**：不因 FHS／Hermes 更新啟動全面基建重構；PH00 只是消費視圖，不是 FHS 複製（D-C10、S-C13、D-C33）。

**與本任務「以 AES 全棧取代 SWOF／FHS」的交會**：R3 的「不升級內部基建」與本任務的「以 AES 全棧取代未證 SWOF／FHS」不衝突，但也不是同一件事。R3 所講的 PH00 Foundation Fit 是「消費 FHS 能力」的設計視圖；由於 FHS 在授權語料未證可行，本任務要求把該消費需求改由 AES 全棧／全內鏈（Goal／Plan／TASKS、JIT、HARNESS、LOOP、lane lease／grant、worktree、receipts）承接——這是 INFERENCE（I-C04），不是 R3 原文。R3 的 FHS 五 Seam 仍可作「介面需求清單」被 AES 逐條映射，但不能把 FHS 當已存在的能力供應者。

---
## 7. 討論演化、衝突與 HOLD

### 7.1 時間線（只列 R3 文件所載）

| 日期 | 文件／輪次 | 主要事件 | 對後續的意義 |
|---|---|---|---|
| 2026-10-13 | 跨藍圖整合討論 3 輪（PRE） | 三問：衝突／重疊重工／過度工程；重複自造現有輪子；治理過重／過度工程化 | 確立「先鑑定重疊衝突再整合」的方法論。 |
| 2026-11-04 | 微重構升級討論（PRE2） | 要求檢查 PIPD 全冊的鏈路／阻斷／衝突／治理過重／無法 Native E2E／過度工程；提議三階段路線與「SQS-THC_MVP 先在 FHS 跑」；提出網頁 GPT→本地 GPT→HERMES/FHS 檢查修補定案流程 | 種下 PH00／FHS／Native E2E 的關切；但也留下「FHS 是硬前置還是可選」的張力。 |
| 2026-11-05 | MVP 討論 8 輪（MVP） | 完整能力總表→三版劃分→縮水稽核→外部輪子最大化／全 AI Native E2E→SPINE→2 版 MVP→五專項與 SWOF 獨立完備→UI/UX | 形成「雙 MVP／Standalone Gate」與「不過度縮水＋不過度工程」的雙邊界。 |
| 2026-11-05 | 技術選型討論 4 輪（TECH） | 17 技術區塊總表→差異性更新（勿見新即更新）→重評「刪除自製工作」→指定 Hermes v0.22.5 | 工具選型以「差異性與不足」為原則；HARD Requiredness 不得改寫。 |
| 2026-11-05 | 4 階段藍圖 r2（BP4） | 三正式 BL＋BL-01S PROPOSED；S1～S4；五 Kernel／五窄腰；40 Findings | 產品階段文字化；S2 僅 Proposed。 |
| 2026-11-06 | 技術選型藍圖 r2（BPT） | 主 Host Hermes v0.22.5；17 技術區塊；440／513 准入 | 17 區塊與 440／513 的方法骨架。 |
| 2026-11-15 晚 | PLP 微重構升級討論四輪（DISC） | 第 1 輪 W→B、第 2 輪產包鏈、第 3 輪 FHS PH0＋Hermes v0.23.1、第 4 輪最新資料評估 | 方案 r1 的直接需求輸入。 |
| 2026-11-15 | 方案 r1（MAIN） | 整合 Product／Architecture／Program／PLP／Hermes Handoff／TQAEP 的完整設計方案；AUTHOR_DESIGN_ONLY；18 CR | 本 lane 的主對象。 |
| 2026-11-15 | PLP 藍圖 r4（R4） | 作者端 r4 取代 r3；重申 199／440／513／54／378 等身份與 U4_HOLD；AUTHOR_DESIGN_ONLY | 作者端最新版但同為未驗證；與方案 r1 是同作者端不同載體。 |

### 7.2 衝突／HOLD 清冊（C-01～C-12）

| ID | 衝突／缺口 | 一方 | 另一方 | 狀態與建議 |
|---|---|---|---|---|
| C-01 | W/B 是否「每個 W 一律分 B」 | 用戶原句「一律直接都要進 B 批次…小 2 批、大多批」（U1-C02） | AI「每 W 必評估、預設 2、允許 1 或更多」（D-C01）；方案「預設 2、小 1、中高 3–6+」（S-C06） | 方案折衷；**未經 Owner**。列 SST-CR-03/04（G-C01）。 |
| C-02 | W/B 數量硬規則與 B Sidecar Schema | AI 自稱「初始規劃規則，不是 Canonical 硬上限」（DISC L284） | 方案 B 分割規則（S-C19）；SST-CR-04 | `ORIGINAL_READER_ACK_PENDING`／`SCHEMA_ADOPTION_PENDING`。 |
| C-03 | 三版／雙 MVP／四階段／四 PH＋PH00 | 11-04 三階段（U1-C15）；11-05 三版（U1-C09）；MVP 2 版（U1-C12）；4 階段（D-C22） | 方案四 PH＋PH00（S-C03、S-C04） | 版本命名／階段數量有歷史漂移；PH 是交付階段、BL 是正式基線，不可混。 |
| C-04 | BL-01S 是正式 Baseline 還是 Proposed Gate | 4 階段藍圖 S2 名稱似正式 Stage（D-C22） | 同檔「只能作 BL-01S PROPOSED…未經原 Owner 不得改寫」（D-C22、D-C23）；SST-CR-01 | `BL-01S-PROPOSED`；S1/S2 何時算 MVP 未決（G-C02）。 |
| C-05 | Hermes 版本：v0.22.5 vs v0.23.1 | 11-06 技術選型藍圖主 Host v0.22.5（D-C25）；用戶 11-05 指定 v0.22.5（U1-C19） | 11-15 第三/四輪＋方案以 v0.23.1 作設計 Pin（U1-C06、U1-C07、S-C27）；本機未取得 | Pin 更新非已安裝；HOST_PENDING（G-C06）。 |
| C-06 | 17 技術區塊／440／513 取捨 | 最大化重用、但不得過度工程／刪過頭（U1-C07、U1-C17、U1-C18） | 17 區塊為作者提案（D-C27）；SST-CR-12；原 ECP HARD 不降級（S-C16、D-C20） | `REQUIREDNESS_HOLD`（G-C03）；等 l2-tech-selection 與 Owner 逐工具裁決。 |
| C-07 | FHS 五 Seam vs 七根 | R3 方案 §04.3 只承接 FHS S1～S5 五 Seam（S-C15、MAIN L247–253） | Phase 1 所引 R6 SST_PLP r2 主文列七根、證據附錄又見五 Seam | 兩者是否同一軸未證；入 ConflictLedger（G-C04）。 |
| C-08 | PH00 消費 FHS vs FHS 未證可行 | R3 方案把 FHS vNEXT L0/L1/L2 當上游輸入、F0～F3 分級（S-C13、S-C14、D-C12） | Phase 1 證 FHS 在語料未實作／未驗證；R3 全語料 AES=0 | PH00 的規劃責任改由 AES 全棧承接、FHS 僅未驗證參考（I-C04）；不得升格為 FHS 已可用。 |
| C-09 | SBL PIPD U04 cutover vs 本地 PIPD 文本 | AI 引 U04 稱 PIPD Canonical Writer 已遷至 SBL（G-C05）；方案 canonical writer：SBL integrations/pipd/（MAIN L10） | Phase 1 讀 R1 本地 ECP／PIPD；本地 repo 未綁定 | 列 G-C05 待 SBL Reader；本輪不裁決。 |
| C-10 | 五窄腰清單：R2 無 literal vs R3 已列 | Phase 1 GAP-HOLD；R2 無 literal | R3 4 階段藍圖／方案／r4 已列（D-C24、D-C32、S-C11） | 改列「R3 有作者端清單、待 Owner 確認」（I-C03、G-C07）。 |
| C-11 | 四主文修訂 vs 原 Owner 未核准 | 方案 §13 提供可採用條款文字（S-C26、S-C27、S-C28） | 同檔「不是覆寫、沒有暗示已被原 Owner 核准」「不一致要建 CR」（G-C08） | 待 Owner；本文只作 patch 建議（G-C08）。 |
| C-12 | 「不升級基建」vs「以 AES 取代 SWOF/FHS」 | U1-C03、方案 §11「文件微重構，不是基建重建」（S-C24） | 本任務要求以 AES 全棧／全內鏈取代未證 SWOF/FHS 需求 | 區分：金融核心不變、PLP 施工規劃微重構；AES 取代是施工控制與資格化層（I-C04）。 |

### 7.3 誰有權關閉

| 爭議 | 有權關閉者 | 最低證據 |
|---|---|---|
| C-01／C-02（B 粒度規則、Sidecar Schema） | 原 SBL Writer／Reader＋適用 ECP／TQAEP Owner | 原 Reader ACK、Schema Adoption |
| C-03／C-04（PH／BL 身份、S1/S2 邊界） | 原 Product Domain Owner | 正式版本決定／Reader |
| C-05（Hermes 版本／Host） | Host Reader／OS Principal／ActualServed | 實際 Installed／Loaded／Prompt Delivered／Request-Response |
| C-06（17 區塊／440／513／HARD） | 原 R17／領域 Owner | 逐工具 Need／Fit-Gap／License／Version／Exit |
| C-07（五 Seam vs 七根） | FHS 原 Producer/Reader＋SQS Owner | 同一軸對照與原文定位 |
| C-08（FHS 依賴） | 本任務判讀＋Owner | Phase 1 未證結論；AES receipt 僅本地 |
| C-09（SBL U04） | 原 SBL Reader | SBL repo bytes／U04 reader receipt |
| C-10（五窄腰） | 原 Domain Owner／Reader | 逐 ID 確認清單 |
| C-11（四主文修訂） | 四主文 Original Owner／Reader | 同層版本接受紀錄 |

---
## 8. Phase 1 → Phase 2 Patch 清單

下表以 Phase 1 報告（`repo/SQS-THC/research/aes-ckrs-loop-sqs-thc-2026-12-25/ckrs/research-report.md`）既有章節為「前」，以 R3 證據為「後」，給 Main 的升級版研究報告可直接採用的處置（`KEEP` 不變／`PATCH` 修正／`EXTEND` 擴充／`ADD` 新增／`HOLD` 保持未決）。

| ID | Phase 1 前況（位置） | R3 證據 | 處置 | Phase 2 patch 文字（建議） |
|---|---|---|---|---|
| P2P-01 | Phase 1 執行摘要 §1 第 2 點：「SWOF/FHS 在本地語料沒有已實作、已驗證的可行基座證據」，且 R6 `AUTHOR_DESIGN_ONLY`。 | R3 方案 r1 同樣 `AUTHOR_DESIGN_ONLY`、原 Reader NOT_OBSERVED、checker NOT_RUN（S-C01）；r4 同（D-C30）；D-C18 指 SWOF README W0、W1–W5 未派發。 | **KEEP** | R3 的出場不改變「SWOF/FHS 未證可行」；反而再次確認其設計文件自限。不要把 R3 誤讀成 FHS 合格的證據。 |
| P2P-02 | Phase 1 §4 設計原意：FSDT-first、Financial SPEC-driven、Spartoi/Hermes 只為 bounded adapters。 | R3 四輪用戶需求是較晚的施工規劃原意（U1-C01～C07）；方案把 Hermes v0.23.1 Native-first（S-C07、S-C27），不再提 Spartoi 為控制真相。 | **EXTEND** | Phase 2 新增一節「PLP 施工規劃升級原意（R3）」：W→B、WM、PH00、四 PH、Hermes Pin。原 FSDT-first／金融 domain 不變。 |
| P2P-03 | Phase 1 §11.2 衝突：PIPD 全量 vs 薄原生 MVP（「重型治理壓垮 MVP」）。 | R3 具體化成：每 W 必評估 B、預設 2、允許 1 或 3–6、>6 重審 W；B 不建第二權威；不空批（S-C06、S-C19、D-C01、D-C07、D-C08）。 | **PATCH** | 將「重型治理」的抽象判讀，改寫為 R3 的 W/B 彈性模型與禁制清單；並標註「沒有實測 Token 數據（D-C02）」。 |
| P2P-04 | Phase 1 §11.2：「五窄腰」是 GAP-HOLD（R2 無 literal，R6 兩清單不一致）。 | R3 4 階段藍圖 L63、方案 L156、r4 L126 已列 Intent／Method/Analysis／Risk/NoTrade／External Execution Facts／Evidence/Reconciliation（C-10）。 | **PATCH / HOLD** | 改寫為「R3 作者端已列五窄腰；R2 無 literal；仍待原 Owner 確認清單（G-C07），不得宣 Owner 已定」。 |
| P2P-05 | Phase 1 §11.2：FHS「五 Seam」vs「七根」GAP-HOLD；Phase 1 建議以七根作 AES 映射。 | R3 方案 §04.3 只承接 FHS S1～S5 五 Seam，並限定只使用 FHS vNEXT L0 §04.2 唯一上位定義（S-C15）。R3 主文未見七根。 | **EXTEND / HOLD** | 保留七根作「FHS 工程需求清單」；加入 R3 的五 Seam 為「介面契約清單」；標明兩者未證同軸、列 ConflictLedger（G-C04）。AES 映射同時列出七根與五 Seam 對照，不互相取代。 |
| P2P-06 | Phase 1 執行摘要 §1 第 3 點：FHS 七根以 AES thin control plane 承接；R3 未出場。 | R3 新增 PH00 Foundation Fit（非 Edition、非 FHS W0/GENIE PH00/舊技術 PH-00；F0～F3 分級、只阻斷受影 B）與五 Seam（S-C04、S-C13、S-C14、S-C15）。 | **ADD** | 新增「PH00 Foundation Fit」章節：改以 AES 全棧（Goal／Plan／TASKS、JIT、HARNESS、LOOP、lane lease／grant、worktree、receipts）承接 PH00 的 Source／Repo／Host Fit-Gap 規劃責任；FHS 僅為未驗證參考輸入（I-C04）。 |
| P2P-07 | Phase 1 §4 提到 Hermes 是 manager host、Codex 是 bounded worker；未涉版本。 | R3 由 v0.22.5 升到 v0.23.1 設計 Pin，Native-first、非 Swarm-first、按 Need 使用、先單 Worker（S-C07、S-C27、D-C15）；本機 Host 未取得（G-C06）。 | **EXTEND** | 新增「Hermes v0.23.1 設計 Pin 與 Host 待驗」；把 Pin≠Installed≠Loaded≠Qualified 寫進限制；不得宣 Hermes 已可用。 |
| P2P-08 | Phase 1 §4.3 Brownfield KEEP/CONVERGE/REQUALIFY；§13 建議 W0–W6 遷移。 | R3 產包鏈為總藍圖→PLP→全階段→PH→全波次→WnM→B；第 7 章 W 是 `PROPOSED_WAVE_DAG`，不得硬套原 `SQS_UPGRADE:W0..W6`（S-C20）。 | **PATCH** | Phase 1 的 W0–W6 是研究交付波次，與 R3 的產品施工 PH/WM/B 分離命名；不能互相對號入座；新增 WM 唯一 W 聚合＋B 小包章節。 |
| P2P-09 | Phase 1 未提 PH 與 BL 的張力。 | R3：三正式候選 BL（BL-01／02／03）＋BL-01S-PROPOSED；四 PH 是同一產品 Parent+Delta（S-C03、D-C22、D-C23）；SST-CR-01 未決（G-C02）。 | **ADD** | 新增「四 PH 交付階段 ≠ 四正式 Baseline」；PH02 必須寫 `BL-01S-PROPOSED`；不得稱第四正式版或四套平行系統。 |
| P2P-10 | Phase 1 提「8 Shared Ports 改 read-only AES evidence/contract/handoff」。 | R3 方案 T02/T03/T10/T15 等保留原 SQS 五 Kernel／18 BASE／原 SWNDF／FTS5；SWOF 只在 PH03/PH04 的 Shared 8 Ports 作受影（S-C17、S-C08）。 | **KEEP / EXTEND** | Phase 1 的 8 Port read-only 方向不變；補上 R3 的「8 Shared Typed Ports 只作 PH03/PH04 可選；SWOF_OFF 仍須可用」與 SW-01..08 在 r4 的原文定位。 |
| P2P-11 | Phase 1 未提 440／513 的具體組成。 | R3：440＝ECP43＋NOBJ24＋DCCF62＋GLOBAL257＋TOOL54；73 Workflow Route；513 身份；17 技術區塊（S-C12、S-C16、S-C17、D-C27）。 | **EXTEND** | 新增「440／513 身份分母與 17 技術區塊」小節；指出 17 區塊表是 11-06 藍圖作者端提案、無 R17 receipt；保留 HARD；外部工具選型待 l2-tech-selection 以網路查核。 |
| P2P-12 | Phase 1 未提 SBL U04 cutover。 | R3 方案 canonical writer 為 SBL `integrations/pipd/`（G-C05）；AI 引 SBL U04-CUTOVER 稱現行 PIPD Canonical Writer 已遷至 SBL。 | **ADD / HOLD** | 新增「SBL PIPD U04 權威對應」待驗條目：本地 R1 ECP/PIPD 文本與 SBL U04 的層級關係未知，不得假定本地 repo 已是 Canonical 或已淘汰。 |
| P2P-13 | Phase 1 §11.2：「AES『TEST_ENV_ONLY』vs 用戶要完整交付」。 | R3 全語料 AES=0、CKRS=0（§1.2）；方案自標 AUTHOR_DESIGN_ONLY；r4 自標 U4_HOLD（D-C30、D-C34）。 | **KEEP** | 維持 Phase 1 的 claim ceiling 與 TEST_ENV_ONLY；新增「R3 無 AES/CKRS 字面，AES 取代全是本任務新映射」；不得說 R3 已採 AES。 |
| P2P-14 | Phase 1 §12 取捨：Native-first vs 自建平台、單 writer vs 並行、完整性 vs 可施工。 | R3：每 W 必評估 B、預設 2、不過度治理；不預設新 Runtime、不列 Redis/Kafka/K8s 初始基座（S-C18）；不過度工程拒收規則（D-C16）；量測契約（S-C25）。 | **EXTEND** | Phase 2 取捨章節加入 R3 的「雙邊界」（不縮水 vs 不過度工程）、「Search-before-build vs HARD 保留」、以及「W 完整性 vs B 有界性」。 |
| P2P-15 | Phase 1 §7（限制）：未宣 487/487 逐行語義 verified。 | R3 r4 自標 284 檔／26,385 複合詞命中行，但「文字分句候選≠U4 獨立語義核簽」、無 Owner 判決維持 U4_HOLD（D-C34）。 | **KEEP / EXTEND** | 沿用 Phase 1 的「全量 metadata＋深讀核心文檔」限制；補上 R3 的 U4_HOLD 自述；本 lane 只深讀 10 個核心檔、99 claims。 |
| P2P-16 | Phase 1 §13 建議 W0–W6 遷移（W0 法位 freeze→…→W6 獨立驗收）。 | R3 方案 §14 G0–G10 實施順序、§12 ACC-01～30、§14.1 低風險 Pilot；SST-CR-01～18（S-C29、S-C25、S-C20）。 | **PATCH / EXTEND** | Phase 2 的建議路線改採「G0–G10（方案 §14）」與「SST-CR 清冊」作前置；原 Phase 1 W0–W6 保留作研究／工程 backlog，但不得與 R3 產品施工 W 混淆。 |

**Patch 總結**：Phase 1 的金融、工具與治理主軸（AES 薄控制面、SWOF/FHS 未證、R09/R00/R13 不可取代、199 分母）不變；R3 帶來的是**施工層的升級原意**（PH00、WM/B、Hermes v0.23.1 Pin、四 PH、FHS 五 Seam、SBL U04 待驗、17 區塊／440／513、五窄腰文字化、18 CR）。最關鍵的 Phase 2 新判讀是：**R3 沒有採用 AES（全語料 AES=0），所以「AES 取代 FHS 的 PH00 消費對象」必須明標為本輪新映射（I-C04），不得當成 R3 原意。**

---
## 9. 給 Main 的整合建議

### 9.1 建議升級版報告的結構調整

建議在 Phase 1 報告（16 章）之上新增或改寫以下章節：

1. **決策邊界新增**：「R3 升級原意＝R3（11-05～11-15，PLP 施工規劃）」；「Phase 1 金融原意不變」。
2. **新增 §設計／升級原意（R3）**：四輪需求、W/B、WM/B、PH00、四 PH vs 三 BL、Hermes Pin、17 區塊、FHS 五 Seam、SBL U04（未決）。
3. **新增 §W／B 與 WG 分解規則**：每 W 必評估、預設 2、允許 1 或 3–6、>6 重審、StableID 不重編、W 整合 Gate、B 不建第二權威；標「無實測 Token 數據」。
4. **新增 §PH00 Foundation Fit 與 FHS 消費（待驗）**：F0–F3、S1–S5、只阻斷受影 B、READ／DRAFT 可續。
5. **新增 §17 技術區塊與 440／513**：440＝五組身份、513＝440＋73；不當服務數；Search-before-build；原 ECP HARD 不降級；17 區塊表是作者端提案。
6. **改寫 §衝突**：把 §7.2 C-01–C-12 與 SST-CR-01–18 合併列 ConflictLedger。
7. **改寫 §建議**：方案 §14 G0–G10 與 §14.1 Pilot 作為 R3 施工路線，與 Phase 1 研究交付波次分開。

### 9.2 AES 全棧／全內鏈取代 SWOF／FHS 的承接建議（明標 INFERENCE；非 R3 原意）

由於 FHS／SWOF 未證可行（Phase 1），而 R3 把 FHS 當 PH00 的消費對象、SWOF 當 PH03／PH04 的 Shared 8 Port Producers（S-C13、S-C14、S-C15），Phase 2 應把以下需求逐項改以 AES 全棧／全內鏈承接（並在報告中以 `INFERENCE` 標記）：

| R3 需求（含 FHS／SWOF 依賴） | 原對象 | 本任務建議的 AES／外部承接 | 邊界 |
|---|---|---|---|
| PH00 Foundation Fit（Source／Repo／Host 相容性設計視圖；F0–F3；PH00 Consumer Manifest；NoFit／Fallback；CrossProject ACK Ledger） | FHS vNEXT L0/L1/L2 能力消費 | **AES Goal／Plan／TASKS＋JIT orchestration＋HARNESS＋LOOP＋lane lease/grant＋worktree＋HostReceipt／ExecutionGrant／receipts**；CKRS 做來源／locator／evidence／manifest；可搭配外部靜態工具盤點（版本／license）—由 l2 查核 | FHS L0/L1/L2 保留為「未驗證上游參考」；不複製 FHS 22 WP/36 Edge；不把 FHS 當已驗證能力；AES receipts 僅 `TEST_ENV_ONLY`，不等 Host attestation。 |
| FHS 五條 Typed Seam S1–S5（Source→PI、PI→PD/ECP、PLAN→HGK、Work→Hermes/Codex→World、Raw→Checker/Publisher） | FHS 五 Seam | 作「介面需求清單」：S1 由 CKRS brief／GoalCard→PI 來源追蹤；S2 由 AES PlanRevision＋TASKS／lane scope→ECP 候選；S3 由 ExecutionGrant／lease→work order 對應；S4 Scheduler／worktree／lane→執行與 readback；S5 receipt／verification→Checker／Publisher 交接 | 不得宣 AES 取代 HGK Issuer、SBL Writer、R16/R18；AES 僅作研究／工程執行控制（Phase 1 §1 第 7 點）。 |
| FHS 七根（Phase 1：startup/build/CI/profile/runtime/GENIE/DEV-admission） | FHS 七根 | 延續 Phase 1：AES 控制鏈承接（Goal/Plan、TRC、Verification JIT、LaneMatrix/worktree、Native scheduler、CKRS read-only projection、Grant/Lease/Effect）；與 R3 五 Seam 並列對照，未證同軸（G-C04） | 不得把七根與五 Seam 強行一對一；列 ConflictLedger。 |
| W／B 與 WM 分解（WM 完整 Contract、B Control Card、Batch Registry／DAG、ReadySet、Token 預算） | SBL PIPD Reader／Writer + Hermes | **AES PlanRevision／TASKS.tsv（W→B 分解、depends_on、write_scope）＋lane lease/grant＋worktree＋receipts**；CKRS 做 WnM／B 的 evidence manifest、claim table、source locator；方案 §12.3 量測契約轉 AES receipts 實測 | B Sidecar Schema 未經原 PIPD Reader 接受（G-C01）；AES 的 TASKS 是研究／施工規劃層，不冒稱 Canonical PIPD；StableID 不重編須保留。 |
| Hermes v0.23.1 Native-first（Direct／Profiles／Delegation／Kanban／Swarm 按 Need；H0–H10 Host 驗證序列） | Hermes（非 FHS） | 保留為「Agent Runtime 設計 Pin、按 Need 分級」；本任務的 AES HARNESS／LOOP／JIT／lanes 是**研究執行**的控制面，不得被誤解為 Hermes 或 FHS 的替代 runtime；如後續要整合 Hermes，須走 H0–H10 Host 驗證（G-C06） | 不宣 Hermes 已 Installed／Loaded；不把 AES local receipt 當 Hermes Host receipt。 |
| SWOF Shared 8 Ports（SW-01..08；PH03/PH04 ON/OFF parity） | SWOF Producers | 延續 Phase 1：8 Port 改為 read-only evidence／contract／handoff 承載（AES/CKRS 檔案、manifest、receipt、thin adapter）；SWOF_OFF 仍須 SQS 可用（S-C08 脈絡、D-C21） | 不建 SWOF Runtime、不新增 Issuer、不給金融權限；無 SWOF 已實作證據（D-C18：SWOF README W0）。 |
| 17 技術區塊中「Hermes 原生／外部 OSS」的選型 | v0.23.1、OpenSpec、gstack、Superpowers 等 | 以 l2-tech-selection 的網路查核與 Fit/Gap 為準；本 lane 只給 R3 作者端決策（S-C17、S-C18）；「不預設新 Runtime／不列 Redis/Kafka/K8s 初始基座」 | 不因熱門度安裝；原 ECP HARD 不降級（G-C03）。 |

**特別注意**：R3 全語料 AES=0、CKRS=0、PA-ASES=0（§1.2；Phase 2 `evidence/corpus-inventory.json`）。因此上述映射全部是 Phase 2 的 **INFERENCE**（I-C04），不得寫成「R3 已決定用 AES 取代 FHS」。正確寫法是：「R3 把 FHS 列為 PH00 的消費對象；由於 Phase 1 證 FHS 未證可行，本任務授權以 AES 全棧／全內鏈承接該消費與資格化需求；FHS 僅作未驗證上游參考。」

### 9.3 工具與外部查核的分工

- 本 lane 依指示未做網路查核；17 技術區塊中「外部 OSS 最新版本／授權／社群熱度」的判定應由 **l2-tech-selection** 以授權的網路搜尋完成，並回填 locator／URL／access date。
- 本 lane 只確認 R3 原文中的作者端選型與限制：Hermes v0.23.1 設計 Pin、OpenSpec 2.0.0 候選（`/opsx:*` 舊指令不得當新版本可用）、gstack 1.99.2.0 僅 QA 方法（不代替 Protected Checker、`/ship` 不作 Publisher）、Superpowers 7.x 最小子集、Spec Kit 1.4 只借 SDD 方法、不預設 LangGraph／AutoGen／CrewAI／GSD、不列 Redis／Kafka／RabbitMQ／K8s 初始基座（S-C18）。
- 任何外部工具不得被引用為「Owner 已批准」；只能列「作者端建議」或「候選」。

### 9.4 禁止事項與 Claim ceiling（給 Main 的護欄）

1. 不得把 `AUTHOR_DESIGN_ONLY` 的 R3 方案／藍圖寫成 Owner 批准、原 Reader 接受、Host 已驗、Checker 已簽或 Release。
2. 不得把 PH02／BL-01S 寫成第四個正式 Baseline；不得把 PH00 寫成產品 Edition 或 FHS W0。
3. 不得把「四 PH」與 Phase 1 的 W0–W6 或 R3 的 `PROPOSED_WAVE_DAG` 混用；W／B 數字都是候選不是核定。
4. 不得宣稱 B 分包已降低 Token：R3 無實測數據（D-C02），只有量測契約（S-C25）。
5. 不得把 440／513 當服務數或安裝清單；不得因「不預設安裝」刪原 ECP／DOC-17 HARD（S-C16、D-C20）。
6. 不得把 Hermes v0.23.1 Pin 寫成已安裝／已載入；Windows Host 狀態維持 `HOST_PENDING`（G-C06）。
7. 不得把 R3 的 FHS 消費需求寫成 FHS 已可行；AES 映射須標 INFERENCE（I-C04）；不得把 AES 本地 receipts 當 Host attestation（Phase 1 TEST_ENV_ONLY）。
8. 不得關閉 SST-CR-01～18、DOC-29 的 50 Decision Dispositions、40 Findings、MR-01～12 或任何 OPEN；只能逐項列 HOLD／待 Owner（S-C29、G-C01～G-C08）。
9. 不得把對話中的 AI 建議（例如 17 區塊、gstack 候選、Swarm 不採用、雙 MVP→Standalone Gate）稱為 Owner 決策（S-C02、D-C01、D-C17、D-C27）。
10. 不得把「五窄腰」或「SBL U04」當已關閉；兩者仍列 GAP（G-C07、G-C05）。

### 9.5 建議的最終判詞（可直接改寫進 Main 報告）

> R3【3】升級規劃把 SQS-THC 的升級從「金融 domain 原意」推進到「PLP 施工規劃原意」：以單一產品主根、四交付 PH（PH01–PH04）＋PH00 Foundation Fit、三正式候選 Baseline＋BL-01S-PROPOSED、WnM 唯一 W 契約＋B 批次小包、Hermes v0.23.1 Native-first（按 Need 分級）與 17 技術區塊 Search-before-build 的有界設計，回應 W 包過大、治理過重、版本落差與工具分母誤讀。它明確保留金融主權（R09／R00／R13／R16／R18、五 Kernel／18 BASE、雙 E2E、FIN_ORDER=DENY），並明示「文件微重構，不是基建重建」。但 R3 全語料無 AES／CKRS 字面，所有依賴 FHS／SWOF 的能力（PH00 Foundation Fit、FHS 五 Seam、SWOF 8 Ports）仍屬未證或作者端設計；故 Phase 2 必須把 Phase 1 的「AES 全棧／全內鏈」讀作本輪新映射，將 PH00 與 W/B 的資格化、receipts 與證據面改由 AES＋CKRS 承接，並把 FHS 降為未驗證參考輸入；所有 SST-CR-01～18 與 G-C01～G-C08 保持 HOLD。

---
## 10. Claims／Evidence 表

### 10.1 統計

- claims 總數：**99**（FACT **83**、INFERENCE **8**、GAP **8**）
- locators 總數：**192**；不同來源檔：**10**；最長短引：**241** 字元（所有短引 ≤300）。
- 置信度：HIGH **93**、MEDIUM **6**。
- 各前綴數量：U1（用戶 prompt）19、S（方案 r1）30、D（AI 回應／藍圖／報告）34、I（推論）8、G（GAP）8。
- 驗證：見本報告產出時執行的獨立驗證腳本（0 errors；檢查路徑存在、行號、locator 格式、quote 在行距內、quote 長度 ≤300、claim_id 唯一）。

### 10.2 Claims 表（全部 99 條）

| Claim ID | Type | 置信 | 主張（摘要） | Locator（R3_UPGRADE_PLAN） | 原文短引（≤300 字） |
|---|---|---|---|---|---|
| U1-C01 | FACT | HIGH | 用戶第一輪直接指出 W 波次施工包可能過於龐大，要求評估在 W 之下再規畫 B 批次，讓 Agent 以較輕負擔與 Token 讀取各 B 執行控制小包。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L17-L17 | 「並且以較輕的負擔和TOKEN讀取所需的「PLP_Wn_Bm 」各執行控制小包?」 |
| U1-C02 | FACT | HIGH | 用戶第一輪提出「每個 W 一律進 B 批次，但小波次 2 批、大波次較多批」的彈性主張，理由是要更簡單、低風險，並避免過度治理／過度工程。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L18-L18 | 「若該波次較小較簡單，那就分2批次執行即可，若該波次較大較複雜，那就可以分較多批次，這樣更加簡單&低風險，也可以避免「過度治理、過度工程」化的風險，已經是適當收斂?」 |
| U1-C03 | FACT | HIGH | 用戶第一輪明確界定本次討論的範圍是 PLP 產出與執行規劃，不是升級或重建 SWOF_SQS-THC 內部基礎設施。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L20-L20 | 「注意，本次討論都是在討論PLP產出與執行的規劃，並非在升級「**SWOF_SQS-THC**」內部基礎設施。」 |
| U1-C04 | FACT | HIGH | 用戶第二輪提出總藍圖→PLP 藍圖→PH01～PH04 全階段／全波次→Wave Master→B 的產包鏈，最終把各 W／B 的「可執行定案版」執行控制小包送入本地 Hermes 施工。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L735-L749 | 「最終用戶就用 「**SST-P1**\_PLP-W0-B0 \~**SST-P1**\_PLP-Wn-Bm 可執行定案版」各波次 / 批次的執行控制小包，送入本地HERMES進行施工實作?」 |
| U1-C05 | FACT | HIGH | 用戶第二輪明示不再產出各波次 PLP：波次只以藍圖大框架存在，僅產出各波次的 WM（Wave Master）文檔包，實作施工／檢測／驗收控制內容由各 B 的執行小包填滿。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L749-L749 | 「各波次變成以藍圖大框架存在，僅產出各波次的WM=Wave Master文檔包，實際波次的實作施工/檢測/驗收控制內容已經由各批次的執行小包填滿?」 |
| U1-C06 | FACT | HIGH | 用戶第三輪指出 GENIE 已把 FHS 納入 PH0，且要求「在 Hermes v0.23.1 已具備的功能範圍內，盡量使用 Profiles、Kanban、Delegation、Kanban Swarm 與原生 Runtime」，並詢問 SQS 的微重構升級、藍圖、規劃、技術選型是否相應調整。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1502-L1502 | 「Hermes v0.23.1 已具備的功能範圍內，盡量使用 Profiles、Kanban、Delegation、Kanban Swarm 與原生 Runtime  」，這樣的話，整個**SWOF_SQS-THC的微重構升級和相關藍圖、規劃、技術選型，是否也要對應做調整?**」 |
| U1-C07 | FACT | HIGH | 用戶第四輪要求以 2026-11-01 後最新資料評估，標準是技術社群成熟從業者共識、不自己重複造外部現有可用輪子、整合近 2 個月熱門開源工具／方案／教學，並且不過度工程化。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2510-L2510 | 「再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的工程評估 / 鑑定 / 規劃，並且不過度工程化。」 |
| U1-C08 | FACT | HIGH | MVP 討論第一輪要求把與 SWOF_SQS-THC 相關的全部已規劃產品、技術、能力域產出完整總表；第二輪並明確要求避免 MVP 版過度功能收斂、縮水。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L15-L15<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L488-L488 | 「你必須把與「SWOF_SQS-THC」相關的已規劃全部產品、技術、能力域，產出完整總表。」<br>「你必須避免 MVP版 過度功能收斂、縮水。」 |
| U1-C09 | FACT | HIGH | MVP 討論第二輪要求針對三版「SQS-THC MVP版 → SWOF_SQS-THC MVP版 → SWOF_SQS-THC 完整版」做工程鑑定、評估、規劃與合理劃分。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L482-L482 | 「你必須整合「《SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖》、《SWOF-SQS-THC_微重構升級_討論》」對「SQS-THC MVP版 → SWOF_SQS-THC MVP版 → SWOF_SQS-THC 完整版」以上3版的規劃」 |
| U1-C10 | FACT | HIGH | MVP 討論第三輪要求檢查三版本方案是否縮水過度、延後太多、是否和 FHS 匹配，並點名「低阻力、短開發時間、小工程量、高必要性、高 CP 值」的關鍵項目是否被縮水或延後。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1289-L1289<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1291-L1291 | 「1\)你必須檢查「SWOF_SQS-THC 三版本產品體系、技術與能力域工程鑑定及整合規劃報告」，是否縮水太過度?或是延後太多項目?是否有和目前FHS匹配?」<br>「2\)是否有些對於SWOF_SQS-THC的基礎運作、痛點、需求的關鍵項目，或是「低阻力、開發時間短、工程量小、高必要性、工程/商業/能力CP值高」的項目，被直接縮水或延後掉?」 |
| U1-C11 | FACT | HIGH | MVP 討論第四輪要求最大化運用外界現有輪子／開源／工具／方案／平台／基座／方法論，以全 AI Native E2E 自主執行閉環、無人值守高自動化（僅分析）、單人 OWNER、快速迭代、不過度治理／工程化為前提，並讓 MVP 支援無工程／金融／當沖背景的單人用戶。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1880-L1880<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1881-L1881<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1882-L1882<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1882-L1882<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1882-L1882 | 「1\)有許多功能、基礎設施、項目，並不需要我們自己「設計、製造、寫代碼、接線」，其實可以最大化的運用外界現有輪子/開源/工具/方案/平台/基座/方法論」<br>「並讓AI「自實作、自排錯、自檢測、自研究、自修補、自迭代、自驗收、自交付」的Native E2E 自主執行閉環，我只負責最少的最終/關鍵人工介入和裁決。」<br>「MVP版的能力，必須可以支援進行無工程 / 金融 / 當沖 背景單人用戶」<br>「無人值守高自動化執行(單指分析部分，不包含交易)」<br>「自探索、自設計、自實作、自排錯、自檢測、自研究、自修補、自迭代、自驗收、自交付」 |
| U1-C12 | FACT | HIGH | 用戶對「2 版 MVP」設定「不過度治理、高工程／體感 CP 值、不過度縮水」與「不過度工程化 vs 足夠可用工程化」平衡的前提，並要求包含低工程量、低難度、可用外部現成輪子修改直用、高 CP 值項目。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L3355-L3355<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L3357-L3357 | 「並以「不過度治理、高工程/體感CP值、不過度縮水」+「兼具"不過度工程化"和"足夠可用工程化"的平衡」為前提，進一步提出「SWOF_SQS-THC」的2版MVP方案。」<br>「「SWOF_SQS-THC」的2版MVP方案，必須包含「低工程量、低工程難度、可用外部現有輪子修改直用、高工程/體感/功能CP值」的項目。」 |
| U1-C13 | FACT | HIGH | MVP 討論後段要求確認「SQS-THC MVP」階段是否已盡可能完成不依賴 SWOF 基礎設施即可運作的能力，或另設 SQS-THC 完整版在 HERMES & FHS 上完成；並提醒 XQ／XS 合作部分必須分清。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4142-L4142<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4144-L4144 | 「是否已經在「SQS-THC MVP」階段，盡可能完成不須依賴SWOF基礎設施就可運作/達成的能力/功能、項目?或是要另設「SQS-THC 完整版」階段，在HERMES & FHS 上盡可能完成/實作/檢驗/達成/實跑 不須依賴SWOF基礎設施就可運作/達成的能力/功能、項目?」<br>「注意，有些功能可能是需要和XQ / XS進行合作，你必須分清楚！」 |
| U1-C14 | FACT | HIGH | 前史（11-04 微重構升級討論）用戶要求對 PIPD-LS-PKG 全冊檢查「鏈路、阻斷、內部衝突、治理過重、不適合全自動化、無法 Native E2E、過度工程、不支援唯一單人單機 OWNER/issuer、無法快速迭代、要求接近完整產品發行等級治理/驗收/證據」等問題，並收束為唯一新版 SWOF_SQS-THC_PLP，舊版進封存。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md:L14-L14<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md:L16-L16 | 「你必須對《SWOF_SQS-THC_PIPD-LS-PKG_DOC 全冊》檢查和確認，是否也有其他系統開發遇到的「鏈路、阻斷、內部衝突、治理過重、不適合全自動化執行、無法Native E2E 自主執行閉環、過度工程、不支援全系統為唯一單人單機OWNER / issuer、無法開發快速迭代」<br>「並進一步檢查修補是否對原始資料有遺漏、需求壓平、飄移」 |
| U1-C15 | FACT | HIGH | 前史（11-04）用戶提議先以「SQS-THC_MVP → SWOF_SQS-THC_MVP → SWOF_SQS-THC」開發流程，SQS-THC_MVP 是整合公開 repo（HG-KSEOS、SBL、Fabric、SQS-THC）使其先在 FHS 上跑動的 MVP，且要有通盤基本可用的功能、能力、效果、目標與用戶體驗。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md:L2120-L2120 | 「是否先以「SQS-THC_MVP →  SWOF_SQS-THC_MVP →  SWOF_SQS-THC」的開發流程比較好?SQS-THC_MVP 是整合目前」 |
| U1-C16 | FACT | HIGH | 跨藍圖整合前史（10-13）用戶要求檢查各升級藍圖彼此是否衝突、重疊／重工、過度工程，是否重複自造目前外界／內部現有輪子，及是否治理過重／過度工程化。 | R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md:L21-L21<br>R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md:L607-L607<br>R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md:L1080-L1080 | 「整合以上對「SQS-THC」進行升級的相關藍圖，彼此是否有發生「衝突、重疊/重工、過度工程」?」<br>「整合以上對「SQS-THC」進行升級的相關藍圖，彼此是否有發生「重複"自造/設計"，目前"外界/內部"現有輪子」?」<br>「整合以上對「SQS-THC」進行升級的相關藍圖，彼此是否有發生「治理過重、過度工程化」?」 |
| U1-C17 | FACT | HIGH | 技術選型討論（11-05）用戶要求針對「差異性和不足」評估，而非一看到外部有更新就急著更新四階段藍圖，因為原 PIPD 全冊本來就已大幅使用外部輪子。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L510-L510 | 「你要做的是針對「差異性和不足」之處進行評估、鑑定，而非一看到相關有更新就急著要對《SWOF_SQS-THC_4階段版本_全域整合工程藍圖》更新！」 |
| U1-C18 | FACT | HIGH | 技術選型討論（11-05）用戶要求重評：前輪「刪除自製工作」清單是否刪過多，導致設計原意、功能、需求、目標被壓縮、簡化、壓平，還是刪除量適度剛好。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L1352-L1356 | 「是否對「最高價值的「刪除自製工作」清單」，有刪除過多自製工作的風險，導致設計原意、功能、需求、目標被壓縮、簡化、壓平?或是其實是適度剛好的刪除量?你必須明確逐項檢查和確認。」 |
| U1-C19 | FACT | HIGH | 技術選型討論第三輪用戶指定以 Hermes v0.22.5 為主，逐項評估修改前輪內容與四階段／微重構／MVP 設計；其後 11-15 第三、四輪改以 Hermes v0.23.1 作新設計目標。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L1936-L1936 | 「目前用戶是使用Hermes `v0.22.`5，你必須以此版本為主」 |
| S-C01 | FACT | HIGH | 整合方案自我限定為 AUTHOR_DESIGN_ONLY：status／claim_ceiling 為 AUTHOR_DESIGN_ONLY，原 Reader 接收 NOT_OBSERVED，獨立 checker NOT_RUN，release NOT_GRANTED，金融實盤效果 DENY_WITHOUT_SEPARATE_ORIGINAL_AUTHORIZATION。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L4-L16<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L4-L16<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L4-L16<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L4-L16 | 「status: AUTHOR_DESIGN_ONLY」<br>「original_reader_acceptance: NOT_OBSERVED」<br>「independent_checker: NOT_RUN」<br>「financial_live_effect: DENY_WITHOUT_SEPARATE_ORIGINAL_AUTHORIZATION」 |
| S-C02 | FACT | HIGH | 方案把《討論》四輪用戶需求作需求優先輸入，同時明言討論中的 AI 分析不是獨立 Owner 授權；有衝突的 Requiredness／Owner／ABI／SourceEpoch 須原 Reader 裁決。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L27-L27<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L27-L27 | 「以《SWOF_SQS-THC_PLP_微重構升級_討論》四輪用戶需求（行 9–24、725–760、1494–1508、2495–2512）作本輪需求優先輸入，保留 SQS 金融與原 PIPD／HGK／Checker／Publisher 的原生權威。」<br>「討論檔中的 AI 分析不是獨立 Owner 授權」 |
| S-C03 | FACT | HIGH | 方案最終建議採單一產品主根、四個交付 PH、三個正式候選 Baseline 加一個 Proposed Gate：PH01=SQS-THC_MVP/BL-01、PH02=SQS-THC_STANDALONE_COMPLETE/BL-01S-PROPOSED、PH03=SWOF_SQS-THC_MVP/BL-02、PH04=SWOF_SQS-THC/BL-03；四個 PH 是同一產品 Parent+Delta，而非四套平行系統。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L33-L33<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L33-L33 | 「四個交付 PH、三個正式候選 Baseline 加一個 Proposed Gate**：`PH01=SQS-THC_MVP/BL-01`，`PH02=SQS-THC_STANDALONE_COMPLETE/BL-01S-PROPOSED`，`PH03=SWOF_SQS-THC_MVP/BL-02`，`PH04=SWOF_SQS-THC/BL-03`。」<br>「四個 PH 是同產品 Parent+Delta，而非四套平行系統。」 |
| S-C04 | FACT | HIGH | 方案定義 PH00 Foundation Fit 是交付階段前對 FHS vNEXT 的具名能力消費／Source／Repo／Host 相容性設計視圖，非另一金融產品 Edition；原微重構技術施工 PH-00～PH-06 保留為另一條舊軸，不可重編或自動合併。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L34-L34 | 「新產品交付階段之前建立 SQS 對 FHS vNEXT 的具名能力消費／Source／Repo／Host 相容性設計視圖，非另一個金融產品 Edition；原微重構的技術施工 `PH-00～PH-06` 保留為另一條舊軸，不可重編或自動合併。」 |
| S-C05 | FACT | HIGH | 方案決定不另生成與 WM 重複的無 M W 正文，但 WM 必須承擔完整 Wave FUO、Requirement Coverage、DAG、整合 TQAEP、Receiver 與完成 Gate。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L35-L35 | 「不另生成與 WM 重複的無 M W 正文**，但 WM 必須承擔完整 Wave FUO、Requirement Coverage、DAG、整合 TQAEP、Receiver 與完成 Gate。」 |
| S-C06 | FACT | HIGH | 方案定 B 為 Hermes 主要日常施工消費單位：每 W 必有 B 粒度評估，一般以二批為規劃起點，小型不可分割可一批，中／高風險可三至六批或更多；是否拆 W 優先由 FUO／Effect／Owner／Rollback 判定；B 不重建完整 PIPD，也不自行產生 Permit。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L36-L36 | 「每 W 必有 B 粒度評估；一般以二批為規劃起點，小型不可分割可一批，中／高風險可三至六批或更多；是否拆 W 優先由 FUO／Effect／Owner／Rollback 判定。B 不重建完整 PIPD，也不自行產生 Permit。」 |
| S-C07 | FACT | HIGH | 方案定調 Hermes v0.23.1 Native-first、非 Swarm-first：Direct、Profiles、Delegation、Native Kanban、Kanban Swarm 按 Need／Host／相依性使用；先單 Worker，後有證據的平行 Worker；原 SBL Canonical Writer、HGK Issuer／WorkID、Codex／原 Runner、World Reader、R16 Checker、R18 Publisher 不變。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L37-L37 | 「**Hermes v0.23.1 Native-first，非 Swarm-first**：Direct、Profiles、Delegation、Native Kanban、Kanban Swarm 按 Need／Host／相依性使用；先單 Worker，後有證據的平行 Worker。原 SBL Canonical Writer、HGK Issuer／WorkID、Codex／原 Runner、World Reader、R16 Checker、R18 Publisher 不變。」 |
| S-C08 | FACT | HIGH | 方案要求最大化使用已有金融／技術基座（原 SQS 五 Kernel、18 BASE、FSDT／ICT／SMC／SWN-AQTDT×MS-CEP、Fabric FDA／XQ 及 Shared typed ports），不要再造第二技術底座、Broker SSOT、FDA Router、Issuer、Queue、Scheduler、PIPD Compiler 或 Proof 平台。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L38-L38 | 「原 SQS 五 Kernel、18 BASE、原 FSDT／ICT／SMC／SWN-AQTDT×MS-CEP、Fabric FDA／XQ 及 Shared typed ports；不要再造第二技術底座、Broker SSOT、FDA Router、Issuer、Queue、Scheduler、PIPD Compiler 或 Proof 平台。」 |
| S-C09 | FACT | HIGH | 方案保留全部原身份分母並禁止把分母當安裝數：DOC-00～29、199 七類產品域、39 Capability、94 Artifact、440 技術身份、73 Workflow Route、101 ICT 方法、42 MS-CEP 觀測單元、16 使用者功能、37／43 WP、34 Legacy 均按原 NameSpace／OriginalID／Requiredness／Owner 保留；它們不是需安裝的套件數或服務數。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L39-L39 | 「`DOC-00～29`、199 七類產品域、39 Capability、94 Artifact、440 技術身份、73 Workflow Route、101 ICT 方法、42 MS-CEP 觀測單元、16 使用者功能、37／43 WP、34 Legacy 的分母都按其原 NameSpace／OriginalID／Requiredness／Owner 保留；它們不是需安裝的套件數或服務數。」 |
| S-C10 | FACT | HIGH | 方案 §02.1 把四輪對話的明確工程要求逐條映到落地條款：W 包太大→WM 聚合整波、B 按需讀受影 Source Slice；避免過度治理→每 W 必評估、預設 2、允許 1／3～6／更多；不重造輪子→17 技術區塊 Search-before-build；不升級基建而迷失產品→保持金融 FUO、五 Kernel、18 BASE、雙 E2E。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L110-L121<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L110-L121<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L110-L121 | 「每 W 用 B 細化，避免過度治理」<br>「每 W 必評估，預設 2、允許 1／3～6／更多」<br>「不升級 SQS 基建而迷失產品 \| 保持金融 FUO、五 Kernel、18 BASE、雙 E2E」 |
| S-C11 | FACT | HIGH | 方案保留五個 Kernel（Financial Contract (fsdt)、Temporal (FiveClocks/PIT)、Knowledge/Provenance、Harness (WorkOrder/Receiver)、Capability/Qualification）作邏輯責任而非五套新微服務；五個語義窄腰分別管理 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L156-L156 | 「五個語義窄腰分別管理 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」 |
| S-C12 | FACT | HIGH | 方案把 440 定義為 ECP_TECH43＋NOBJ24＋DCCF62＋GLOBAL_TECH257＋TOOL54 的技術／方法身份（不同 Original Namespace，不是 440 個須部署的套件），Workflow Route 73 與前述 440 正交，合計可見 513 身份，不能與產品 199 相加宣稱平台數。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L190-L190<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L191-L191 | 「為不同 Original Namespace 的技術／方法身份，不是 440 個須部署的套件」<br>「Workflow Route \| SWOF Workflow 73（與前述 440 正交） \| 來源映射合計可見 513 身份，不能與產品 199 再相加宣稱平台數」 |
| S-C13 | FACT | HIGH | 方案推薦 PH00 身份 SST-P0-FOUNDATION-FIT，現行 Product Phases 仍只有 SST-P1..P4；輸入為 FHS vNEXT L0／L1／L2 當期設計文本、SQS 預期 Repo／Host、原 SBL PIPD 等，輸出 FoundationConsumerManifest 等；明確非目標是不複製 FHS L1 50 H1、L2 22 WP／36 Edge 作 SQS 新規範，也不把 PH00 自動解讀為 FHS W0 或 GENIE PH00 已驗收。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L227-L230<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L227-L230 | 「**推薦身份**：`SST-P0-FOUNDATION-FIT`；現行 Product Phases 仍只有 `SST-P1..P4`。」<br>「**明確非目標**：不複製 FHS L1 50 H1、L2 22 WP／36 Edge 作 SQS 新規範；不把 PH00 自動解讀為 FHS W0 或 GENIE PH00 已驗收。」 |
| S-C14 | FACT | HIGH | 方案以 F0 DESIGN／F1 BINDING／F2 NATIVE_SLICE／F3 EXTENDED／RELEASE 分級描述 FHS 能力成熟度與所需真證據，並規定阻斷策略只阻斷需要該級證據的受影 B／Effect；READ 和獨立 DRAFT 不應因 FHS 高風險 OPS／Release 仍 HOLD 而全域停工。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L234-L239<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L241-L241 | 「\| F0｜DESIGN \| FHS 規格和可核對 Source／原 Consumer 意圖 \| SQS 上位設計、唯讀 Source 分析、規格差額 \| FHS W0 文檔完成 ≠ 原 Native 準許 \|」<br>「只阻斷需要該級證據的受影 B／Effect。`READ` 和獨立 `DRAFT` 不應因 FHS 高風險 OPS／Release 仍 HOLD 而全域停工。」 |
| S-C15 | FACT | HIGH | 方案承接 FHS 五個原 Typed Seam：S1 Source／Intent／Profile→PI、S2 PI→PD／ECP／TQAEP、S3 PLAN／Policy→HGK Admission、S4 HGK Work→Hermes／Codex→World、S5 Raw／Oracle→Checker／Publisher；並限定 S1～S5 只使用 FHS vNEXT L0 §04.2 唯一上位定義，GENIE／舊 L1 同號 FLOW 不得改寫原 Seam 名稱；Hermes TaskID 不等 HGK WorkID／OperationID。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L247-L253<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L253-L253 | 「Hermes TaskID／Worker 對應 WorkID，真 Worktree／WorldRaw \| Hermes Task 不等 HGK WorkID／OperationID」<br>「S1～S5 只使用 FHS vNEXT L0 §04.2 的唯一上位定義；GENIE／舊 L1 若出現同號另一 FLOW，不能改寫原 Seam 名稱。」 |
| S-C16 | FACT | HIGH | 方案總選型演算法順序為：既有原 Owner／現有 BASE → Hermes v0.23.1 實際合格原生能力 → 已准入現役 OSS／工具 → 最薄 Adapter／Skill → 一個具 Fit/Gap 新 Package → 具名實測收益才新增 Service；並明示原 ECP／DOC-17 的 TECH 若為 HARD／REQUIRED，不可因「不預設安裝」自行降級。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L284-L284<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L285-L285 | 「**優先順序**：`既有原 Owner／現有 BASE → Hermes v0.23.1 實際合格原生能力 → 已准入的現役 OSS／工具 → 最薄 Adapter／Skill → 一個具有 Fit/Gap 的新 Package → 具名實測收益才新增 Service`。」<br>「**重要限制**：當原 ECP／DOC-17 的 TECH 為 HARD／REQUIRED，不可以因本方案「不預設安裝」便自行降級；應列相容性、適用時機與受影 Owner 裁決。」 |
| S-C17 | FACT | HIGH | 方案 17 技術區塊逐塊決策：T01 Native Agent Host 採 Hermes v0.23.1 Design Pin（Windows 真 Installed／Loaded／Prompt Delivered 未驗前不稱合格）；T03 Spec/PI/PD 以原 SBL PIPD 為主、OpenSpec 作候選；T10 Knowledge 用原 SWNDF／FTS5／BM25；T15 Finance/Risk 用原 R02／R09／R00／R13；T17 單機 Modular Monolith 優先，無負載證據不擴 K8s／Redis，新套件需 R17 Admission。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L291-L291<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L293-L293<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L300-L300<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L305-L305<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L307-L307 | 「\| T01 Native Agent Host \| **Hermes v0.23.1 Design Pin** \| Gateway／Session／Profiles／Direct／Delegation／Kanban／Swarm 按需 \| Windows 真 Installed／Loaded／Prompt Delivered；失效退可用的 Direct／LastGood；不能假稱已合格 \|」<br>「\| T03 Spec／PI／PD \| 原 SBL PIPD；OpenSpec 作候選 \|」<br>「\| T10 Knowledge／Retrieval \| 原 SWNDF／FTS5／BM25 \|」<br>「\| T15 Finance／Risk \| R02／R09／R00／R13 原金融 Writer \|」<br>「\| T17 Supply／Scale \| Git、依賴 Lock、SBOM／License；按 Need 安全掃描 \| 單機 Modular Monolith 優先，無負載證據不擴 K8s／Redis \| 新套件需 R17 Admission，熱門度不是業務符合證據 \|」 |
| S-C18 | FACT | HIGH | 方案對近期開源方案建議：Hermes Agent v0.23.1 作主要 Runtime 設計 Pin、OpenSpec 2.0.0 作方法／Brownfield Delta 候選、gstack 1.99.2.0 只作 FHS Pin QA 方法候選（不能代替 Protected Checker）、Superpowers 7.x 僅最小 Skill 子集、Spec Kit 1.4 只借具名 SDD 方法、GSD／多 AgentOS／LangGraph／AutoGen／CrewAI 不預設新增 Runtime、Redis／Kafka／RabbitMQ／Kubernetes 不列初始基座。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L326-L332<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L326-L332<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L326-L332 | 「\| Hermes Agent v0.23.1 \| 主要 Runtime 設計 Pin \|」<br>「\| GSD／多 AgentOS／LangGraph／AutoGen／CrewAI \| 不預設新增 Runtime \| Hermes 已有原生協作；沒有具名能力缺口與淨收益 \|」<br>「\| Redis／Kafka／RabbitMQ／Kubernetes \| 不列為初始基座 \| 單人單機＋既有 Native 不能用熱門度證明新服務必要 \|」 |
| S-C19 | FACT | HIGH | 方案 B 分割規則：每 W 必有 Batch 粒度評估與 Registry；一般小型預設兩個具實質交接的 B，真正不可分割且可完整回讀者允許一個；依成果／Owner／WriteSet／Effect／Permission／Repo／Oracle／Rollback／Context 拆分，中型 3～4、複雜 5～6 是初始建議而非正式 Schema 上限；超過六先檢查 W 是否含兩個 FUO；StableID 不重編（已發行 B001 不因插入新批改為 B002）。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L401-L406<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L406-L406 | 「依 `單一成果／Owner／WriteSet／Effect／Permission／Repo／Oracle／Rollback／Context` 拆分；中型 3～4、複雜 5～6 是初始規劃建議，**不是正式 Schema 上限**。」<br>「**StableID 不重編**：已發行 `B001` 的身份不因後續插入新批次而改成 `B002`；新增身份並更新依賴映射。」 |
| S-C20 | FACT | HIGH | 方案第 7 章的四個 PH 的 W／B 施工藍圖是 PROPOSED_WAVE_DAG：W 編號、B 數量、路徑與順序不得宣稱是原 Domain Owner 核定的正式新 W 或既有 WorkOrder；實際 W 數量、先後與真 WorkOrder 要在原 Requirement／Owner／Repo／Effect DAG 及實測 ReadySet 後確定，不得把本節 W 編號硬套原 SQS_UPGRADE:W0..W6。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L421-L421<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L476-L476 | 「**重要閱讀說明**：以下是本方案為求可施工而提供的 **`PROPOSED_WAVE_DAG`**；W 編號、B 數量、路徑與順序均不得被宣稱是已獲原 Domain Owner 核定的正式新 W 或已存在原 WorkOrder。」<br>「**候選波次是工程可行的分組提案**；實際 W 數量、先後關係及每批的真 WorkOrder 要在原 Requirement／Owner／Repo／Effect DAG 及實測 ReadySet 後確定。」 |
| S-C21 | FACT | HIGH | 方案 PH01 最小合格出口：一條真金融 Rights／PIT／R09／Paper／Report＋一條真受權 Repo／Test／Readback，兩者均有適用負例及原授權獨立驗收；FIN_ORDER 不屬於 MVP 默認效果。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L443-L443 | 「**P1 最小合格出口**：一條真金融 Rights／PIT／R09／Paper／Report＋一條真受權 Repo／Test／Readback、兩者均有適用負例及原受權獨立驗收；FIN_ORDER 不屬於 MVP 默認效果。」 |
| S-C22 | FACT | HIGH | 方案列三個跨階段不可分割 Gate：權威 Gate（同 Source／OriginalID／Requiredness／Owner 對原 Reader 接收，不能以 PLP 或 AI 文字降級）、金融 Gate（風控／資料權利／PIT／R09／R00／R13 按原 Applicability 驗證）、技術及 UX Gate（Host／Build／Session／ACL 未合格時須標準確降級，如 REPLAY_ONLY、CORE_OFFLINE_ONLY、UX_NOT_QUALIFIED，不能用同一個 PASS 模糊表示）。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L480-L482 | 「- **技術及 UX Gate**：若某 Phase 承諾原生 Desktop／XQ 能力，Host／Build／Session／ACL 未合格時必須標準確的降級，例如 `REPLAY_ONLY`、`CORE_OFFLINE_ONLY`、`UX_NOT_QUALIFIED`，不能用同一個 `PASS` 模糊表示。」 |
| S-C23 | FACT | HIGH | 方案 Batch Context／Token 預算：Agent 只先讀 B Main Card + WM Contract Slice + 適用的原 Requirement／ECP／Case + 真 Repo／Host slice，缺必要 NEG／Permission 時才精確取回原文，而不是全 30 DOC 作每次 Prompt；B 控制卡 2k～4k Tokens 為非強制初始目標，絕不能因字數上限而截斷 Rights、R09、Permission、原 TQAEP、Rollback 或跨批不變式；量測單次也要量總 Tokens、工具重試與 Reviewer 整合成本。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L635-L635<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L637-L637 | 「建議 Agent 僅先讀 `B Main Card + WM Contract Slice + applicable Original Requirement／ECP／Case + real Repo／Host slice`；遇缺必要 NEG／Permission 時再精確取回原文，而不是全 30 DOC 作每次 Prompt。」<br>「可將 B 控制卡 **2k～4k Tokens** 作*非強制的初始撰寫目標*，但絕不能因字數上限而截斷 Rights、R09、Permission、原 TQAEP、Rollback 或跨批不變式。」 |
| S-C24 | FACT | HIGH | 方案第 11 章明示「整合／遷移／回退方案（文件微重構，不是基建重建）」：最小變更面只動四份主文件的受影條款、DOC-16／17 Version Matrix 差額、PH00／FHS Consumer Manifest 與產包 Sidecars；不修改 PIPD Canonical；不另造大量 Evidence.db／Scheduler.db／GlobalAgentState.db，狀態用原 Hermes／HGK／原 Evidence Store，PLP 只保存引用。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L752-L752<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L794-L794 | 「## 11｜整合／遷移／回退方案（文件微重構，不是基建重建）」<br>「**不建議**另造大量 `Evidence.db`、`Scheduler.db`、`GlobalAgentState.db`；需狀態時使用原 Hermes／HGK／原 Evidence Store，PLP 只保存引用。」 |
| S-C25 | FACT | HIGH | 方案 §12.3 減負量測契約：同一 FUO、相同 Dataset／Repo／Host、相同適用 POS／NEG／Effect 預算比較原完整 W 消費、WM＋B 消費、單 Worker／Kanban／Swarm，量測單次 Input Tokens、總 Tokens、重讀字節、Task／Tool 呼叫、首次成功率、NEG 漏檢率、未授權越界嘗試、Recovery 成本、原 Checker 返工、W Integration defects、可重開 FUO、維護負擔；若總成本或缺陷增加應降低分批／Swarm 複雜度；先做低風險可逆 Pilot，不預言最佳批數或節省百分比。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L847-L847 | 「**若總成本或缺陷增加，應降低分批／Swarm 複雜度；先做低風險可逆 Pilot，不預言最佳批數或節省百分比。**」 |
| S-C26 | FACT | HIGH | 四主文修訂條款 4STAGE-R3-01 確認 SWOF_SQS-THC 維持同一 Product Root、BL-01／BL-02／BL-03 三個正式候選 Baseline 的原有效身份；S2 BL-01S-PROPOSED 仍屬待 Original Domain Owner 裁決的 Standalone Complete Phase Gate；PLP 產品交付 Phase 訂為 PH01～PH04，前置 PH00 不產生第四／第五正式產品版號。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L861-L861<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L861-L861 | 「S2 `BL-01S-PROPOSED` 仍屬待 Original Domain Owner 裁決的 Standalone Complete Phase Gate。」<br>「PLP 產品交付 Phase 訂為 `PH01 SQS-THC_MVP`、`PH02 SQS-THC Standalone`、`PH03 SWOF_SQS-THC_MVP`、`PH04 SWOF_SQS-THC Full`，前置 `PH00 Foundation Fit` 是 FHS 能力的 Source／Repo／Host 適用接線，不產生第四／第五正式產品版號。」 |
| S-C27 | FACT | HIGH | TECH-R3-01 把 Hermes Agent v0.23.1 設為本輪設計目標，其 Native Session／Gateway／Profiles／Direct／Delegation／Kanban／Kanban Swarm 優先於任何新自建 Agent Orchestrator；版本適配保留 desired、selected、installed、loaded、invoked、function_verified、actual_served、rollback_lastgood 八個不同欄位；真 Host 不符 Pin 時保留 HOST_NOT_OBSERVED，不把 GitHub Release Note 當當期 Windows 驗收。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L903-L903<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L903-L903 | 「本輪設計目標採 Hermes Agent `v0.23.1`，其 Native Session／Gateway／Profiles／Direct／Delegation／Kanban／Kanban Swarm 優先於任何新自建 Agent Orchestrator。」<br>「不把 GitHub Release Note 當當期 Windows 驗收。」 |
| S-C28 | FACT | HIGH | MR-R3-01 規定 PLP 分層唯一主寫：WnM 是唯一完整 W 聚合主包，保存 FUO、Requirement Coverage、DAG、W-only Oracle、TQAEP、ECP Applicability 與 Receiver；不另寫重複無 M W 全文；B 是 Hermes 主要日常施工消費者，只讀最小充分原契約，並依法回傳 W 覆蓋和證據。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L925-L925 | 「WnM 是唯一完整 W 聚合主包，保存 FUO、Requirement Coverage、DAG、W-only Oracle、TQAEP、ECP Applicability 與 Receiver；不另寫重複無 M W 全文。」 |
| S-C29 | FACT | HIGH | 方案列 18 項 Open CR（SST-CR-01..18，含 BL-01S 身份、PH 與舊技術 PH Crosswalk、WM 是否被 Reader 接收、B Sidecar Schema、FHS PH00 能力資格、Hermes Windows Host、advanced-delegation、Kanban／Swarm 驗證、Codex 對真 Repo、R16／R18 何時出具、ICT 34/35、DOC-17 HARD 衝突、Legacy 時點、WP Crosswalk、新手 UX、XQ/XS 七槽、Shared ON/OFF、Live 分離），且不取代原 DOC-29 50 個 Decision Dispositions、不擅自關閉 40 Findings／MR-01..12／附錄 OPEN 項，各 CR 可分別解除，不製造全域大 HOLD。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L991-L991<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1010-L1010 | 「\| SST-CR-01 \| BL-01S 是新正式 Baseline 還是 Proposed Phase Gate？ \| 原 Product Domain Owner，正式版本／Reader \| `BL-01S-PROPOSED` \|」<br>「**此 CR 表是新增方案候選，不取代原 DOC-29 50 個 Decision Dispositions，也不擅自關閉原四階段 40 Findings、微重構 MR-01..12、來源附錄的全部 OPEN 項。**」 |
| S-C30 | FACT | HIGH | 方案最終裁決定義架構定案候選：每個 B 是 Agent 主要施工 Context；Wave Master 保有完整 FUO、DAG、跨批 ECP/TQAEP 及整合 Gate；每 W 必評估 B，預設二批但允許一批或更多；不重建第二金融 Kernel、AgentOS、Scheduler、Issuer、FDA Router、Canonical Writer 或交易真相；AUTHOR_DESIGN_ONLY 方案可供原 Receiver 審查，真施工須原生資格，FIN_ORDER=DENY；最終證據狀態設計提案／作者設計／原 Reader 待接收／Host 待驗／Native 未跑／獨立未跑／Release 未准。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1102-L1102<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1104-L1104<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1108-L1108 | 「每個 B 是 Agent 主要施工 Context；Wave Master 保有完整 FUO、DAG、跨批 ECP/TQAEP 及整合 Gate；每 W 必評估 B，預設二批但允許一批或更多。不重建第二金融 Kernel、AgentOS、Scheduler、Issuer、FDA Router、Canonical Writer 或交易真相。」<br>「`AUTHOR_DESIGN_ONLY` 的方案可供原 Receiver 進行設計審查；真正可施工須 Source／Repo／Host／Permission／WorkOrder／Effect／WorldRaw 適用的原生資格；原獨立驗證與發布另行裁決。`FIN_ORDER=DENY` 直到有原金融完整授權。」<br>「**本文件最終證據狀態**：`DESIGN_PROPOSED / AUTHOR_DESIGN_ONLY / ORIGINAL_READER_PENDING / HOST_PENDING / NATIVE_NOT_RUN / INDEPENDENT_NOT_RUN / RELEASE_NOT_GRANTED`。」 |
| D-C01 | FACT | HIGH | W/B 首輪 AI 鑑定支持把 B 批次納入每 W 施工規劃與 Agent 消費路徑，但把「每 W 至少兩個 B」改為「每 W 必須經過 B 粒度評估，預設兩批，允許一批或多批」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L118-L118 | 「**我支持將 B 批次正式納入每個 W 波次的施工規劃與 Agent 消費路徑，但建議將「每個 W 至少拆成兩個 B」改為「每個 W 必須經過 B 粒度評估，預設兩批，允許一批或多批」。**」 |
| D-C02 | FACT | HIGH | W/B 首輪 AI 指來源沒有足以量化判定每個實際 PLP_Wn 已過大的 Agent Token 實測紀錄，不能直接把「文件內容豐富」等同於「每個 W 已實測超出模型容量」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L235-L235<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L237-L237 | 「目前來源沒有足以量化判定每個實際 `PLP_Wn` 已過大的 Agent Token 實測紀錄」<br>「因此，不能直接將「文件內容豐富」等同於「每個 W 已經實測超出模型容量」。」 |
| D-C03 | FACT | HIGH | W/B 首輪 AI 主張 B 分包最主要價值不是把 W 規格壓短，而是把長期完整的工程規格與短期工作記憶分離；只載入當前 B 與必要 Source Slice。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L244-L244<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L230-L230 | 「採用 B 分包的最主要價值，並不是強制將 W 的完整規格壓短，而是**把長期完整的工程規格與短期工作記憶分離**。」<br>「\| Context 超載 \| 不相關規範佔據可用上下文 \| 只載入當前 B 與必要的 Source Slice \|」 |
| D-C04 | FACT | HIGH | W/B 首輪 AI 在三個方案中建議採用方案 C「每 W 必評估 B，預設兩批、動態增減」，不建議只保留 W，也不建議所有 W 固定兩批。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L252-L252 | 「\| C：每 W 必評估 B，預設兩批、動態增減 \| 保持標準入口，同時控制實際負擔 \| 需要明確的 B 切分判準 \| **建議採用** \|」 |
| D-C05 | FACT | HIGH | W/B 首輪 AI 明示「超過 6 批」是重新檢視 W 邊界的提示而非禁止；若七批共享同一明確成果且分開驗收有必要可保留；若其實是兩個不同可交付成果則應分成兩個 W。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L294-L294 | 「最後一列不是禁止超過六批，而是設定一個**重新審視 W 邊界的提示**。若七個批次仍共享同一明確成果，且分開驗收有必要，可以保留；若其實是兩個不同可交付成果，應分成兩個 W。」 |
| D-C06 | FACT | HIGH | W/B 首輪 AI 定義 B 的最小單位是可界定、可檢查、可恢復的施工責任，不是固定頁數、檔案大小或模型的一次回答。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L302-L302 | 「**B 的最小單位是可界定、可檢查、可恢復的施工責任，不是固定頁數、檔案大小或模型的一次回答。**」 |
| D-C07 | FACT | HIGH | W/B 首輪 AI 明示 B 是 PLP 的工作消費單位，不是新建的 Execution Authority；原 SBL PIPD Writer、原 HGK Issuer／Receiver、Hermes／Codex、原 Independent Checker、原 Publisher／產品 Owner 各自保留。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L583-L583 | 「這代表 B 是 PLP 的工作消費單位，**不是新建的 Execution Authority**。」 |
| D-C08 | FACT | HIGH | W/B 首輪 AI 明示不要創造空的 B-002 來滿足形式上的「最少兩批」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L617-L617 | 「如果 W 本身只有一次極小、可安全回讀的原子操作，則直接建立 B-001 即可。不要創造一個空的 B-002 來滿足形式上的「最少兩批」。」 |
| D-C09 | FACT | HIGH | W/B 首輪 AI 最終收斂建議「W 必評估 B、B 預設兩批、數量彈性、允許單批、過大則重審 W；W 完整，B 輕量，原始權威與正式驗收不變」，並稱比強制所有 W 一律兩批更符合用戶要的低 Token 負擔、低失敗半徑、最大化重用與避免過度治理／工程。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L719-L719<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L721-L721 | 「**「W 必評估 B、B 預設兩批、數量彈性、允許單批、過大則重審 W；W 完整，B 輕量，原始權威與正式驗收不變。」**」<br>「這比強制所有 W 一律兩批，更符合您要求的**低 Token 負擔、低失敗半徑、最大化重用與避免過度治理／過度工程**」 |
| D-C10 | FACT | HIGH | 第三輪 AI 明示可以把調整納入同一次 PLP 設計修訂，但不應因此啟動全面 SWOF_SQS-THC 基建重構；建議以 FHS vNEXT 作共用工程能力的上游接收來源、Hermes v0.23.1 作受限 Agent Runtime 設計基準，保留原產品／金融／資料／風控／交易權威，並讓 WM／B 小包直接消費原生功能。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1781-L1781<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1785-L1785 | 「**需要對應調整，而且建議將其納入同一次 PLP 設計修訂；但不應因此啟動一次全面性的 SWOF\_SQS-THC 基建重構。**」<br>「**以 FHS vNEXT 作為共用工程能力的上游接收來源，以 Hermes v0.23.1 作為受限 Agent Runtime 設計基準，保留 SWOF\_SQS-THC 原有的產品、金融、資料、風控與交易權威，並讓 PLP 的 Wave Master／Batch 小包直接消費已具備的原生功能。**」 |
| D-C11 | FACT | HIGH | 第三輪 AI 建議增加 PH00 Foundation Readiness 規劃視圖但優先重用既有 PH-00 Source／Repo／Crosswalk 前置群組；身份 SST-P0／PH00-FOUNDATION-FIT；PH00 不是新產品版本也不改四個產品交付階段；舊 PH-01～PH-06 是技術工作群組須用版本化 Crosswalk 保存。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1866-L1866<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1874-L1874<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1886-L1886 | 「**建議增加明確的 `PH00 Foundation Readiness` 規劃視圖，但優先重用微重構藍圖已有的 `PH-00` Source／Repo／Crosswalk 前置群組，而不是再建立另一個同名階段。**」<br>「PH00 不是新的 SQS 產品版本，也不改變既有四個產品交付階段。」<br>「此外，舊微重構藍圖的 PH-01～PH-06 是**技術工作群組**，新 PH01～PH04 是**產品交付階段**。必須使用版本化 Crosswalk 保存兩種身份，不能以新名稱覆寫舊 WorkPackage。」 |
| D-C12 | FACT | HIGH | 第三輪 AI 指 FHS 成熟度不可一律當 SQS 的全域硬前置（F0 Design／F1 Binding／F2 Native Slice／F3 Extended/Release 消費模型）；PH01 的資料權利、方法研究、離線 Replay、合法 Paper 不應因 FHS W2 尚無某個 DEV Write 收據而全數停止，但需修改 Repo 的批次必須取得真 Repo／權限證據。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1901-L1901 | 「例如，PH01 的資料權利整理、金融方法研究、離線 Replay 設計與合法 Paper 驗證，不應因 FHS W2 尚無某個 DEV Write 收據而全數停止；但需要實際修改 Repo 的批次，必須取得對應的真實 Repo 與權限證據。」 |
| D-C13 | FACT | HIGH | 第三輪 AI 明示兩者不應被相同的全域 FHS_READY=true 布林值代表；S4 需特別處理：Hermes TaskID 只能參照原 HGK WorkID 不能取代 WorkID；PLP BatchID、HGK WorkID、Hermes TaskID、OperationID 四種身份互不混淆，未確認效果不能因 Task 恢復而產生新 OperationID 盲重放。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2019-L2019<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2033-L2033<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2044-L2044 | 「兩者不應被相同的全域 `FHS_READY=true` 布林值代表。」<br>「需特別處理 S4：**Hermes TaskID 只能參照原 HGK WorkID，不能取代 WorkID。**」<br>「Batch 可以重新排程、Hermes Task 可以恢復或重建，但對於尚未確認結果的同一世界效果，不能因此創造新的 OperationID 盲目重放。」 |
| D-C14 | FACT | HIGH | 第四輪 AI 列出 ADR-01～ADR-09 未決事項（Foundation、Product Baseline、Hermes Pin、Runtime Modes、Advanced Delegation、WM／B、FHS ABI、Toolchain、Native/Checker），並明示不應混為單一 PROJECT_BLOCKED；例如 Hermes 高權限 Worker 未取得 ACL 證據只阻斷該受保護操作，不應禁止合法 SQS 金融資料閱讀、方法設計或隔離規格編寫。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2443-L2443<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2445-L2445 | 「這些未決事項不應混為單一 `PROJECT_BLOCKED`。」<br>「例如，Hermes 高權限 Worker 尚未取得正式 ACL 證據，只應阻斷該 Worker 所需的受保護操作，不應因此禁止合法的 SQS 金融資料閱讀、方法設計或隔離規格編寫。」 |
| D-C15 | FACT | HIGH | 第四輪 AI 決策表：Swarm 作所有 W／B 預設執行方式「不採用」、Kanban 作符合 Need 持久工程 Task 容器「採用」、SQS 四階段產品主線「維持不變」、SQS 五 Kernel／18 BASE 與金融風控「維持不變」、Codex／PIPD／HGK 原權威「維持不變」、全面重新建置 SWOF_SQS-THC 基礎設施「不採用」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L3237-L3237<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L3236-L3236<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L3241-L3241<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L3244-L3244 | 「\| Swarm 作為所有 W／B 的預設執行方式 \| **不採用** \|」<br>「\| Kanban 作為符合 Need 的持久工程 Task 容器 \| **採用** \|」<br>「\| SQS 四階段產品主線 \| **維持不變** \|」<br>「\| SQS 五 Kernel／18 BASE 與金融風控 \| **維持不變** \|」 |
| D-C16 | FACT | HIGH | 第四輪 AI 過度工程拒收規則：不以熱門 Skill 覆蓋原 PIPD／ECP；不把 Hermes+OpenSpec+Spec Kit+Superpowers+gstack+GSD 組合每次施工必經的固定七層方法流水線；應按 Need 選最短合法路徑並保留具名 NoFit／回退，而不是讓工具數量成為工程成果。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L3217-L3217<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L3219-L3219 | 「也不建議把 `Hermes + OpenSpec + Spec Kit + Superpowers + gstack + GSD` 組合成每次施工都必經的固定七層方法流水線。」<br>「**應按 Need 選擇最短合法路徑，並保留具名 NoFit／回退，而不是讓工具數量成為工程成果。**」 |
| D-C17 | FACT | HIGH | MVP 討論 AI 建議保留兩個正式 MVP 但增加 SQS Standalone Completion Gate：MVP 1 已須獨立完成核心 AI 工程與金融研究（不等待 SWOF），Gate 補齊免 SWOF 的 SQS 專有能力，MVP 2 只增加真正需 SWOF 的共享能力，完整版承擔正式適用營運／維運／發行；Gate 可作獨立交付版本但不必立即創造第四產品 Root，是否命名 SQS-THC_Full 取決於獨立維護、發行與驗收的產品承諾。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4251-L4251<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4271-L4271 | 「我建議保留兩個正式 MVP，但明確增加一個 **SQS Standalone Completion Gate（獨立完備驗收關口）**：」<br>「這個 Gate 可以成為獨立交付版本，但**不必立即創造第四個產品 Root、第二個金融架構或一套新規格正典**。是否正式命名為 `SQS-THC_Full`，取決於是否需要獨立維護、發行與驗收的產品承諾。」 |
| D-C18 | FACT | HIGH | MVP 討論 AI 明示 42 個 MS-CEP 槽位是研究規格分母、不是 42 個服務也不是 42 項已驗收結果；並指 SQS Standalone Completion Gate 目前應是工程目標而非已達成成熟度主張（引 SQS STATUS_VECTOR runtime NOT_RUN、SWOF README W0 且 W1–W5 未派發、Fabric FHS NAVIGATION_ONLY/effect_permission=NONE、SBL U04 遷移、Fabric FDA 特定歷史驗收）。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4344-L4344<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4805-L4805 | 「**42 個槽位是研究規格分母，不是 42 個需要獨立部署的服務，也不是 42 項已驗收研究結果。**」<br>「所以 **SQS Standalone Completion Gate 目前應是工程目標，而非已達成的成熟度主張**。」 |
| D-C19 | FACT | HIGH | 技術選型討論 AI 指目前最值得改變的不是 SQS-THC 金融核心架構，而是減少原本打算自建的 AI 工程外殼、插件管理、桌面介面、排程、CI 輔助工作流與工具安裝維護；原 PIPD-LS-PKG 已具備相當完整的 Reuse-first 設計（DOC-17、25–28 已處理既有輪子、OpenSpec、Spec Kit、Superpowers、gstack、Hermes、Codex 等），不能把既有選型再次列為新發現。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L600-L600<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L602-L602 | 「**目前最值得改變的不是 SQS-THC 的金融核心架構，而是減少原本打算自行建造的 AI 工程外殼、插件管理、桌面介面、排程、CI 輔助工作流與工具安裝維護。**」<br>「已經具備相當完整的 Reuse-first 設計」 |
| D-C20 | FACT | HIGH | 技術選型討論 AI 強調原 ECP 的 HARD 集合（Python、Pydantic、pytest、Hypothesis、Parquet、DuckDB、MLflow、Qlib、OpenTelemetry、GitHub Actions 及供應鏈要求）不能由報告擅自改寫 Requiredness，即使可用既有功能達成相同需求。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L711-L711 | 「原 ECP 的 HARD 集合明列 Python、Pydantic、pytest、Hypothesis、Parquet、DuckDB、MLflow、Qlib、OpenTelemetry、GitHub Actions 及多項供應鏈要求。即使可以利用既有功能達成相同需求，也不能由本報告擅自改寫 Requiredness。」 |
| D-C21 | FACT | HIGH | 技術選型討論 AI 結論：若以 2026-11-05 最新 R2 藍圖作基準，現階段沒有足夠理由再做一次全域架構重設；最合理是補一份技術准入差額與施工策略，只有經驗證的架構缺口才提出原位 CR。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L713-L713 | 「**因此，若以 2026 年 11 月 5 日最新 R2 藍圖作基準，現階段沒有足夠理由再做一次全域架構重設。**」 |
| D-C22 | FACT | HIGH | 4 階段藍圖 §0 宣示原產品三個正式候選 BL 為 BL-01 SQS-THC_MVP、BL-02 SWOF_SQS-THC_MVP、BL-03 SWOF_SQS-THC；S2 SQS-THC_STANDALONE_COMPLETE 只能作 BL-01S PROPOSED 附加 Profile／發行關口，未經原 Owner 決定不得改寫正式 BL、README 或交易授權。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L13-L13 | 「**原產品三個正式候選 BL**：`BL-01 SQS-THC_MVP`、`BL-02 SWOF_SQS-THC_MVP`、`BL-03 SWOF_SQS-THC`。本次四階段的 `S2 SQS-THC_STANDALONE_COMPLETE` 只能作 `BL-01S PROPOSED` 附加 Profile／發行關口，未經原 Owner 決定不得改寫正式 BL、README 或交易授權。」 |
| D-C23 | FACT | HIGH | 4 階段藍圖 §0 明示同一金融 Product Root、Parent+Delta：S1 金融研究與 Paper 有用閉環；S2 SQS 獨立適用能力完備（Offline Core／XQ Qualified／Overall 三 Gate）；S3 具 SWOF Shared ABI 的可量測增益；S4 核准之全部產品、金融與營運適用範圍；完整不等於無人值守交易，也不等於安裝 440 種工具；§2 再明「S2 若 Owner 尚未裁決，只是一個內部 Phase Gate 而非新正式版別」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L14-L14<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L43-L43 | 「**同一金融 Product Root、Parent+Delta**：S1=金融研究與 Paper 有用閉環；S2=SQS 獨立適用能力完備（分 Offline Core / XQ Qualified / Overall 三個 Gate）；S3=具 SWOF Shared ABI 的可量測增益；S4=核准之全部產品、金融與營運適用範圍。完整不等於無人值守交易，也不等於安裝 440 種工具。」<br>「S2 若 Owner 尚未裁決，只是一個內部 Phase Gate 而非新正式版別。」 |
| D-C24 | FACT | HIGH | 4 階段藍圖 §3 列五 Kernel（Financial Contract(fsdt)、Temporal(FiveClocks/PIT)、Knowledge/Provenance、Harness(WorkOrder/receiver)、Capability(qualification)）與五窄腰（Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation）；Kernel ≠ 窄腰一對一，並非五個微服務。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63-L63 | 「**五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。Kernel ≠ 窄腰一對一，並非五個微服務。」 |
| D-C25 | FACT | HIGH | 技術選型藍圖（2026-11-06 r2）指定主 Host 為 Hermes v0.22.5（不是 v0.22.6/0.22.7；本機實際 Host 尚未取得）；一句話核心結論為以原 SQS 五 Kernel／18 BASE 為主真相，Hermes v0.22.5 與 Codex 承接通用 UI/Agent/編碼工作，逐項承接原四階段 440 筆工具與 DOC17 513 筆准入，不重造第二 Writer/Queue/Scheduler/FDA，也不刪金融、工具硬性義務、使用者 UX 或獨立驗收。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L7-L7<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L11-L11 | 「> **主 Host 指定**：Hermes **v0.22.5**（不是 v0.22.6/0.22.7；本機實際 Host 尚未取得）」<br>「以原 SQS 五 Kernel／18 BASE 為主真相，Hermes v0.22.5 與 Codex 承接通用 UI/Agent/編碼工作，逐項承接原四階段440筆工具與 DOC17 513 筆准入；不重造第二 Writer/Queue/Scheduler/FDA，也不刪金融、工具硬性義務、使用者 UX 或獨立驗收。」 |
| D-C26 | FACT | HIGH | 技術選型藍圖 §0 的權威法位分層：NORMATIVE 為用戶明文要求＋原金融 ECP/R09/R00/R13、PIPD DOC-00..29 的要求 ID／原 Writer／Requiredness、四階段藍圖與微重構可追溯原意；SUPPORT 為前輪 AI 報告、討論中的 AI 判斷、2026 Web 官方社群，只作版本或方案佐證；AUTHOR PROPOSAL 為本檔修補計畫、接線、Gates 不能更改正式原主權。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L16-L16 | 「**NORMATIVE（待原 Owner 確認有效作用域）**：用戶明文要求＋原金融 ECP/R09/R00/R13、SWOF_SQS-THC PIPD DOC-00..29 的要求 ID／原 Writer／Requiredness、四階段藍圖與微重構的可追溯原意。**SUPPORT**：前輪 AI 報告、相關討論中的 AI 判斷、2026 Web 官方/社群，只作版本或方案佐證。」 |
| D-C27 | FACT | HIGH | 技術選型藍圖 §1.1 明列「17 技術區塊」；§1 明示 Search-before-build 是每 WorkOrder 的強制前置檢查，不能因 440 個源 ID 或 DOC17 的 513 行就部署 513 個套件，新增 Wheel 前先回讀現有 BASE RepoPath、Owner、原 ABI、Licence、Version/Python、成本與 Provider-off 退出，再由原 R17 裁決。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L54-L54<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52-L52 | 「### 1.1 17 技術區塊的原輪子／更新／禁止重工（實體化，而非工具名錄）」<br>「`Search-before-build` 是每個 WorkOrder 的強制前置檢查；不能因 440 個源 ID 或 DOC17 的 513 行就部署 513 個套件。」 |
| D-C28 | FACT | HIGH | 能力域鑑定報告 §01 列高優先核對差異：R4「ICT_OBJECT35」主表只列 001～034（34 row），較早 Projection 表列 001～035（含 RouteBackRecord），須依原 Owner 正式更正，不得用標籤「35/35」取代行檢；DOC-07 的 CH-18/CH-19 以 H2 呈現；Native Repo、Host、Independent Checker、Human、Publisher、LIVE Broker 仍欠當次有效外部證據，不把文件自評 PASS 視為資格成立。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L16-L16<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L18-L18 | 「6. 高優先核對差異：R4「ICT_OBJECT35」主表只列 001～034（34 row），較早 Projection 表列 001～035（含 RouteBackRecord）。須依原 Owner 正式更正，不得用標籤「35/35」取代行檢。」<br>「8. Native Repo、Host、Independent Checker、Human、Publisher、LIVE Broker 仍欠當次有效外部證據；此報告不把文件自評 PASS 視為這些資格已成立。」 |
| D-C29 | FACT | HIGH | 能力域鑑定報告閱讀規則：本文「已規劃」指可於上傳來源找到設計定義；「已登錄」不等於已開發、已安裝、已啟用、已簽核、已上線；欄位 requiredness 是原來源法位，不代表可跳過 ECP/Repo/Permission/Independent 資格化。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L7-L7 | 「本文「已規劃」指可於上傳來源找到設計定義；「已登錄」不等於已開發、已安裝、已啟用、已簽核、已上線。欄位 requiredness 是原來源法位，不代表可跳過 ECP/Repo/Permission/Independent 資格化。」 |
| D-C30 | FACT | HIGH | r4 藍圖（2026-11-15）自限 claim_ceiling: AUTHOR_DESIGN_ONLY、original_reader_ack: NOT_OBSERVED、original_t4_t5: HOLD、native_host: NOT_PROBED、independent_checker: NOT_RUN、release: NOT_GRANTED、financial_order: DENY_UNLESS_SEPARATE_ORIGINAL_AUTHORIZATION、original_files_mutated: false。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L11-L11<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L12-L12<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L14-L14<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L15-L15<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L17-L17 | 「claim_ceiling: AUTHOR_DESIGN_ONLY」<br>「original_reader_ack: NOT_OBSERVED」<br>「native_host: NOT_PROBED」<br>「independent_checker: NOT_RUN」<br>「financial_order: DENY_UNLESS_SEPARATE_ORIGINAL_AUTHORIZATION」 |
| D-C31 | FACT | HIGH | r4 藍圖宣示唯一有效作者端讀法：本 r4 在作者設計範圍整合、覆蓋並取代 r3；配對證據型附錄只作來源 SHA、索引、變異實驗與歷史追索，不是第二規範；r3、r2、r1 原檔為只讀血緣；跨文件同範圍衝突必列 CR，禁止以較新時間覆寫。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L27-L27<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L27-L27 | 「**唯一有效作者端讀法**：本 r4 在作者設計範圍整合、覆蓋並取代 r3；與 r4 配對的《證據型附錄》只作來源 SHA、索引、變異實驗與歷史追索，**不是第二規範**。」<br>「跨文件同範圍衝突必列 CR，禁止以較新時間覆寫。」 |
| D-C32 | FACT | HIGH | r4 藍圖 §04 明示五 Kernel（Finance Contract、Temporal/PIT FiveClocks、Knowledge/Provenance、Harness/WorkOrder/Receiver、Capability/Qualification）與語義五窄腰（Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation）；五對五不是微服務拓撲，不改原 Source-of-Truth，且不創新的 TW-ICT-LS Writer。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126-L126 | 「**語義五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。五對五不是微服務拓撲，不改原 Source-of-Truth。」 |
| D-C33 | FACT | HIGH | r4 藍圖明示 FHS vNEXT L0/L1/L2、GENIE r2、SWOF_PLP 流程屬 Cross-project author，只能透過具名 SQS Consumer/ABI/Same Subject 影響本 Project，不能移植整個 149 Child 或替代金融 Writer。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L36-L36 | 「- `Cross-project author`：FHS vNEXT L0/L1/L2、GENIE r2、SWOF_PLP 流程，只能透過具名 SQS Consumer/ABI/Same Subject 影響本 Project，不能移植整個 149 Child 或替代金融 Writer。」 |
| D-C34 | FACT | HIGH | r4 藍圖明示本輪對 284 個 root MD 實體完成 strict UTF-8/SHA256/逐行 keyword/章節索引，26385 個複合詞命中行登錄；但文字分句候選 ≠ U4 獨立語義核簽，所有無原 Owner 判決原子維持受影 U4_HOLD。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L29-L29<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L29-L29 | 「文字分句候選≠ U4 獨立語義核簽」<br>「所有無原 Owner 判決原子維持受影 `U4_HOLD`」 |
| I-C01 | INFERENCE | MEDIUM | 綜合 R3 四輪討論與 11-15 方案，SQS-THC 升級的本質不是新增金融功能，而是把「完整規格」與「短期施工上下文」分層（WM 聚合 + B 有界小包），並以 Hermes v0.23.1 Native-first 與原 SBL/HGK/Checker/Publisher 分權來減少自造；金融主權（R09/R00/R13）不變。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L35-L35<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L36-L36<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L37-L37 | 「但 WM 必須承擔完整 Wave FUO、Requirement Coverage、DAG、整合 TQAEP、Receiver 與完成 Gate。」<br>「每 W 必有 B 粒度評估；一般以二批為規劃起點」<br>「原 SBL Canonical Writer、HGK Issuer／WorkID、Codex／原 Runner、World Reader、R16 Checker、R18 Publisher 不變。」 |
| I-C02 | INFERENCE | MEDIUM | R3 的「不過度治理／過度工程」與「不過度縮水」構成雙邊界：既要拆 B 降 context 與失敗半徑，又不能讓 B 變成第二套治理（不重建 Compiler/Issuer/Checker），也不能把 MVP 必要能力砍掉；因此 W/B 是彈性收斂（每 W 必評估、預設 2、允許 1 或 3～6）而非硬切割。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L18-L18<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L118-L118<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L3355-L3355 | 「也可以避免「過度治理、過度工程」化的風險」<br>「但建議將「每個 W 至少拆成兩個 B」改為「每個 W 必須經過 B 粒度評估，預設兩批，允許一批或多批」。」<br>「並以「不過度治理、高工程/體感CP值、不過度縮水」+「兼具"不過度工程化"和"足夠可用工程化"的平衡」為前提」 |
| I-C03 | INFERENCE | MEDIUM | Phase 1 將「五窄腰」列為 GAP-HOLD（R2 無 literal 五窄腰清單）；R3 已在 4 階段藍圖、方案與 r4 作者端明列五窄腰名（Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation），可將 Phase 1 的缺口由「無文字」升級為「R3 作者端有清單、仍待 Owner/Reader 裁決」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63-L63<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126-L126<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L156-L156 | 「**五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」<br>「**語義五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」<br>「五個語義窄腰分別管理 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」 |
| I-C04 | INFERENCE | MEDIUM | R3 的 PH00 Foundation Fit 以 FHS vNEXT 能力消費為輸入（F0～F3），但 Phase 1 已證 FHS 在授權語料為未實作/未驗證。依本任務邊界，PH00 的 Source／Repo／Host／Fit-Gap 視圖應改由 AES 全棧控制面（Goal/Plan/TASKS、JIT、HARNESS、LOOP、lane lease/grant、worktree、receipts）承接其「規劃與資格化」責任；FHS 只能保留為未驗證的上游參考，不得阻斷 SQS READ／DRAFT。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L34-L34<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L241-L241 | 「新產品交付階段之前建立 SQS 對 FHS vNEXT 的具名能力消費／Source／Repo／Host 相容性設計視圖」<br>「只阻斷需要該級證據的受影 B／Effect。`READ` 和獨立 `DRAFT` 不應因 FHS 高風險 OPS／Release 仍 HOLD 而全域停工。」 |
| I-C05 | INFERENCE | HIGH | Hermes v0.22.5（11-06 技術選型藍圖主 Host）到 v0.23.1（11-15 方案／討論設計 Pin）是版本 Pin 更新，不是本地已安裝事實；R3 明言 v0.23.1 是推薦設計釘選版本且本機 Host 尚未取得，Windows 11 Kanban Worker 仍有社群 issue。故「Hermes 已 Native-first 可用」只能寫成待質化驗證（HOST_PENDING），不能當 runtime pass。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L1814-L1814<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L7-L7<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L903-L903 | 「**本報告將 `v0.23.1` 定位為推薦的設計釘選版本，不宣稱它是本地已驗證版本。**」<br>「> **主 Host 指定**：Hermes **v0.22.5**（不是 v0.22.6/0.22.7；本機實際 Host 尚未取得）」<br>「不把 GitHub Release Note 當當期 Windows 驗收。」 |
| I-C06 | INFERENCE | HIGH | R3 存在「四 PH 交付階段」與「三正式候選 BL＋1 Proposed」的張力：PH02 被命名 SQS-THC_STANDALONE_COMPLETE / BL-01S-PROPOSED，但方案自己列 SST-CR-01 待 Owner 裁決；故 R3 實質是四 PH 的產品交付路線，不是四個正式 Baseline，也不是四套平行系統。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L33-L33<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L13-L13<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L43-L43 | 「四個 PH 是同產品 Parent+Delta，而非四套平行系統。」<br>「本次四階段的 `S2 SQS-THC_STANDALONE_COMPLETE` 只能作 `BL-01S PROPOSED` 附加 Profile／發行關口」<br>「S2 若 Owner 尚未裁決，只是一個內部 Phase Gate 而非新正式版別。」 |
| I-C07 | INFERENCE | MEDIUM | 440/513 的正確讀法是正交的技術/方法/Workflow 身份集合，不是 440 個部署套件；R3 的「最大重用」不是把 513 全部安裝，而是 17 技術區塊的 Search-before-build（既有 BASE → Hermes 原生 → 已准入 OSS → 最薄 Adapter → 新 Package → 新 Service 才可），同時保留原 ECP/DOC-17 HARD 與 Requiredness，不能因「不預設安裝」自行降級。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L190-L190<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L284-L284<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L285-L285<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52-L52 | 「為不同 Original Namespace 的技術／方法身份，不是 440 個須部署的套件」<br>「**優先順序**：`既有原 Owner／現有 BASE → Hermes v0.23.1 實際合格原生能力 → 已准入的現役 OSS／工具 → 最薄 Adapter／Skill → 一個具有 Fit/Gap 的新 Package → 具名實測收益才新增 Service`。」<br>「不可以因本方案「不預設安裝」便自行降級」<br>「不能因 440 個源 ID 或 DOC17 的 513 行就部署 513 個套件。」 |
| I-C08 | INFERENCE | HIGH | R3 的 W/B 設計仍屬作者端方案（AUTHOR_DESIGN_ONLY），尚未取得原 Reader 對 WM 作為唯一 Wave Contract 與 B Sidecar Schema 的完整接收，也無真 Windows Host / Checker / Publisher 收據；所以「B 已可用」只能作為設計候選與試行提案，不能宣稱 runtime / production 完成。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L993-L994<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L994-L994<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1108-L1108 | 「`ORIGINAL_READER_ACK_PENDING`」<br>「`SCHEMA_ADOPTION_PENDING`」<br>「`DESIGN_PROPOSED / AUTHOR_DESIGN_ONLY / ORIGINAL_READER_PENDING / HOST_PENDING / NATIVE_NOT_RUN / INDEPENDENT_NOT_RUN / RELEASE_NOT_GRANTED`」 |
| G-C01 | GAP | HIGH | W/B 數量與 B Sidecar Schema 尚無 Owner 裁決：W/B 討論 AI 自稱數量規則是「初始規劃規則，不是現有 PIPD Canonical Schema 已認可的硬性上限」；方案列 SST-CR-03（WM 是否被原 Reader 完整接收）、SST-CR-04（B Sidecar Schema／Version 如何與原 PIPD @2 對接）待原 SBL Writer/Reader＋Owner。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L284-L284<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L993-L993<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L994-L994 | 「以下是**本報告提出的初始規劃規則**，不是現有 PIPD Canonical Schema 已認可的硬性上限。」<br>「\| SST-CR-03 \| 新 WM 作唯一 Wave Contract 是否被原 Reader 完整接收？ \| 原 SBL Writer／Reader＋適用 ECP／TQAEP \| `ORIGINAL_READER_ACK_PENDING` \|」<br>「\| SST-CR-04 \| B 施工小包的 Sidecar Schema／Version 如何與原 PIPD @2 對接？ \| 原 PIPD Reader／SBL Owner \| `SCHEMA_ADOPTION_PENDING` \|」 |
| G-C02 | GAP | HIGH | S1/S2 何時算 MVP 尚未被 Owner 關閉：BL-01S 是正式 Baseline 還是 Proposed Phase Gate 列 SST-CR-01 待 Product Domain Owner；4 階段藍圖與方案均把 S2 定為 BL-01S-PROPOSED；MVP 討論 AI 亦稱 Standalone Completion Gate 目前應是工程目標而非已達成成熟度主張。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L991-L991<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L13-L13<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4805-L4805 | 「\| SST-CR-01 \| BL-01S 是新正式 Baseline 還是 Proposed Phase Gate？ \| 原 Product Domain Owner，正式版本／Reader \| `BL-01S-PROPOSED` \|」<br>「本次四階段的 `S2 SQS-THC_STANDALONE_COMPLETE` 只能作 `BL-01S PROPOSED` 附加 Profile／發行關口」<br>「所以 **SQS Standalone Completion Gate 目前應是工程目標，而非已達成的成熟度主張**。」 |
| G-C03 | GAP | HIGH | 440/513 工具取捨未關閉：SST-CR-12 列「DOC-17 HARD／Requiredness 與選型降階候選衝突」待原 R17／領域 Owner 逐工具 Need／ACC；技術選型討論 AI 明言不能改寫 Requiredness；17 區塊表是 11-06 r2 藍圖作者端選型提案（BPT L54），無原 R17 逐項 receipt。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L1002-L1002<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L711-L711<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L54-L54 | 「\| SST-CR-12 \| DOC-17 HARD／Requiredness 與選型降階候選衝突 \| 原 R17／領域 Owner，逐工具 Need／ACC \| `REQUIREDNESS_HOLD` \|」<br>「即使可以利用既有功能達成相同需求，也不能由本報告擅自改寫 Requiredness。」<br>「### 1.1 17 技術區塊的原輪子／更新／禁止重工（實體化，而非工具名錄）」 |
| G-C04 | GAP | HIGH | FHS「五 Seam」與 Phase 1 所見 R6「七根」是否同一軸尚未經 Owner/Reader 裁決：R3（11-15）只承接 FHS S1～S5 五條 Typed Seam 並限定只使用 FHS vNEXT L0 §04.2 唯一上位定義、不得改寫原 Seam 名稱（方案 §04.3）；本輪 R3 主文未出現「七根」清單。Phase 1 所引 R6 SST_PLP r2 主文列七根（startup/build/CI/profile/runtime/GENIE/DEV-admission）而證據附錄又見「五 Seam」。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L253-L253<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L247-L247 | 「S1～S5 只使用 FHS vNEXT L0 §04.2 的唯一上位定義；GENIE／舊 L1 若出現同號另一 FLOW，不能改寫原 Seam 名稱。」<br>「\| S1 \| Source／Intent／Profile → PI \|」 |
| G-C05 | GAP | MEDIUM | SBL PIPD U04 cutover 與「本地 PIPD」的權威對應尚未經本次實證：MVP 討論 AI 引 SBL U04-CUTOVER 稱現行 PIPD Canonical Writer 已遷至 SBL；方案 frontmatter 也寫 original_canonical_writer: SBL integrations/pipd/；Phase 1 觀察 R1 本地 ECP/PIPD 文本與 R6 archive。本輪未綁真 repo / 真 U04 reader，故僅能列待原 SBL Reader 驗證。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L4802-L4802<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L10-L10 | 「確認現行 PIPD Canonical Writer 已遷至 SBL」<br>「original_canonical_writer: SBL integrations/pipd/」 |
| G-C06 | GAP | HIGH | Hermes 版本與 Windows Host 未決：方案列 SST-CR-06（Hermes v0.23.1 於本地 Windows 真實安裝／Gateway／Desktop 狀態，HOST_PENDING）與 SST-CR-07/08（advanced-delegation、Kanban/Swarm 驗證）；討論 ADR-03 列本地實際版本與 v0.23.1 相容／回退 HOST_PENDING；並引 11-11 GitHub issue 指 Windows 11 Kanban Worker 在 v0.23.1 仍可能初始化停滯，故先單 Worker 後多 Worker。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L996-L996<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2435-L2435<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2655-L2655 | 「\| SST-CR-06 \| Hermes v0.23.1 於本地 Windows 真實安裝／Gateway／Desktop 狀態 \| Host Reader／OS Principal／ActualServed \| `HOST_PENDING` \|」<br>「\| ADR-03 Hermes Pin \| 本地實際版本與 v0.23.1 相容／回退路線 \| `HOST_PENDING` \|」<br>「Windows 11 上的 Kanban Worker，在 **v0.23.1** 仍可能於初始化階段停滯」 |
| G-C07 | GAP | HIGH | 「五窄腰」清單與新舊 PH Crosswalk 未有 Owner/Reader 接受：4 階段藍圖與 r4 作者端已明列五窄腰，但原 R2 無此 literal、Phase 1 判 GAP-HOLD；SST-CR-02 列新產品 PH01～PH04 與原技術 PH-00～06 實質 Requirement Crosswalk 待原 Program／各章 Owner 逐 OriginalID／SourceSHA（MAPPING_OWNER_REVIEW）。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md:L63-L63<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L992-L992<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L156-L156 | 「**五窄腰**：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」<br>「\| SST-CR-02 \| 新產品 PH01～PH04 與原技術 PH-00～06 的實質 Requirement Crosswalk \| 原 Program／各章 Owner，逐 OriginalID／SourceSHA \| `MAPPING_OWNER_REVIEW` \|」<br>「五個語義窄腰分別管理 Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」 |
| G-C08 | GAP | HIGH | 四份主文修訂是否被 Owner 接受尚未決：方案 §13 明示是「可採用的原位修訂文字規格」不是對來源 MD 位元組作覆寫，也沒有暗示四份主文件已被 Original Owner 核准；§13.5 要求任何兩份新版主文在同 Subject／Scope 不一致時在 DOC-29 建具名 CR，不得各自宣布自己的 r3 覆寫他人。 | R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L852-L852<br>R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L953-L953 | 「**本章是可採用的原位修訂文字規格**，不是對來源 MD 原始位元組作覆寫，也沒有暗示四份主文件已被 Original Owner 核准。」<br>「**任何兩份新版主文在同 Subject／Scope 產生不一致，就應在 DOC-29 建具名 CR，而不是各自宣布自己的 `r3` 覆寫他人。**」 |

### 10.3 來源檔清單（被 claims 引用者，依次數）

- `【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md` — 83 locators
- `【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md` — 42 locators
- `【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md` — 21 locators
- `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md` — 12 locators
- `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md` — 9 locators
- `【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` — 8 locators
- `【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md` — 8 locators
- `【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md` — 3 locators
- `【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md` — 3 locators
- `【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md` — 3 locators

### 10.4 Locator 驗證與可重現性

- 慣例：`R3_UPGRADE_PLAN/<relpath>:Lx-Ly`；`relpath` 相對於 `C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【3】升級規劃`。
- 驗證方式：對每條 claim 的每個 locator，讀取檔案全文以 `splitlines` 切行，確認 `1 ≤ Lx ≤ Ly ≤ len(lines)`；取 `"\n".join(lines[Lx-1:Ly])`，確認 `quote in joined`；確認 `len(quote) ≤ 300`；確認所有 `locator` 字串與 `rel_path`／行號一致；確認所有 `claim_id` 唯一。結果：**0 errors**（99 claims、192 locators）。
- 限制：quote 是設計短引，閱讀時仍應回原檔上下文；`FACT` 只表示「原文確實如此寫」，`INFERENCE` 是本報告跨條款推論或本任務新映射，`GAP` 是未決／待 Owner。`claims.json` 已隨本報告同目錄提交。

### 10.5 本 lane 未決與交接

- 留給 Main／l3-upgrade-blueprint：把 §8 的 16 條 patch 與 §7.2 的 C-01～C-12 併入升級版整合報告的 ConflictLedger；把 §9.2 的 AES 映射表標為 INFERENCE 並與 l2-tech-selection 的外部工具查核合併。
- 留給 l2-tech-selection：查核 17 技術區塊對應外部工具的最新版本／license／host 相容性（本 lane 未上網）；核對 OpenSpec 2.0.0、gstack 1.99.2.0、Superpowers 7.x 等是否真如 R3 作者端方案所述。
- 留給 Owner／原 Reader（本次無權限）：SST-CR-01～18、G-C01～G-C08、HOST_PENDING、FHS 五 Seam vs 七根、SBL U04、五窄腰清單、四主文修訂接受。
- 本 lane 的 claim ceiling：`LANE_AUTHOR_ASSESSMENT / AUTHOR_DESIGN_ONLY / R3_SOURCE_READ_ONLY`；沒有任何 runtime／host／independent／release／Owner 證據。

---

**報告狀態**：`DRAFT_COMMITTED_IN_LANE_WORKTREE`（commit `research(lane-u1): upgrade design intent reconstruction`，不 push）。  
**檔案**：`lane-report.md`（本檔）、`claims.json`（99 claims，192 locators，10 來源檔）。