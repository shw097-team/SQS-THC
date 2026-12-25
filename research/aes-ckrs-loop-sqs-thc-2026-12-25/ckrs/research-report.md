# SQS-THC 深度研究整合報告

## 以【6】SWOF 舊版封存為主角度，整合【1】SQS-THC 與【2】設計原意，並以 AES 1.0.0 全棧取代 SWOF/FHS 工程基座

> **報告日期**：2026-12-25（Asia/Taipei）
> **研究任務**：`SQS-THC-AES-LOOP-20261225`
> **掛載控制棧**：AES `1.0.0` / AMBP `2026.12.23-r14` + CKRS `0.7.0`（plugin tree
> `25df2984…e8a7a`，live binding `VERIFIED_READBACK`）
> **來源範圍**：只讀 `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG`（R6）、
> `【1】SQS-THC`（R1）、`【2】設計原意`（R2）三個明示授權 root。
> **Claim ceiling**：`CORPUS_RESEARCH_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`。
> AES/CKRS local receipts 為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`；
> 本報告不是 host attestation、production、live-trading、券商寫入或金融 Owner 正式核准。
> **重要前提**：依用戶授權，`SWOF`、`FHS` 均視為「尚未實作、無證可行的基座／技術」；
> 本研究只把它們文件中的功能需求重新以 AES full-stack / full-inner-chain 套件承接。

---

## 1. 執行摘要（結論先行）

1. **SQS-THC 的不可取代核心是金融 domain，不是工程基座。** 三來源共同把
   TW-ICT FSDT Financial Contract Kernel、Five Clocks/PIT/Rights、金融語義、
   獨立風控 R09、人類 R00、券商世界事實 R13 與可回讀 BoR 放在中心；
   SWOF/AQT/XQ/Spartoi/Hermes/工具都只能作 donor、adapter 或共享能力，
   不能變成第二個金融 Product、第二個 Financial Kernel 或第二個 Risk Governor。
   （`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L64-L69,L96-L122`；
   `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`；
   `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md:L50-L68`）

2. **SWOF/FHS 在本地語料中沒有「已實作、已驗證的可行基座」證據，且 archive 自己
   明確拒絕這種升格。** R6 主藍圖自標 `claim_ceiling: DESIGN_DRAFT_AUTHOR_STATIC_CHECK`、
   `owner_approval: UNBOUND`、`repo_context: NOT_LATE_BOUND`、
   `checker_execution_receipt: NOT_AVAILABLE`（`R6_SWOF_ARCHIVE/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L3-L18`）。
   最新 SST_PLP r2 更把「逐步拆除 FHS 通用工程硬依賴；`GENIE_OFF +
   FHS_GENERAL_OFF + SWOF_OFF` 下 SQS 仍可用」寫成唯一設計命題
   （`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`）。

3. **FHS 的實際功能需求可以完整拆分為七根工程依賴並由 AES thin control plane 承接。**
   SST_PLP 把 FHS 定義為影響域而非七個服務：`startup / build / CI / profile /
   runtime / GENIE / DEV-admission`（同檔 `L357-L382`）。AES `1.0.0` 的
   Native Codex Goal/Plan、LaneMatrix/worktree、HostReceipt、ExecutionGrant/Lease、
   EffectAttempt 狀態機、RoundGuard 與 TRC tool realization 正好對應此七根。
   但這只是本研究的**新映射方案**，archive 本身沒有採用 AES，也不能稱舊系統已切換。

4. **SWOF 的八 Shared Ports 應改成 AES read-only evidence/contract/handoff 承載，
   不可新增金融權限。** 原 SW-01..08 是 projection、envelope、bounded task、risk summary、
   screen observation、oracle、handoff、external fact（同檔 `L555-L572`）。
   AES/CKRS 可承載其中的研究、工具、任務、oracle、交接與證據投影；
   R09 veto、R13 broker truth 與 Financial Truth 仍必須留在原 Owner。

5. **FHS/SWOF 文件的價值在需求工程與反例，而不在可執行性。** R6 已列出 18 類 root causes
   （`RC01–RC18`）、18 條 RFEO 需求、92 DOC/81 H1 的不可降級分母與眾多負例；
   這是本研究採納的「需求來源／驗收設計」。但 R6 自己列出 TT-002/006/007/008/009/015/016
   等 OPEN/BLOCKED，缺真 Owner、Repo、權利與獨立 checker 時禁止宣 production
   （`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L634-L657`）。

6. **AES 全棧取代後的最合理目標架構是「單一金融 Writer + AES 薄控制面 + CKRS 證據平面」。**
   AES MASTER-BLUEPRINT r14 明定：一個 Native Codex 引擎、雙核心
   AES-CKRS/PA-ASES、三個功能外掛 CKRS/Blueprint Compiler/FDE Stack、七個 JIT 能力；
   Main 是唯一 canonical writer，其他子代理只能在授權且互斥 write scope 工作。

7. **但 AES 不能取代 HGK 的正式治理權位或 SQS-THC 的金融權位。**
   現行 repo 與 R1 文件把 SQS-THC 置於 HG-KSEOS 治理之下，SQS 是 product/domain stack，
   不是第二 control plane。本研究改採「AES 作研究/工程執行控制，HGK 與原金融 Owner
   保留正式 normative/WorkOrder/Release/Financial 權威」；正式導入前需 HGK ChangeSet/WorkOrder，
   此次不宣稱接管。

8. **本次研究對「原始意圖」的整合判決如下：**
   用戶要的是單人 Windows Owner 可操作的台股當沖 ICT/SMC 金融決策與研究產品：
   - 先在合法資料/PIT/市場規則下產生可回讀候選與 NoTrade；
   - 由獨立風控與人類掌握不可逆授權；
   - 以 typed evidence/BoR 回放與獨立驗證，而不是用模型多數票或 UI 假象；
   - 以薄契約、現成輪子 adapter 與可逆升級避免重複 AgentOS/Factory/SSOT；
   - 不以獲利、模型信心或文件 PASS 取代品質與安全。

9. **本次研究對「設計／升級原意」的整合判決如下：**
   R2 期的設計原意是 FSDT-first、Financial SPEC-driven、Spartoi/Hermes 後置為
   bounded control；R1 期形成 13-DOC/36-H1、FSDT 30-DOC、ECP 19-DOC 與 40 卷技術包；
   R6 期把需求擴展到 PIPD 雙閉環/SF-EELS/8 Ports/7 FHS roots，但自限為設計候選。
   最新 SST_PLP r2 將方向收斂為「單機高價值、Brownfield、拆 FHS hard、SQS standalone 可用」，
   這比「再蓋一座巨大 Shared Fabric」更符合 R2 原意，也正是 AES 最適合承接的部分。

10. **總體成熟度判決：**
    - 原始意圖與金融 domain 約束：**高一致性、可作後續開發規範輸入**；
    - R6 SWOF/FHS 工程藍圖：**高覆蓋設計草案，低實作證據**；
    - R1 現行 docs/repo snapshot：**有豐富可讀 contract 與歷史實作聲稱，但本次沒有 fresh runtime/independent re-audit**；
    - AES 1.0.0 / CKRS 0.7.0 掛載：**本地結構 receipt 可重驗；非 host attestation、非 production**；
    - 建議狀態：`READY_FOR_OWNER_SCOPED_ENGINEERING_DESIGN`，不是 `READY_FOR_LIVE_OR_PRODUCTION`。

---

## 2. 研究範圍、方法與證據等級

### 2.1 授權 corpus 實際規模

本研究以 Python 標準庫逐檔掃描 487 個授權檔案，記錄 SHA-256、bytes、lines、
CJK 字元數、encoding、H1/H2 headings、關鍵詞分佈與重複 SHA-256 群：

| Root ID | 檔案數 | Bytes | Lines | CJK chars | 說明 |
|---|---:|---:|---:|---:|---|
| `R6_SWOF_ARCHIVE` | 71 | 70,519,686 | 391,063 | 3,188,552 | SWOF 主線、DOC-00..29、藍圖/skeleton、P0 |
| `R1_SQS_THC` | 102 | 127,592,641 | 845,324 | 8,161,442 | 工程 13-DOC、FSDT 30-DOC、ECP 19-DOC、技術 40 卷 |
| `R2_DESIGN_INTENT` | 314 | 55,830,316 | 445,205 | 2,253,129 | 原意討論、三組整合、SSOT/P0-CIP/RBWI |
| **合計** | **487** | **253,942,643** | **1,681,592** | **13,603,123** | unique SHA-256：456；重複 SHA group：29 |

完整檔名/SHA/lines/關鍵詞見 `evidence/corpus-inventory.json` 與
`evidence/corpus-map.md`。重複群中多為 R2 的鏡像／重封包（例如
`TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` 同 SHA 出現 3 份），不得計為三個獨立意見。

關鍵詞覆蓋亦揭示重要事實：

| 詞 | 全 corpus 命中 | 最高出現處 | 研究意義 |
|---|---:|---|---|
| `SWOF` | 87,978 | R6 DOC-01/02 與各 blueprint | archive 高度中心化 |
| `FHS` | 54 | 只在最新 SST_PLP 主文/證據附錄 | FHS 是後期引入、要被移除的通用依賴概念 |
| `AES` | 30 | R1 技術卷零散出現 | 多為無關字串；不是已採用證據 |
| `CKRS` / `AES-CKRS` / `PA-ASES` | 0 / 0 / 0 | — | 三來源沒有 AES/CKRS 歷史採用紀錄 |
| `HARNESS` | 9,946 | R1 FSDT/工程文檔 | Harness 原生就是重要需求，不宜另蓋第二 runtime |
| `LOOP` | 8,088 | R2 RBWI/control pack | 需區分研究/工程 loop 與金融交易 loop |
| `JIT` | 317 | R6 DOC-02/16/藍圖 | JIT 概念早已存在，但本地無真 runtime 驗證 |
| `DAG` | 1,817 | R1 DOC-05、R6 DOC-05 | DAG 是需求，不是「有圖就等於已執行」 |
| `HITL` | 5,520 | R1 FSDT DOC-01、R6 DOC-21 | HITL 為不可降級安全不變量 |
| `fail-closed` | 3,821 | R1 ECP DOC-09、R2 執行手冊、R6 DOC-00 | 三來源一致的安全文化 |

> 用語註：`全內鏈` 在來源 corpus 字面命中 `0`、`全棧` 命中 `25`；
> `AES-CKRS`/`CKRS`/`PA-ASES` 均為 `0`。本報告的
> 「AES full-stack / full-inner-chain」是依本輪授權提出的**研究映射用語**，
> 不是歷史來源原文，也不是歷史已採納事實。

### 2.2 方法

1. **AES 1.0.0 / CKRS 0.7.0 掛載與 doctor**：`aes doctor --ckrs-root` 回
   `VERIFIED_READBACK`，CKRS tree pin 與 AES profile 一致。
2. **Goal/Plan/TASKS 與 LaneMatrix**：建立 GoalCard、PlanRevision v1（12 tasks）、
   4 條 disjoint read-only lanes（3 條來源研究 + 1 條 verifier），每條有獨立
   git worktree 與 base commit；worktrees 建立後重跑 host-probe，`git_worktree.worktree_count=5`
   （main + 4 lanes）。Lane Matrix 驗證訊息明示
   `DECLARED_PLANNED_PATHS_ONLY_NOT_FILESYSTEM_ATTESTED`，不冒 filesystem 證明。
3. **CKRS OutcomeContract + JIT 動態 DAG**：`brief.json` 失敗閉鎖式列出
   12 個 requested dimensions；`jit-init` 建 O0–O8；O4 若有實際 gap 動態加
   O1b/O3b；O6 由反證/決策翻轉 trigger 決定是否執行。
4. **Scoped exact-lexical retrieval**：以 3 個授權 root 的 registry 執行 16 個
   CKRS query-ledger（含 4 個 multiword 零命中探索與 12 個單詞精確查詢）（SWOF/FHS/原始意圖/設計原意/痛點/Financial Contract Kernel/
   HITL/HARNESS/AES/全棧/CKRS 等），全量 receipt 在 `ckrs/searches/`。
   注意：`SWOF` 或 `design-intent` 的計數是**字面/關鍵詞證據**，不等於語義判決；
   輸入長 phrase 常為 0 hits，故實際依單一詞與精確詞分別記錄，避免製造假命中。
5. **三路並行深度閱讀 + verifier 交叉檢查**：每 lane 只讀自己的來源家族，
   以 `R#/<relpath>:Lx-Ly` 保留行號，區分 FACT/INFERENCE/GAP，Main 作唯一
   canonical writer 合併；不以多數票解決衝突。
6. **AES full-stack replacement mapping**：逐項對應 FHS 七根、SWOF 八 Ports、
   PIPD 生命週期、工具准入、效果治理與金融邊界，產出
   `replacement/sw-of-fhs-to-aes-matrix.md`。
7. **AES/CKRS 結構 receipts**：CKRS ledger-summary、report-audit、manifest-verify、
   AES `bind-ckrs-v050`、activation/grant、manifest 與 GitHub push readback；
   全部為 local structural，不升格 production。
8. **獨立反查**：以 evidence-challenge 對「archive 是否證明 SWOF/FHS 已可行」作
   反例掃描；調整 O6 為 triggered=true 並保持 DONE/NOT_RUN 分帳正確。

### 2.3 證據等級（本報告專用）

| 等級 | 定義 | 例 |
|---|---|---|
| `L0_SOURCE_META` | 檔存在、SHA/行數/metadata 掃描 | corpus-inventory 487 files |
| `L1_DOC_FACT` | 原文明文、具精確 locator，僅代表文件主張 | SWOF claim ceiling、SQS DOC-00 邊界 |
| `L2_CROSS_DOC` | 多份文件互相支持/衝突 | R6/R1/R2 共同金融主權；R1 vs R6 控制面張力 |
| `L3_LOCAL_STRUCTURAL` | 本次在授權環境實際執行工具、有 receipt | AES doctor、CKRS JIT、report-audit、manifest、GitHub readback |
| `L4_RUNTIME_SEMANTIC` | 真實作 runtime、正負測試、獨立 checker | **本研究未達**（除掛載工具 local receipts） |
| `L5_PRODUCTION_ATTESTED` | 真 host/資料/權利/broker/外部簽章 | **本研究明確不宣稱** |

---

## 3. 原始意圖（original_intent）

### 3.1 用戶／產品的原始意圖

三來源反覆回到同一個原意：使用者要一個**可理解、可控制、可回放的單人台股當沖
ICT/SMC 金融決策與研究系統**，不是要一個包辦一切的 AgentOS 或另一個交易黑盒子。

- `FACT`：SWOF 主線使命為台股當沖、ICT/SMC、資料/方法/情境/風控/人工/執行/真實對帳/
  研究的決策操作生命週期，且「以 SQS-THC 作唯一金融產品，而不是把 SWOF、AQT、XQ
  各自立為交易產品」（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L64-L69`）。
- `FACT`：SQS-THC 討論-5 明言不應把 SQS-THC 定義成整個 SQS 的固定架構或某一
  Agent Host 的產品，而應分開產品身份、金融契約、控制面與 Worker 執行身份
  （`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L14-L32,L82-L110`）。
- `FACT`：SST_PLP r2 的 persona 是 Windows 單人單機 Owner；其工作不是維持多個
  Agent 團隊或部署雲產品，而是合法資料/市場規則下的研究、Candidate/NoCandidate、
  Scenario/Invalidation、Paper/Replay/Report，以及必要的 bounded 工程效果/撤回
  （`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L141-L145`）。

### 3.2 非目標（不可漂移）

- 不建第二個 Financial Kernel、第二 Risk Governor、第二個交易 SSOT；
- 不自行推算 Broker Fill／不以 XQ GUI ACK 冒充成交；
- 不未獲權利使用資料、不把 current rules 套去改寫歷史規則；
- 不自動調整 Active 策略、不用 AI 擔任真實 R00/R09/R16/R18；
- 不把 199 個 Native 實體做成 199 microservices；
- 不以文件 PASS、hash、CI Green 或作者 self-check 宣 runtime/production；
- 不把 research automation 的 candidate 升格成金融准入。
（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L68-L69`；
`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`；
`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L172-L174`）

### 3.3 使用者畫像與 JTBD

1. `JTBD-F`：在合法資料與當期規則下，來源/時鐘/成本可追溯地做研究；NoTrade 是合法成功輸出。
2. `JTBD-E`：不是看板勾 Done，而是真 Git diff、單效果 WriteSet、原 consumer 可讀回的
   TestRaw/Undo。
3. `JTBD-UX`：Windows 新手不用記多套命令即可 ColdStart→清楚結果/錯誤→Stop/Resume。
（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L143-L145`）

---

## 4. 設計原意與升級原意（design_intent）

### 4.1 FSDT-first 的設計骨幹

`FACT`：R2 的「必須涵蓋」文件把 SQS-THC 為何存在的 canonical answer 定為：
SQS 首發 reference distribution、TW-ICT FSDT 是不可被 Host/Tool 取代的薄
Financial Contract Kernel、TW-ICT v3.0 把台股制度與 ICT/SMC 方法編譯成 typed
financial predicates、Spartoi AgentOS/Harness 只持有 control truth、Hermes/Codex/
Skills/OpenSpec/GStack 只作 bounded adapters、XQ/XScript 是 RADAR/HITL/外部事實邊界、
量化/自學只產 candidate，最後以 Fast/Slow/Emergency 三迴圈 + Independent Validation +
Evidence + Release + Rollback 形成可逆閉環
（`R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md:L50-L71`）。

這份設計原意帶來三個結構性約束：
1. **金融主權不得被工具／donor 覆寫**（C1）；
2. **Coding SPEC→Financial SPEC 不是壓平工具名**，要把 change/delta/impact/validation/
   migration/rollback/supersession 轉成正規生命週期（C2–C7）；
3. **Ports/Adapters/selected reuse，禁止 clone 第二 package manager/browser/runtime**（C8）。
（同檔 `L58-L71`）

### 4.2 三組整合的教訓：不要再造一個「總系統」

`FACT`：R2 三組整合交叉鑑定指出，三份方案雖都說不新建第四 Stack，但若當成三個
平行施工子系統，會造成高重疊與中高實作衝突；最嚴重不是金融語義衝突，而是
同一控制面三度描述、Gate/Phase 命名分叉、工具決策表多份化、Quant/Software
Assurance/Security/SRE/Release Gate 邊界不清（
`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md:L22-L24,L59-L68`）。
最後建議收斂為少數規範工件，並要求 donor 只作宿主控制／方法／adapter，不可自帶
完整 OS/Router/State Store/Release Authority/Financial Canon（同檔 `L68-L119`）。

`INFERENCE`：這正是 AES thin control plane 可以承接的理由，也是不能把 AES
再變成第二個大型平台的警告。AES 的價值在「薄契約、Native-first、fail-closed receipts」，
不是新增第四個 AgentOS。

### 4.3 Brownfield 升級：KEEP / CONVERGE / REQUALIFY

`FACT`：SWOF 主線要求對舊元件走 `KEEP / CONVERGE / REQUALIFY` 而非 reset，
成功樣貌是一份可路由、原子可驗收的金融 Semantic Contract，把研究自動化限制在
candidate 產生，保留人類授權、獨立風控與外部交易事實
（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L66-L69`）。
最新 SST_PLP 更具體寫出：保留原兩 repo 的 SQS 五 Kernel、金融 Kernel、三 profiles、
read-only XQ 邊界；首批不改 `src/kernel/fsdt` 等金融 truth；只把 FHS old hard calls
改成 native adapter、Fabric FDA 薄替代、移除受界硬依賴
（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L594-L620`）。

### 4.4 升級原意的時間線（由 R2 → R1 → R6）

1. **R2（2026-07~08）**：原意/整合收斂期。焦點是 TW-ICT FSDT Kernel、
   Financial SPEC-driven、三組方案收斂、P0-CIP/RBWI 控制工件；主要風險是
   「工具膨脹、三套控制面、原意被壓平」。
2. **R1（2026-07~08）**：工程/專業/ECP 文檔重寫期。13-DOC/36-H1、FSDT 30-DOC、
   ECP 19-DOC、40 卷技術包；主要風險是「author-side static PASS、runtime NOT_RUN、
   文件數量與分母膨脹」。
3. **R6（2026-10~11）**：PIPD/SST 升級期。引入 SF-EELS 雙閉環、7K Native199、
   231 crosswalk、八 Shared Ports，再在 2026-11-21 的 SST_PLP r2 收斂成
   「單機高價值、FHS 七根 Exit、SWOF/GENIE 可選、SQS standalone 可用」。
4. **本研究（2026-12-25）**：以 AES 1.0.0 全棧把 R6 的工程需求與 R1/R2 的金融邊界
   分離映射；不改金融 domain；不宣已切換；所有 local receipts 只到 L3。

### 4.5 R2 設計原意的更深一層（lane-l2 整合）

- `FACT`：R2 把 SQS-THC 定義為 SQS 的**首發第一方參考發行版**
  （`role: INITIAL_FIRST_PARTY_REFERENCE_DISTRIBUTION`），首發預設搭載 TW-ICT FSDT、
  Hermes Manager、Codex Worker，但三者不是永久 hard-coded 依賴
  （`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L203-L237`）。
- `FACT`：2026-08-01 SQS-THC 藍圖 r2 固定四個 top-level Owner — Financial Kernel、
  AgentOS、Hermes Manager、Codex Worker；Human/Checker 是獨立權威，
  XQ/AQT/Taleb 是 bounded providers；不變量含單一 ActiveContractPointer、
  每任務單一 AgentOS state、Prompt/memory/UI 非 truth、Maker 不自批、
  無 validated receipt 不得 transition（`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md:L178-L205`）。
- `FACT`：輕治理整合的公式是「保留必要治理，刪除治理副本；保留能力，刪除重複控制面；
  直接使用成熟工具，只自行建造不可外包的權威邊界」，並提出全系統只保留 5 個
  唯一治理工件（Owner/Authority Map、Canonical Object/State Registry、Gate/Status
  Registry、Named Tool Decision Registry、Receipt/Evidence Ledger），其他矩陣只是
  derived views（`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L47-L86,L282-L345`）。
- `FACT`：P0-CIP 的原意憲章明確拒絕把 SQS-THC 解讀成通用 AgentOS、全自動交易平台、
  金融工程版 Cursor、工具拼裝包、文件百科或 LLM 自評即可 PASS 的系統；P0 只交
  Paper-ready contracts/fixtures，Paper 狀態仍 `NOT_RUN`，P1 才 runtime/Paper，
  Shadow 後續，Live 另立高風險專案（`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L57-L67`；
  `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md:L315-L358,L1285-L1291`）。
- `FACT`：P0-CIP 痛點 P-01..P-14 覆蓋身份/owner/意圖/時間/權利/多代理/工具重建/
  研究自證/風險補分/決策執行斷裂/成熟度捷徑/Evidence illusion/不可逆演進/AI 不可學化；
  108 roles 未綁真實人員/backup、67 工具多數 pin/license/security/pilot/exit 未關閉、
  Windows/AgentOS runtime 未實跑、NRTV/Paper/Shadow 未實跑、broker/Live 未閉合
  （`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L537-L570`；
  `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md:L1954-L1976`）。
- `FACT`：RBWI r2 要求 phase PASS 不傳遞為下一 phase PASS；contract materialized/
  daily package compiled/runtime ready/operator run executed 必須分四態；HARNESS
  finite loop 要具 step/retry/timeout/cost budget、stop token、path locks、
  checkpoint hash、handoff packet、route-out receipt、resume checkpoint
  （`R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/rbwi/RBWI_PHASES_WAVES.md:L6-L50`；
  `R2_DESIGN_INTENT/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md:L6-L22`）。

---

## 5. 用戶需求與不可降級要求（requirements）

以下由三來源整合成可施工需求族；括號為來源定位或本研究推論標記。

| 需求 ID | 需求 | 必須保留的 POS/NEG 或禁止路徑 | 主要來源 |
|---|---|---|---|
| REQ-01 | 單一金融產品與單一 Financial Contract Kernel | 出現第二 Financial Truth/Kernel → fail；金融 Writer 只能是 `src/kernel/fsdt` | R1 DOC-00 L140；R6 主線 L64-L69 |
| REQ-02 | 金融決策鏈 typed 不可合併 | `Computed≠ObservedMethod≠…≠BrokerACK≠Fill≠ReconciledBoR` | R6 主線 L122 |
| REQ-03 | 生存先於收益、R09 硬否決 | 收益不得抵銷 ruin；模型不能改寫 VETO；NoTrade/ABSTAIN 合法 | R1 FSDT DOC-01 L82-L91,L165；SST_PLP L158 |
| REQ-04 | 人類 R00 不可代理、HITL 強制 | 自動 broker submit/replace/cancel → DENY；GUI operability ≠ authority | R6 主線 L99-L111；SST_PLP L588；R2 交叉鑑定 L54 |
| REQ-05 | Five Clocks/PIT/Right/Rule 時效 | KnownAt/ClosedAt 關係錯、future data、current rule 改過去 → ABSTAIN/REJECT | R1 ECP DOC-03; R6 主線 L122/L174; SST_PLP L160 |
| REQ-06 | 資料正當權利與隱私/安全 | 無 rights/過期/撤權後仍使用 → BLOCK；prompt injection 不可變權限 | R6 SST_PLP L511-L520；R6 主線 L351 |
| REQ-07 | 研究只產 Candidate；不得 auto-promote | 自評估=自核准=自發布 → SoD 破壞；OOS/holdout/成本證據不足 → HOLD | R6 主線 L336-L346 |
| REQ-08 | 台股現股當沖制度/市場微結構可版本化 | 未取得規則/資料 rights 不得盲用；XQ/FDA 不提供金融授權 | R1 ECP DOC-03；SST_PLP L576-L590 |
| REQ-09 | 證據與 claim ceiling 分層 | `DOC_PASS`/hash/CI/Paper 不得升格 runtime/production；未知保持 NOT_VERIFIED | R1 DOC-00 L103；SWOF SPEC_LEDGER L28-L30；SST_PLP L174 |
| REQ-10 | 研究/文檔來源可追與原子需求 | 一文件一條不等於 sub-requirement 完整；複合要求要拆 parent/child；不得 cover by summary | R6 SPEC_LEDGER L49-L66；R6 主線 L136-L148 |
| REQ-11 | 工程生命週期：Intent→Spec→Plan→Grant→Effect→Accept | 無 grant/越 scope/過期 lease → DENY；plan 變更 stale review/acceptance | AES Goal/Plan/Grant/Lease；R6 主線 PIPD 流程 L83-L115 |
| REQ-12 | 工具/技術准入不是名稱清單 | 未 pin/license/probe/consumer → HOLD；HARD 不得作者降 OPTIONAL | R6 SST_PLP L523-L546；AES TRC 7 duties |
| REQ-13 | 多代理需 disjoint scope/worktree，不得第二 dispatcher | 同 task 雙 dispatch/同 scope 重疊/子代理越權 → 拒 | AES 1.0.0 LaneMatrix；SST_PLP L151-L174,L359-L380 |
| REQ-14 | 世界效果 exactly-once/UNKNOWN reconcile | 盲重試 UNKNOWN effect、無 undo/readback → fail；3 rounds/2 strategies bounded | AES EffectAttempt/RoundGuard；SST_PLP L901 |
| REQ-15 | 多角色視角不等於多獨立主體 | 同一模型切角色不得簽 R09/R16/R18；reviewer fresh read-only/no-repair | R6 主線 L65-L69,L351-L352；AES RRR/ABAR/FSAR |
| REQ-16 | 薄契約、原生優先、現成輪子 adapter | 不新增第四 runtime/daemon/第二 queue；OpenSpec/SpecKit 僅 author view | R2 交叉鑑定 L59-L119；AES MASTER §2/§4 |
| REQ-17 | Brownfield 可逆、affected-only、v1 歷史不污染 | 把歷史 PASS 當今日 raw、全局失效而非受影、覆寫歷史 bytes → fail | R6 SST_PLP L382,L609-L620；R2 P0-CIP L80 |
| REQ-18 | 驗收必須有正負例、owner 與 first-fail | 只有 POS、沒有 NEG、自填 PASS → invalid；Synthetic oracle ≠ R16 qualified | R6 SPEC_LEDGER L111-L140；AES acceptance cases |
| REQ-19 | 可觀察/可恢復/可停止：Stop/Resume/LastGood | 無 Stop、無 rollback、忽略 undeclared effect → fail | SST_PLP L143-L145,L374-L382；AES state machine |
| REQ-20 | 證據不依賴外部 web/憑證；corpus scope 嚴格 | 越界讀取、未授權 web/disk、secret 入 repo → fail | 本研究 scope；CKRS path-boundary；AES owner receipt |
| REQ-21 | 交付須含 source manifest/report/evidence/migration/rollback | 缺 manifest/不可重驗 hash/無 GitHub readback → not delivered | CKRS manifest；AES Deliver |
| REQ-22 | 不把 AES 當 R09/R13/Financial kernel 取代 | AES 只能 read-only projection/handoff；券商 fact 與 veto 不在 AES 自證 | 本研究 tradeoff 判決；SST_PLP L555-L572 |

### 5.1 原始需求母數的防降級

`FACT`：SWOF SPEC_LEDGER 列出必須保留的來源分母：`ORIGINAL_BASE_SOURCE=207`、
`U_SOURCE_SLICES=219`、`PRIMARY_KINDS=7`、`NATIVE=199`（1+39+94+16+18+12+19）、
`SWOF_CROSSWALK=231`、`ORIGINAL_REQUIREMENT_CANDIDATES=60`、`ORIGINAL_TEST_NEG=36`、
`UPSTREAM_R4_NEG=60/UPSTREAM_R4_POS=10`、
`TOOL_R2_TECH=54/TOOL_R2_IT=36/TOOL_R2_BASE=18/TOOL_R2_FIX=20`、`NEW_BR=18`；它們彼此**不去重相加**
為已驗收 atom（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L49-L53`）。
`INFERENCE`：後續 AES Blueprint 若要把這些母數轉成 closure contract，必須逐 ID 保留
parent lineage；本報告只做需求家族映射，不宣称 219/199/54 已逐原子語義 closure。

`FACT`：七 Primary Kinds 的正式計數為 PRODUCT=1、CAPABILITY=39、ARTIFACT=94、
COMPOSITION=16、LIFECYCLE=18、PLATFORM=12、RUNTIME_UNIT=19，合計 199；
禁止第八 Kind，且 199 個身份不等於 199 個常駐進程/服務，必要時採
modular-monolith-first + typed ports + replaceable adapters
（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md:L82,L229-L243`）。
另有 231 條 SWOF→SQS crosswalk 與 23 個 H1 applicability，都是不同分母，
永不加總成「實際部署物件」（`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md:L32-L38`）。

---

## 6. 痛點（pain_points）

把三來源的痛點聚類為十四類；這同時是後續驗收的 negative-case 目錄：

| 痛點 | 具體失敗樣貌 | 來源證據 | AES 對應接口 |
|---|---|---|---|
| P01 重複文件/語義重疊 | 數百份重疊規劃、不同九層藍圖重複建 Gate/AgentOS/Factory | R6 主線 L67；R2 P0-CIP Preserved pain L80；R2 交叉鑑定 L22-L68 | CKRS dedup/inventory + Main 單一 writer + closure map |
| P02 方法時點/前視污染 | 方法變體沒有確認時點、future bars/repaint、current rules 改寫過去 | R6 主線 L67；R1 FSDT DOC-01 L82-L91；SST_PLP RC10 L160 | 原 SQS temporal Owner 保留；AES 只做 scope/negative evidence |
| P03 假風控/假 HA/假 checker | R09 VETO 被 swarm 投票改寫、maker self-attest、模型充獨立 checker | R6 主線 L67；SST_PLP RC08 L158、RC16 L166 | AES fresh reviewer/acceptance 只能本地結構；R09/R16 仍是原 Owner |
| P04 GUI/Paper 冒成交 | XQ UI ACK/Paper 冒 BrokerFill、無 partial fill protection | R6 主線 L67；R1 DOC-00 L140；SST_PLP RC07 L157 | AES 不在 broker path；Sim/BrokerFact 以 typed evidence 分帳，live deny |
| P05 文件 PASS 當 Live PASS | author-side PASS、hash checksum、CI Green 當 production/approval | R1 DOC-00 L71/L103；SWOF SPEC_LEDGER L28-L30；SST_PLP L174 | AES/CKRS 只到 L3；claim ceiling 分層與 receipt 檢查 |
| P06 工具膨脹/名稱冒能力 | 54/440/513 工具表看似存在即完整；工具人氣代替 qualification | R6 主線 L67/L144；SST_PLP RC12/L162、TT-012/L649；R1 DOC-00 L140 | AES TRC + SBB + 工具 pin/probe/consumer/rollback |
| P07 第二控制面/雙 dispatcher | 三組方案重疊控制面；FHS/Hermes/Kanban 多套 queue | R2 交叉鑑定 L22-L68；SST_PLP RC02/L152、RC06/L156、L174 | AES thin control + native scheduler；LaneMatrix 單一 ACTIVE plan |
| P08 需求被壓平/摘要化 | 複合子要求只留一行 PASS、1000+ 條文被 summary 取代 | R6 SPEC_LEDGER L49-L66；R2 必須涵蓋 L73-L84 | AES RCC/closure + CKRS source manifest appendices；不壓平 denominator |
| P09 超 scope/無界修復/雙寫 | 修改越 write scope、UNKNOWN effect 重試、無限 loop、第二 writer | AES MASTER §6.2/§6.6；SST_PLP L378-L382 | PlanRevision CAS + Grant/Lease/Fence + RoundGuard + EffectAttempt |
| P10 治理過重拖垮 MVP | 所有 READ/DRAFT 都要求 Release/18 Gate，重型治理壓垮單人 | SST_PLP RC18 L168；AES MASTER §6.9 | Purpose routing（advisory/nonblocking vs affected block）；scoped gates |
| P11 記憶/RAG 篡權/污染 | Memory/GraphRAG 補全導致 source authority 漂移；prompt injection | R6 主線 TT-014 L651、L351；R1 DOC-00 L140 | CKRS locator/evidence/challenge；memory derived-only |
| P12 工具/版本/Provider 漂移 | cache/name/version 混淆，release URL 當安裝，provider 缺失拖垮核心 | SST_PLP RC09 L159、06.R2-D L544-L553；AES doctor/BINDING_MISMATCH | AES host-probe + TRC + provider OFF negative |
| P13 沒有真 Repo/Owner/Reader | RepoBound 缺、OriginalReader 未綁、owner decision 0/50 | R6 十問 L104-L121；SST_PLP L20-L31；主線 TT-007/009 L644/L646 | AES late binding/Grant 需 real HEAD/ACL/PolicyEpoch；否則 HOLD |
| P14 外部世界真相缺口 | Broker/BoR、資料 rights、當日規則、真 Windows/XQ host 未驗 | R6 主線 TT-006/008/016 L643-L654；SST_PLP L592-L605 | 保持 OUT_OF_SCOPE/HOLD，不用文件或合成資料補洞 |

---

## 7. 功能與能力清單（functions）

### 7.1 金融 Product/domain 功能（AES 不取代）

1. **金融契約與正規化**：Instrument/MarketDate/Calendar/DatasetSHA/
   AllowedUse/RightsEpoch/KnownAt/AvailableAt/DecisionAsOf/ClosedAt/RuleSnapshotSHA/
   MethodVariant 等 typed inputs，及 R09→R00→OrderIntent→BrokerFact→BoR 鏈
   （`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L336-L340`）。
2. **五窄腰與領域物件**：`SQS_WEEKLY_DAILY_BIAS_PROFILE`、
   `SQS_MTF_RESPONSIBILITY_PROFILE`、`SQS_SCENARIO_PLAYBOOK_CONTRACT`、
   `SQS_PERFORMANCE_REVIEW_PROFILE`、`SQS_CONTROLLED_RSI_PROFILE`
   （`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L124-L134`）。
3. **研究真相到交易候选**：Sources/Rights/PIT→SWNDF/Method→Context/Universe→
   ICT/SMC Setup→Hypothesis/Scenario→NoTrade/ABSTAIN→R09→R00→bounded execution
   →R13 reconciliation→BoR→Replay→R16/R18（同檔 `L81-L120`）。
4. **Exact non-mergeable classes**：Computivity、method、setup、risk、human approval、
   order intent、submit attempt、broker ACK、fill、position、reconciled BoR、promotion
   各有獨立事件型別（同檔 `L122`）。
5. **風險/生存**：資本/權利/控制/責任 ruin 優先、吸收狀態不可被收益抵銷、
   VETO/ABSTAIN/NO_ORDER 合法（`R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md:L82-L91,L165`）。
6. **ECP 生命週期**：市場規則/Eligibility/PIT、Evidence Stack/Universe/Candidate、
   ICT price objects、Scenario/Trigger/Invalidation/Expiry、Independent Risk/Human、
   OrderIntent/ExecutionPlan、External facts/Reconciliation/BoR、Workflow/Recovery、
   Roles/SoD、Knowledge/Replay、Research/Backtest、Delivery/Rollback/Drift
   （R1 ECP DOC-00..18 標題與責任面；見 source-manifest 與 lane report）。

### 7.2 工程控制/研究功能（由 AES 全棧承接）

- **Goal/Plan/TASKS**：唯一 GoalCard + PlanRevision + dependency DAG；
- **Lane/Worktree/Delegation**：2–4 read-only lanes、disjoint scope、unique worktree、
  DispatchTicket、ExecutionGrant、LaneLease、DelegationReceipt；
- **Research/Knowledge/Evidence**：CKRS OutcomeContract、O0–O8 JIT DAG、exact-lexical
  ledgers、evidence axes、challenge、report audit、source manifest、delivery manifest；
- **Blueprint/Trace/Closure**：Blueprint Compiler（OIRP→SBB→AMBP 2.0→OpenSpec→ABAR）、
  RCC closure、TRC tool realization、DOP purpose routing；
- **JIT seven duties**：Context、Skill、Harness、Trajectory、ToolRealization、
  Verification、Evolution，exact-set、trigger-basis、INVOKED/NOT_TRIGGERED/BLOCKED/
  SKIPPED_BY_POLICY；
- **Toolchain/Admission**：r14 8 個 mandatory tools 的 pin/probe/consumer/rollback +
  SBB decision、same digest 雙消費（目標契約；本機實際 `aes loop audit` 的 TRC
  verdict 為 `FAIL_CLOSED`：全部 8 項 `TOOL_CONSUMER_RECEIPT_MISSING:T206` 與
  `TOOL_PROBE_REF_INVALID:missing`，見 `control/receipts/aes-loop-audit.json`）；
- **Effect/Recovery**：穩定 effect id、IN_FLIGHT/APPLIED/UNKNOWN/NOT_APPLIED、
  UNKNOWN reconcile、一次 NOT_APPLIED retry、max 3 rounds/2 strategies；
- **Review/Acceptance/Delivery**：RRR→ABAR→FSAR、fresh read-only reviewer、
  acceptance receipt、canonical manifest、handoff/readback/secret scan。

> **FACT / INFERENCE 分帳**：上述 AES 功能是掛載 AES 1.0.0 的 MASTER-BLUEPRINT 與
> runtime 所定義／本地實現的控制能力；本研究實際執行的是其中的 doctor、Goal/Plan import、
> Lane validation、CKRS JIT、lock binding、receipts/audit/manifest/push 等子集，
> **不是**全部 208 DAG/228 AC 的 SQS-THC 專案 runtime 驗收。

### 7.3 SWOF 八 Shared Ports（archive 功能需求）

`FACT`：八個 Port 的共同 envelope 最低欄位是 `SchemaID@Version, Producer, Consumer,
Scope, SourceSHA, RightsEpoch, KnownAt, Expiry, TypedResult, ProviderOFF`；沒有真
Consumer ACK 不稱 Bound；Port 不得變成金融准入 token 或第九通用授權 Port
（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L555-L572`）。
逐一需求為：

1. `SW-01 FinancialDecisionProjection`：去識別 decision 的 read-only projection，
   保留 `no_trade` 與 financial_decision_status；
2. `SW-02 CapabilityResultEnvelope`：工具/知識結果 envelope，含 citations、
   validation_scope、known_at；
3. `SW-03 BoundedTaskExchange`：task_id/origin/destination/action/deadline/budget，
   無新 issuer；
4. `SW-04 RiskSummaryProjection`：原 R09 veto 的只讀摘要；
5. `SW-05 ScreenObservationEnvelope`：FDA/XQ 只讀 screen observation/window/lease/route；
6. `SW-06 DomainOracleProjection`：Domain oracle/synthetic fixture 的 expected predicate；
7. `SW-07 ContractHandoffEnvelope`：PI/PD/admission handoff，`effect_prohibited` 必須保留；
8. `SW-08 ExternalFactProjection`：R13 合法已對帳 broker fact 的只讀投影。

每 port 至少要測 `field-missing / WrongProducer / WrongConsumer / RightsRevoked /
KnownAtFuture / SchemaDrift / ProviderOFF` 八類負例；失敗只降級 shared scope，
退回 `SQS_ONLY`（同檔 `L570`）。

### 7.4 FHS 七根依賴（archive 要移除、AES 要承接）

`FACT`：SST_PLP 明確把 FHS 的七根列為 `startup / build / CI / profile / runtime /
GENIE / DEV-admission`，並要求每條 edge 的退出程序包含
`SourceSHA→Config/AST/Alias/Symlink/RuntimeTrace 中活躍 HardEdge→ConsumerNeed→
NativeEquivalent+License/Version→OldReadOnly Shadow→SameScope POS+NEG+Stop→
Original Consumer ACK→受權切換→Grace Window→ProviderOFF 回退實測→去除受界硬依賴`
（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L360-L382`）。

---

## 8. 目標（goals）

### 8.1 可接受的成功狀態

| 層次 | 目標 | 可觀測判準 | 不可跨越 |
|---|---|---|---|
| G1 金融主權 | 保留 SQS-THC Financial Contract Kernel 單一真相 | 任何金融決策/風控/BoR 變更只有原 Owner/Writer；AES 只讀投影 | 不以 AES/CKRS receipt 取代 Financial truth |
| G2 研究可回讀 | 所有主張有 locator、來源 hash、反證與限制 | report-audit、source-manifest、evidence ledger、manifest verify | 不把檢索 hit 當語義 PASS |
| G3 工程可執行 | Goal→Plan→Grant→Effect→Accept 可重播 | PlanRevision/grant/lease/acceptance receipts；effect state machine | 不越 scope、不重置 UNKNOWN、不繞 grant |
| G4 薄與可逆 | 移除 FHS 通用 HARD，保留 `SQS_ONLY` | FHS/GENIE OFF smoke 下離線研究可行；受影重評；LastGood/rollback | 不用第二 runtime/queue/daemon |
| G5 安全 | fail-closed、NoTrade/ABSTAIN、live broker zero permit | negative tests 覆蓋 fake grant、future data、R09 override、broker submit | 不以 alpha/獲利/多數票改寫 |
| G6 真實聲稱 | 按 L0–L5 標示 achieved level | 報告與 receipts 無越級宣稱 | 無真 host/資料/broker raw 不宣 L4/L5 |

### 8.2 可量化／可查核的成果

- 487 檔來源的 inventory / SHA / duplicate map 完成；
- CKRS 12 維度全部覆蓋、至少 18 個有效 material locator（strict audit threshold：
  min_locators 12、min_sources 3、source coverage ≥0.25；本報告以全 487 檔附錄超過）；
- 3 條來源 lane + 1 條 verifier lane 全有輸出與 commit；
- 至少 8 條 FHS 七根/需求映射、8 個 SWOF Ports 映射、18 條 REQ 覆蓋；
- AES/CKRS structure gates：doctor、Goal/Plan import、Lane validation、JIT COMPLETE、
  report-audit ok、ledger-summary ok、manifest verify ok、bind-ckrs-v050 ok、
  activation/grant receipts、GitHub remote readback；
- 所有 final claims 有 `FACT/INFERENCE/HOLD` 與 evidence table。

---

## 9. 技術選型與架構鑑定（comparison）

### 9.1 三來源技術選型的共同分母

| 層 | 三來源的共同選擇 | 應拒絕的替代 | 證據 |
|---|---|---|---|
| Financial Truth | TW-ICT FSDT kernel / SQS 五 Kernel 保留 | 第二 Finance SSOT、模型/memory 升格為 truth | R1 DOC-00 L140；R2 必須涵蓋 L50-L71；R6 主線 L66-L69 |
| 時間/PIT | Five Clocks、event/observed/known/decision/closed；Rights/RuleSnapshot | file mtime 當 known_at、current rule 改過去 | R6 主線 L174；SST_PLP L340；R1 FSDT DOC-12 L113 |
| 編排 | Native-first、薄控制、必要才 Kanban/Delegation/Swarm | 新建第四 runtime/雙 dispatcher、Temporal/LangGraph/CrewAI 成為核心 | SST_PLP L363-L382、L516；R2 交叉鑑定 L68-L119；AES MASTER §2/§4 |
| 工具 | Ports/Adapters + selected reuse + exact pin/license/probe/exit | 以工具名/人氣/版本頁面當 admission；重型 OSS 全安裝 | SST_PLP L497-L546；R2 必須涵蓋 C8；AES TRC |
| 研究/知識 | Locator/hash/provenance/derived-only；No source no norm | RAG/memory「補完」後取得 authority；無字面/行號 | R6 主線 TT-014 L651；CKRS 0.7.0；R1 DOC-00 L140 |
| 世界效果 | Typed effect + bounded token + readback/rollback；live write DENY | GUI click 當 broker fill、未知 effect 盲重試、模型自核准 | SST_PLP L574-L590；AES EffectAttempt；R6 主線 L122 |
| 角色/治理 | 明分 R00/R09/R16/R18；SoD；同一模型切角色非獨立 | 77 EX 當真 77 agents、同一 Human 假裝兩 checker | R6 主線 L65-L69,L351-L352；SST_PLP L74 |

### 9.1A R1 現行工程/ECP 的具體落地約束（lane-l1 整合）

- **R1 的正式主體**：SQS 是上位產品家族與 conformance authority，SQS-THC 是
  本輪唯一建置／驗收／交付主體；最新 2026-08-27 ECP 定義其為
  `TradingExecutionControlPack`，服務每週／每日台股當沖技術操盤鏈，ICT-first、
  SMC 僅輔助、TWSE/TPEx 在地化，而不是 generic Agent OS 或 autonomous robot
  （`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md:L14-L24,L620-L624`）。
- **安全起點**：`RADAR_ONLY`、`broker_write_enabled=false`、
  `autonomous_order_submission=false`、`HITL MANDATORY`、`external_actions OFF`、
  `live_status BLOCKED`；ECP ProductMode 將 RESEARCH/PAPER/SHADOW 的 material
  broker effect 都限 0，`LIVE_ASSISTED` 也 `BLOCKED_CURRENTLY`
  （`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L73-L82`；
  `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L407-L440`）。
- **資料/技術選型**：Windows-first、single-workstation、local-first；
  Parquet 作 immutable/versioned columnar artifact，DuckDB 只作 local analytical/
  parity engine 且不持有 active pointer，SQLite 作 metadata/receipt/catalog
  generated view，Git 保存 source/config/schema/diff evidence
  （`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L621-L643,L705-L713`）。
  Knowledge SSOT 是 approved prose/versioned contract/canonical source，
  chunk/embedding/index/graph/summary/memory/cache 都只是可重建 projection，
  並以 lexical-first、SQLite FTS5 作本地 exact-bearing baseline
  （`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L74-L80,L256-L260,L295-L299`）。
- **工具/權限**：工具治理分 Visibility/Selection/Admission/Execution 四軸；
  預設 `DEFAULT_DENY`，只有具 time-bounded `PermissionGrant`、capability/path/
  network/process/secret class/side-effect scope 才能執行；secret 以 SecretRef
  表示且不回顯原值（`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-06_2026-08-04_r2.md:L391-L427`）。
- **執行真相**：Execution truth 只來自 external broker/clearing facts；
  OrderIntent/SubmitAttemptReceipt/BrokerAck/ExecutionEvent/Fill/Projection/
  ReconciliationDecision 分層，timeout=UNKNOWN，事件 append-only，未對帳不得盲重試
  （`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md:L755-L811`）。

### 9.2 候選架構比較

| 方案 | 優點 | 致命風險 | 本研究裁決 |
|---|---|---|---|
| A. 照 R6 完整重建 SWOF/PIPD/SF-EELS Shared Fabric | 需求極完整、反例豐富、法位嚴格 | 巨大複雜度、無真 repo/runtime、FHS/PIPD 自身尚未可行、可能第二控制面 | **不採用為實作基座**；只作為需求與 acceptance 語料 |
| B. 原樣沿用 Hermes/Spartoi/各 AgentOS 三套 | 現有設計豐富、可重用角色/方法 | 三度控制面、Gate/Phase 分叉、工具表多份、重疊實作 | **不採用平行施工**；只可 bounded adapter/donor |
| C. 以 AES 1.0.0 作薄控制面，原 FSDT/SQS 保留，CKRS 做證據平面 | native-first、單 writer、JIT DAG、receipt/effect/lease 完整；可本地驗證 | 若權威界面沒切清楚會與 HGK/金融 Owner 衝突；AES local receipt 非 host/production | **推薦主案**，邊界限於研究/工程 execution control |
| D. 直接以 AES/CKRS 取代全部 SQS 文件/金融 kernel | 表面最簡單 | 直接破壞 Financial Truth、R09/R13、PIT/規則；不可接受 | **拒絕** |

### 9.3 AES 全棧分配的目標架構

```text
單一 Owner / 原金融 Owner
  ├─ SQS-THC 金融 Product/Domain（單一 Financial Writer）
  │    └─ src/kernel/fsdt / temporal / knowledge / harness / capability
  ├─ 原治理/控制邊界（HGK / 原 PolicyEpoch / Owner 決策）— 不被 AES 取代
  └─ Native Codex（唯一 scheduler）
       └─ AES 1.0.0 thin control plane
            ├─ GoalBinding → PlanRevision(CAS) → LaneMatrix → HostReceipt
            ├─ DispatchTicket / ExecutionGrant / LaneLease / EffectAttempt
            ├─ PA Blueprint Compiler（OIRP→SBB→AMBP→OpenSpec→ABAR）
            ├─ PA FDE Stack（RCA→Execute→Assure→Deliver）
            ├─ CKRS 0.7.0（Research brief/JIT O0–O8、search、evidence/challenge、manifest）
            └─ TRC / RCC / DOP / EDC/EDL / RoundGuard / FSOC-Oracle-FSAR
```

`INFERENCE`：這個架構把 FHS 的七根換成 AES 的 native control/effect/review/TRC，
把 SWOF 八 Ports 換成 AES/CKRS 的 read-only evidence、handoff、bounded task、
oracle 與 manifest；同時保留金融 Kernel、R09/R00/R13 與 HGK 正式治理。

---

## 10. 交叉比對：SWOF/FHS → AES 全棧取代（comparison）

### 10.1 取代原則

1. **不把 SWOF/FHS 當既有可運行組件**：來源只到 `DESIGN_CANDIDATE`，且 SST_PLP
   要求 `GENIE_OFF+FHS_GENERAL_OFF+SWOF_OFF` 可運作（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`）。
2. **只取代工程功能，不取代金融/世界權威**：
   AES 接管研究、需求、計畫、派送、工具、驗證、handoff、效果治理；
   SQS kernel、原 R09/R00/R13/R16/R18 保留。
3. **以 contract 而非名稱取代**：每一條需求要有 schema、producer/consumer、POS/NEG、
   ProviderOFF、owner/reader、first-fail、rollback；不以「AES 有這個詞」當完成。
4. **以 L3 receipts 取代聲稱**：本輪有 local structural checks；L4 runtime/語義與
   L5 production 必須後續真 raw/獨立 checker。

### 10.2 FHS 七根 → AES 對應（摘要）

| FHS root | AES 取代 | 保留之負例 |
|---|---|---|
| startup | Native Codex Goal + AES GoalCard + CKRS brief | FHS 缺失不得阻斷離線研究；host capability 缺失要真標 HOST_PENDING |
| build | Git/Python + AES TRC 8 mandatory tools | 無 SHA/probe/consumer 不可宣 qualified |
| CI | Verification JIT + Acceptance/Reviewer receipt + CKRS report-audit | CI Green/self-check 不可冒充 R16 或 ACCEPTED |
| profile | LaneMatrix + bounded native subagents + disjoint worktree | profile 名稱 risk 無 R09 權；越 scope → DENY |
| runtime | Native scheduler + AES state ledger + CKRS JIT dynamic DAG | 雙 dispatcher、UNKNOWN 盲重試、越界子代理 fail |
| GENIE | CKRS read-only evidence/handoff + AES providerOFF/optional ports | Port 不得變硬依賴或新增 Issuer；SQS_ONLY 必可運作 |
| DEV-admission | PlanRevision/Grant/Lease/Effect readback | 無 grant/授權過期/plan drift 不可寫 |

完整逐項矩陣見 `replacement/sw-of-fhs-to-aes-matrix.md`。

### 10.3 SWOF 八 Ports → AES 對應（摘要）

| Port | AES/CKRS 承載 | 不取代／限制 |
|---|---|---|
| SW-01 decision projection | CKRS report + evidence ledger + manifest/handoff | 只讀，不回寫 Financial Truth；NoTrade 保持 |
| SW-02 capability result | AES TRC realization receipt + CKRS evidence/challenge result | citations/tool receipt 不是金融 oracle |
| SW-03 bounded task | AES DispatchTicket/DelegationReceipt/LaneLease/budget | 無新 issuer；broker submit 永遠 DENY |
| SW-04 risk summary | 只讀保存原 R09 veto evidence 的 scope/constraint card | AES 不可生成/解除 R09 veto |
| SW-05 screen observation | CKRS operator-fed intake（明標非直接抓取）；真 GUI raw 才另驗 | UI ACK 非 BrokerFill，FDA/HITL 不放寬 |
| SW-06 domain oracle | CKRS evidence/challenge + AES acceptance/oracle digests | synthetic/mock 不是 R16 qualified |
| SW-07 contract handoff | AES GoalBinding/PlanRevision/activation/CKRS binding/DeliveryManifest | handoff 不是 execution permit |
| SW-08 external fact projection | 只收錄已授權的 read-only raw hash/locator；否則 HOLD/OUT_OF_SCOPE | 不在 AES 重建 R13 broker fact |

### 10.4 交叉鑑定評分（滿分 5，越高越成熟；本研究評分）

| 能力 | R6 文件成熟 | R1 文件/現行 | AES 1.0.0 掛載 | 鑑定 |
|---|---:|---:|---:|---|
| 原意/需求完整性 | 5 | 4 | 4 | 以 R6 文檔覆蓋最高，但需求母數未全語義 closure |
| 金融 domain 契約 | 4 | 5 | 1（唯讀邊界） | FSDT/R1 為主，AES 不得取代 |
| 工程控制/delivery | 4（design） | 3（doc claims） | 4（local tested） | AES 1.0.0 取代 FHS/SWOF 工程側最合適 |
| 工具/版本 admission | 3 | 3 | 4 | TRC + r14 8 active；仍需 SQS 真環境 late binding |
| 證據/反證/claim ceiling | 5 | 4 | 4 | R6/CKRS 強；仍需真 semantic/runtime checker |
| 真 runtime/世界效果 | 1 | 2（歷史 snapshot） | 2（local structural） | 本研究未達 L4/L5；不得 production |

---

## 11. 反證與衝突（counterevidence）

### 11.1 對主要命題的反查

1. **反查「SWOF/FHS 已可行」**：
   - R6 主藍圖 claim ceiling 是 `DESIGN_DRAFT_AUTHOR_STATIC_CHECK`、owner/ repo/
     checker 均 UNBOUND/NOT_AVAILABLE（`...SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L3-L18`）；
   - SWOF SPEC_LEDGER 明文不是 PI_READY/PD_REPO_BOUND/LIVE/PRODUCTION，所有 TEST
     是待執行 oracle（`...SPEC_LEDGER_DELIVER_r2.md:L28-L30`）；
   - 十問 `owner_resolution_coverage=0/50`、REPO_NOT_BOUND（`...整合校正十問.md:L56,L66,L104-L121,L563`）；
   - 最新 SST_PLP 仍 `claim_ceiling: AUTHOR_DESIGN_ONLY`、`repo_binding: REPO_UNBOUND`、
     `fin_order: DENY`（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L32`）。
   **反查結論：命題被強力反證；不可稱 SWOF/FHS 已可行。**

2. **反查「AES/CKRS 已被歷史語料採用」**：
   - inventory keyword totals：`CKRS`/`AES-CKRS`/`PA-ASES` 各 0；`AES` 30 次且
     多為零散；FHS 54 次集中 SST_PLP；因此不是歷史 decision；
   **反查結論：AES 取代是本輪新映射，需 Owner 正式變更/WorkOrder。**

3. **反查「AES 應取代所有 SQS-THC」**：
   - R1 DOC-00 非目標：第二 Financial Kernel 禁止、Hermes memory 非 control truth、
     XQ UI/log 非 BoR（`...DOC-00...:L140`）；
   - FSDT DOC-01 survival 先於收益（`...DOC-01...:L82-L91,L165`）；
   - SST_PLP 明文保留五 Kernel 金融產品、`src/kernel/fsdt` 首批不改（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68,L594-L618`）。
   **反查結論：只能取代工程基座/控制面需求；不可取代金融 Kernel/R09/R13。**

4. **反查「AES loop audit 已 PASS」**：
   - 本研究實跑掛載版 `aes loop audit --root <plugin runtime>`，結果為 `FAIL_CLOSED`；
     原因包括 packaged runtime 缺 TRC probe/consumer、JIT decisions、EDL report 與
     FSOC trust-anchor evidence（見 `control/receipts/aes-loop-audit.json`）；
   - 因此不能把 AES 全棧 LOOP 說成 integrated PASS；本研究改為明示列出各項成功
     receipt 與這個失敗項，並以 CKRS O0–O8 動態 DAG 作研究 LOOP。
   **反查結論：不造假修補；`aes loop audit = FAIL_CLOSED` 保留為限制。**

5. **反查「R1 文件/Repo 的歷史 PASS 就是本次 PASS」**：
   - R1 DOC-00 自己明言正文生成與 runtime/paper/shadow/live 不同，並自標
     `runtime NOT_RUN`/`live BLOCKED`/`independent re-audit NOT_RUN`
     （`...DOC-00...:L71` 及 frontmatter）；
   - SST_PLP L598-L603 對 repo 的敘述是 `REPO_OBSERVED`，不是本機或今日合格。
   **反查結論：本次不重複宣稱歷史 runtime PASS。**

### 11.2 主要矛盾與未決衝突

| 衝突 | 來源 A | 來源 B | 本研究處理 |
|---|---|---|---|
| 誰是最終治理面？ | R6/SQS README 的 HGK sole governance / 原金融 Owner | R6 SST_PLP 要求 Hermes native-first、移除 FHS hard、AES thin control | 將 AES 限定為研究/工程 execution control；HGK/金融 Owner 仍是最終 normative/release/domain authority；需 Owner CR |
| PIPD 全量 vs 薄原生 MVP | SWOF PIPD 62 CH、雙閉環、SourceFreeze/PD late binding | SST PLP RC18「重型治理壓垮 MVP」、R2 反過度工程 | 保 PIPD 需求為 source，不把其全部實作為前置；以 purpose routing 做 scoped gate |
| 8 Shared Ports vs 零硬依賴 | SWOF Shared Fabric 全面接線 | SST PLP `GENIE_OFF/FHS_GENERAL_OFF/SWOF_OFF` 仍可用 | Ports 全改 optional read-only contracts；SQS_ONLY 為第一等模式 |
| AES `TEST_ENV_ONLY` vs 用戶要完整交付 | AES doctor/activation 是 local receipts | 用户要求完整可用報告與可後續開發 | 交付「可用研究/工程規劃 + 可重跑 receipts」；不冒充 production/runtime |
| 199/231 分母 vs 不建 microservices | R6 主線保留 denominator | 同檔非目標禁止 199 microservices | 分母作 traceability，不是服務數；implement 薄 contracts + selected tools |
| FHS only 54 hits vs 需大篇幅取代 | R6 大部分沒有 FHS | SST_PLP 是新主線 | FHS 是後期才明確化的概念；本研究不捏造早期原文，明確按 SST_PLP 行號映射 |
| Five Clocks 多版本並存 | SQS DOC-02 用 event/exchange/ingest/decision/effective；DOC-03 用 event_at/published_at/available_at/observed_at/decision_at；ECP DOC-09 又列 event_at/effective_at/known_at/received_at/asof_at | 最新 ECP DOC-03 指定 FSDT DOC-06 為 canonical clock owner，使用 `event_time / observed_at / technical_ready_at / authorized_available_at / decision_time`（order_time 只作執行邊界） | **HOLD/TT**：AES adapter 不得自猜欄位；必須 explicit alias/version mapping、UNKNOWN 保留、fail-closed；需 FSDT owner 正式裁決 (`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md:L443-L488`；`R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L396-L436`) |
| SWOF 在 R1 的真實角色 vs R6 巨大 Fabric | R1 SWOF 只以 `SWOF_ECP_SKILLS_PLUGIN/GRP-00..09` 控制/路由/skill policy/session 介面出現，不成第二金融/ICT truth | R6 SWOF 設計包含 SWNDF/MS-CEP/DCCF/FAR/MARCA/TQAEP | **INFERENCE**：R1 支持「SWOF 是控制插件角色」，故 AES 取代此控制插件最直接；R6 其餘 Shared Fabric 需求只作 design obligations，未落地 |
| ECP-5 projection vs ECP-6 operational authority | ECP 討論-5 自限 ECP 是 projection，不是第二套 canonical truth；ECP 討論-6 依賴 SWOF lineage 想把 ECP 升為唯一 operational execution authority（`COUNT(ACTIVE_OPERATIONAL_CONTROL)==1`） | R1 正式 ECP DOC-01（2026-08-27）仍 `independent_reaudit_status: NOT_EXECUTED`、`claim_ceiling: STATIC_FORMAL_BODY` | **HOLD**：ECP/RBWI/AES 的 operational authority 界面須由 Owner 裁決；本報告不把討論-6 當 accepted cutover，也不把 SWOF 當已可行依賴 |
| 「五窄腰」名稱與清單 | R2 全文沒有 literal「五窄腰」；只有較晚 R6 design candidate 出現 | R6 DOC-00 列 `RegimeContext→SetupQualification→TradeHypothesis→RiskVeto/HumanApproval→OrderIntent`；DOC-16 列 `FinancialSpec/MethodVariant/RiskAuthorization/ExecutionEffect/Evidence-BoR` | **GAP-HOLD**：保留「五個關鍵金融邊界各有唯一 writer」的原則，但不宣 R2 已定 exact list；需 Owner 關閉 (`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md:L5231`；`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16.md:L12217`) |
| FHS「五 Seam」vs「七根」 | SST_PLP 主文列 FHS 七根：startup/build/CI/profile/runtime/GENIE/DEV-admission（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L370-L382`） | 同 r2 證據附錄 PLP-12 寫「FHS 五 Seam、GENIE Consumer」（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L1749`） | **GAP-HOLD**：主映射採最新主文七根，但不聲稱五/七為同一軸；列 ConflictLedger 待 Owner/Reader 裁決 |

---

## 12. 取捨（tradeoffs）

1. **完整性 vs 可施工性**：SWOF 追求全量 207/243 文件、199 實體、八 Ports、
   62 CH；這帶來高 traceability，但若全部落成 runtime 即 P10「治理壓垮 MVP」。
   AES thin control plane 的取捨是用 closed receipt/最小必要 gate 換取可施工，
   代價是不能宣稱 PIPD 全部義務已完行；必須明列 HOLD。
2. **Native-first vs 自建平台**：使用 Native Codex/Goal/Plan/subagent/worktree，
   可避免第四 runtime 與雙 dispatcher；代價是 host 能力限制（本次無 native Plan，
   只能 portable ExecPlan fallback）及 receipt 非 host attestation。
3. **單一 Main writer vs 並行速度**：Main 唯一 canonical writer 與 disjoint lanes
   換來低衝突與可追溯；代價是 3 條 lane 研究後仍需 Main 整合、耗時較長。
4. **Claim ceiling vs 交付數量**：本報告有完整 487 檔 inventory 與多份 receipts，
   但若把 L1/L3 冒充 L4/L5 會製造假安全；取捨是保留 `TEST_ENV_ONLY` 與
   `FAIL_CLOSED` 的負面事實。
5. **AES 取代 SWOF/FHS vs 原金融 Kernel**：以 AES 接管工程基座可移除 FHS hard，
   但 AES 的 control ledger 不能成為第二金融真相；代價是需維持兩套授權界面並
   以 explicit handoff/digest 對接。
6. **檔案全量掃描 vs 語義深讀**：253MB/1.68M 行無法在單次報告逐句重印；本研究
   用全量 metadata + 14 query ledgers + 核心文檔深讀 + 3 lanes；代價是未宣稱
   487/487 逐行語義 verified。

---

## 13. 建議：後續可執行路線（recommendation）

### 13.1 架構建議（建議採納主案）

採納「**SQS-THC 金融 Domain 不變 + AES 1.0.0 工程控制薄面 + CKRS 0.7.0 證據平面**」，
不採納 SWOF/FHS 全量重建，也不採納三套 AgentOS 平行施工。

### 13.2 遷移 Wave（建議，不宣已執行）

| Wave | 內容 | Exit gate / receipt | 不可越界 |
|---|---|---|---|
| W0 法位/邊界 freeze | 由 Owner 確認 AES 只是研究/工程控制；HGK 仍是正式治理；`src/kernel/fsdt` 只讀 | Owner CR/WorkOrder + repo HEAD/ACL/PolicyEpoch | 不在研究報告內自簽正式採用 |
| W1 AES thin control MVP | GoalCard/PlanRevision/LaneMatrix/HostReceipt/CKRS brief/JIT；Main 單 writer | AES plan import/lanes validate/CKRS O7-O8 + manifest | 不建第二 runtime/queue；不宣 native Plan E2E |
| W2 七根 FHS Exit | startup/build/CI/profile/runtime/GENIE/DEV-admission 轉成 AES contracts，補 `FHS_OFF/GENIE_OFF/SQS_ONLY` 負例 | 每根有 SameScope POS/NEG/Stop/ProviderOFF readback | 真 hard call 未合法替代者保持 scoped HOLD |
| W3 八 Port 對接 | SW-02/03/06/07 先做 read-only/envelope；再 SW-01/04/05；SW-08 只收錄外部事實 | 每 Port schema、producer/consumer、8 類負例 | 不新增 Issuer、不回寫 Financial Truth、不自證 R09/R13 |
| W4 工具與 SBB/TRC | 8 mandatory tools + 原 54/440/513 逐 ID disposition；same-digest consumer | r14 toolchain probes/consumer/rollback；TRC verify | 不以 alias/名稱覆蓋 HARD；不未授權安裝 |
| W5 Repo late binding | 真 Host/Repo/Windows/Build 探針、affected-only patch、rollback | actual HEAD/ACL/preimage/TestRaw/fresh reviewer | 不 direct write production/broker；不改歷史 evidence |
| W6 獨立驗收與 production gate | 外部 reviewer、真資料權利/規則、L4 runtime、rollback drill | 外部 signed acceptance、host/raw、production change | 本研究不宣 W6 完成 |

### 13.3 後續工程 backlog（優先序）

1. 把本報告 `REQ-01..22` 轉成 AES Blueprint Compiler 的來源化 REQ→AC→oracle，
   保留 R6 原 denominator 的 parent lineage，不壓平。
2. 為 FHS 七根各建 positive/negative fixture；至少 `FHS_OFF` startup 研究 smoke、
   fake grant NEG、future data NEG、unknown effect reconcile、R09 veto override NEG。
3. 先做 CKRS evidence-r5-verify/RS 後的 semantic alignment 流程；本輪 evidence-verify
   material claims 僅作示範，不可宣全面 semantic verified。
4. Owner 裁決 Q01–Q03/H01–H12 與 TT-002/006/007/008/009/015/016；由具權
   Original Reader 簽署各項 `affected-only` closure。
5. 建 FHS Exit 的 AST/config/runtime trace 掃描器，不能只用 grep；驗證 transitive
   aliases/symlinks/import edges。
6. 若要把 AES loop audit 從 `FAIL_CLOSED` 轉為 pass，需從完整 AES release
   bundle（含 r14 evidence/toolchain probes/trust anchor）重掛；本 plugin cache
   目前缺那些 packaged receipts，不能用 placeholder 補。

---

## 14. 限制（limitations）

1. **來源範圍限制**：只讀三個授權歷史資料庫；沒有外部 web、真券商、真 XQ/FDA、
   真當日市場資料或生產系統。
2. **深讀 vs 物理掃描**：487 檔全量 metadata/hash/keyword 完成；但 253MB/1.68M lines
   不可能在本回合一字不漏逐句語義驗收；深讀集中高權威文檔、P0/P1/主藍圖與
   各 lane 核心文件。
3. **author-side / design-only**：R1/R6 多數文件是作者側設計或 r2/r3 重寫，自標
   `runtime NOT_RUN`/`live BLOCKED`/`checker ABSENT`；本研究不把它們升格真 PASS。
4. **host / production 限制**：host receipt 是 caller tool + LOCAL_PROCESS_PROBE，
   `host_authenticity_verified=false`；native Plan 不存在（portable ExecPlan fallback
   為 LIMITED）；AES loop audit packaged runtime FAIL_CLOSED；local receipts
   全部 `TEST_ENV_ONLY`。
5. **主板 A054 代理限制**：大 writer 是 Main；subagents 只寫 lane 分支，最終整合與
   push 由 Main 做。獨立 verifier 是 fresh context 的內部 lane，仍不是外部簽章。
6. **AES/CKRS 對歷史採納**：三來源沒有 AES/CKRS 的歷史採用紀錄；SWOF/FHS→AES
   是本研究新映射，不是歷史 approved architecture。
7. **未決金融/治理**：R09/R00/R13/R16/R18、PIPD canonical、Owner Q01–Q03/H01–H12、
   repo/rights/production 等皆未在此授權解決，保持 HOLD。

---

## 15. 證據索引與 claim table（evidence）

機器可驗 explicit locator 示例（相對於授權來源根目錄 `source/歷史資料庫`）：
`file:【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:68`。
本報告其餘人類可讀 locator 採 `R#/<relpath>:Lx-Ly` 形式，並由
`evidence/locator-validation.json` 再做一次檔名/行號範圍檢查。

> 以下為核心 material claims（非全部）；完整 locator 驗證見
> `evidence/locator-validation.json`，來源 manifest 見 `ckrs/source-manifest.json`，
> 並行 lane 證據見 `lanes/`。每條短引均為來源原文片段，僅作定位，不取代完整上下文。

| Claim ID | 層級 | 主張 | 精確 locator | 短引 / 證據 |
|---|---|---|---|---|
| C01 | FACT | SWOF 主線把 SQS-THC 定唯一金融產品，否定第二 Product/SSOT | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L66-L69` | 「以 `SQS-THC` 作唯一金融產品……非目標：建立新交易 SSOT／第二 Risk Governor」 |
| C02 | FACT | SWOF 主藍圖是 design candidate，owner/repo/checker 未綁 | `R6_SWOF_ARCHIVE/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L3-L18` | `claim_ceiling: DESIGN_DRAFT_AUTHOR_STATIC_CHECK`、`owner_approval: UNBOUND`、`checker_execution_receipt: NOT_AVAILABLE` |
| C03 | FACT | SST_PLP 最新設計命題要求拆 FHS 通用硬依賴且三 OFF 仍可用 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68` | 「逐步拆除 FHS 通用工程硬依賴；讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」 |
| C04 | FACT | SST_PLP FHS 七根與退出程序 | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L370-L382` | 「startup/build/CI/profile/runtime/GENIE/DEV-admission」「Original Consumer ACK→…→ProviderOFF 回退實測」 |
| C05 | FACT | SWOF SPEC_LEDGER 自限不是 PI_READY/PD_REPO_BOUND/LIVE | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L28-L30` | 「不是逐個來源 atomic clause 已獲真正獨立驗收的 PI_READY，亦不是 PD_REPO_BOUND、LIVE、PRODUCTION」 |
| C06 | FACT | 十問 Owner resolution 0/50，Repo 未綁 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG｜整合校正十問.md:L56,L66,L104-L121,L563` | `owner_resolution_coverage=0/50`、`REPO_NOT_BOUND` |
| C07 | FACT | 18 個 TT 中多項 OPEN/BLOCKED，缺真 raw 不得 production | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L634-L657` | 「TT-002…OPEN」「TT-016…BLOCKED」「不能宣稱生產就緒」 |
| C08 | FACT | 八 SWOF Ports 最低 envelope、禁成金融 token | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L555-L572` | `SchemaID@Version,Producer,Consumer,Scope,SourceSHA,RightsEpoch,KnownAt,Expiry,TypedResult,ProviderOFF` |
| C09 | FACT | 交易真相 types 不可合併 | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L122` | `Computed≠ObservedMethod≠QualifiedSetup≠RiskAuthorized≠HumanApproved≠…ReconciledBoR` |
| C10 | FACT | SQS-THC 非目標禁止第二 Financial Kernel、memory control truth、UI BoR | `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140` | 「不得建立第二個 Financial Kernel；把 Hermes memory 當 control truth；把 XQ UI／log 當 Execution Book of Record」 |
| C11 | FACT | FSDT 生存先於收益，收益不能抵銷吸收狀態 | `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md:L82-L91,L165` | 「收益不能抵銷吸收狀態」「生存條件先於收益條件，且不可被加權抵銷」 |
| C12 | FACT | FSDT DOC-12 要求 event/observed/known/decision/effective clocks | `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-12_2026-07-31_r3.md:L113` | 「保留 event/observed/known/decision/effective clocks 與 rights」 |
| C13 | FACT | R2 must-cover 八問 + C1..C8 防降級/防過度工程 | `R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md:L58-L84` | 「Why/Who owns truth/What/How/Failure/Evidence/Change/Consumer」「ANTI_OVERENGINEERING_LOCKED」 |
| C14 | FACT | 三組整合平行施工會重疊控制面/Gate/工具表 | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md:L22-L68` | 「同一控制面被三度描述、Gate／Phase 命名分叉、工具決策表多份化…」 |
| C15 | FACT | P0-CIP 明列原痛點：規格壓平、工具奪權、第二 truth、Paper/CI/hash 誤升格 | `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md:L80` | 「規格壓平、工具奪權、第二 truth、金融時間/風險語義遺失、Paper/CI/hash 被誤升格」 |
| C16 | FACT | SST_PLP broker_live_submit 零正例、GUI ACK 非 Fill | `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L586-L588` | 「broker_live_submit 禁建任何 Token／Connector」「GUI ACK 冒 Fill → BROKER_FACT_MISSING」 |
| C17 | FACT | AES 1.0.0 已封裝並通過 doctor 結構檢查；本機 loop audit FAIL_CLOSED，未見本輪測試 receipt | `control/receipts/aes-version.json`；`control/receipts/aes-doctor.json`；`control/receipts/aes-loop-audit.json` | AES `1.0.0`/`2026.12.23-r14`、doctor ok；loop audit `FAIL_CLOSED`（packaged evidence 缺） |
| C18 | FACT | 三來源沒有 CKRS/AES-CKRS/PA-ASES 採納紀錄 | `evidence/corpus-map.md` keyword totals | `CKRS 0`、`AES-CKRS 0`、`PA-ASES 0`；`AES 30`（零散） |
| C19 | FACT | R1 多份文件 Five Clocks 欄位互相衝突，最新 ECP 指定 FSDT DOC-06 canonical | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md:L443-L488`；`R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L396-L436` | `event_time / observed_at / technical_ready_at / authorized_available_at / decision_time`；尚需 owner 裁決 |
| C20 | FACT | R1 SWOF 僅為控制/路由/skills plugin 角色，非金融真相 | `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-04_2026-08-27_r2.md:L105-L119,L1701-L1712` | `SWOF_ECP_SKILLS_PLUGIN／GRP-00..09`；不成第二 Trading/Financial/ICT truth |
| C21 | FACT | R2 把 SQS-THC 定位首發第一方 reference distribution，四層 owner 分離 | `R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L203-L237` | `role: INITIAL_FIRST_PARTY_REFERENCE_DISTRIBUTION` |
| C22 | FACT | 輕治理只保留必要權威邊界與 5 個唯一治理工件，其他矩陣是 derived views | `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L47-L86,L282-L345` | 「保留必要治理，刪除治理副本；保留能力，刪除重複控制面」 |
| C23 | FACT | ECP-5 自限 projection，ECP-6 提議依 SWOF lineage 升 operational authority，R1 正式 ECP 仍未獨立 re-audit | `R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md:L122-L164`；`R2_DESIGN_INTENT/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md:L565-L644`；`R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md:L1-L43` | 「ECP 是 projection」「COUNT(ACTIVE_OPERATIONAL_CONTROL) == 1」「independent_reaudit_status: NOT_EXECUTED」 |
| C24 | FACT | R2 無 literal 五窄腰；R6 DOC-00 與 DOC-16 列法不同 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md:L5231`；`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16.md:L12217` | R6 DOC-00 五步流程 vs DOC-16 五個 owner-level 物件 → HOLD |
| C25 | FACT | 47/50 Owner 決策未簽，只有 D-033/D-044/D-075 三條 locked；Q08 SWOF 共用屬 OWNER_APPROVAL_REQUIRED | `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md:L26,L46` | `DESIGN_RESEARCH_ONLY`、`Owner approvals=0/47` |
| C26 | FACT | 金融事實唯一 canonical writer 是 source-resolved `src/kernel/fsdt`；HGK/PIPD/Fabric/SWOF 投影不得再主寫金融真理 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md:L304-L338` | 「金融事實之唯一 canonical writer 屬 SQS Finance Domain／source-resolved `src/kernel/fsdt`」 |
| C27 | FACT | SWOF Shared Fabric 邊界只有 read-only ports，只寫本地設計/觀測 receipt，不是世界效果 | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L110-L129` | 「唯一允許的效力是『寫入本地設計／觀測 receipt』，不是世界效果」 |
| C28 | FACT | PI/PD late binding 對 SWOF_SQS-THC 實測為 NOT_BOUND/NOT_RUN_DESIGN_ONLY；PD-10 皆 NOT_ADMITTED_DESIGN_ONLY | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md:L344-L366,L874-L896` | 「PD-10 決策只能 `NOT_ADMITTED_DESIGN_ONLY`」 |
| C29 | FACT | 六 Receiver signed challenge 只確認 candidate bytes，不授予 R00/R16/R18；BASE18 全 ASSET_NOT_BOUND/HOLD | `R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md:L35-L90`；`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md:L39-L121,L1324-L1354` | 「ACK 只確認收到同一 candidate bytes，不授予 R00 金融批准、R16 獨立驗收或 R18 發布」 |
| C30 | L3 | C10 evidence-verify 示範：單一 material claim 四軸為 VERIFIED | `ckrs/verification/c10/evidence-result.json`；`ckrs/evidence-ledger.md` | `VERIFIED`（僅 C10；semantic=`DECLARED_QUOTE_BOUND`、challenge=`RESISTED` 掃 2 候選、research_status=`BLOCKED` because no memory/web） |

> 限制：C01–C16、C19–C29（除 C17/C18/C30）為 corpus-internal 文件事實（L1/L2）；C17–C18、C30 為本次工具/掃描事實（L3）。
> 沒有任何 Cxx 宣稱 L4/L5。

> 引用縮寫圖例：本報告少數表格內使用 `R6 主線`＝
> `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md`；
> `R6 SPEC_LEDGER`＝
> `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md`；
> `SST_PLP`＝
> `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`；
> `R1 DOC-00`＝
> `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md`；
> `R2 交叉鑑定`＝
> `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md`。
> 下游自動化應優先解析 §15 的完整 R# locator；表格短式僅為編輯可讀性。

---

## 16. 附錄與交付物導覽

- 原始 inventory：`evidence/corpus-inventory.json`、`evidence/corpus-map.md`
- PLAN/TASKS：`PLAN.md`、`TASKS.tsv`、`control/execplan.json`
- AES 控制 receipts：`control/receipts/`、`control/state.db`、`control/activation.json`
- CKRS 研究狀態：`ckrs/brief.json`、`ckrs/jit-state.json`、`ckrs/searches/`
- 三來源 lane：`lanes/l6-sw-of-archive/`、`lanes/l1-sqs-thc/`、`lanes/l2-design-intent/`
- 獨立 verifier：`lanes/l3-verifier/`
- 取代矩陣：`replacement/sw-of-fhs-to-aes-matrix.md`
- 來源 manifest：`ckrs/source-manifest.json`
- 交付 manifest：`ckrs/delivery-manifest.json`（由 CKRS manifest-build 產生）
- GitHub readback：`control/receipts/github-readback.json`

### 16.1 附錄 A：487 檔來源索引




<!-- SOURCE_INDEX_APPENDIX -->

本附錄由 `evidence/corpus-inventory.json` 自動生成，列出所有授權來源檔案；
檔名出現只證明來源被納入 inventory / 導航，不證明逐行語義已深讀。
完整 SHA-256、bytes、lines、headings 與重複群見 inventory JSON。

| 家族 | 相對路徑 | Lines | SHA-256 (prefix) |
|---|---|---:|---|
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md` | 3844 | `db2d911f1cad03a4` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md` | 2128 | `cd29f9afe23ff045` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-02_2026-08-04_r2.md` | 5540 | `2df0c1af385a048a` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md` | 8097 | `244853748769d3c9` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md` | 3705 | `a4f736f084118f36` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md` | 6862 | `3834a10efbe26def` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-06_2026-08-04_r2.md` | 4189 | `d18930b18aecabb2` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-07_2026-08-04_r2.md` | 6648 | `a01f83c4cbbce1dd` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md` | 8121 | `5200271c7af1c9fe` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md` | 23577 | `09494ac68030174b` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md` | 4811 | `4d9eba36c4ef90e6` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-11_2026-08-04_r2.md` | 16959 | `cdeb06eefc2dacac` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md` | 11462 | `628042692d83a2b7` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-00_2026-07-31_r2.md` | 6716 | `04e0e3071127ef0b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md` | 10314 | `410dab9ad0c18720` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-02_2026-07-31_r3.md` | 6527 | `0ccaad683490348d` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-03_2026-07-31_r2.md` | 13665 | `fa7cb4385785df19` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-04_2026-07-31_r3.md` | 6661 | `9cb79be47f648bca` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-05_2026-07-31_r2.md` | 4312 | `ae68fa557dd5591f` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md` | 4172 | `3cd6e70cef7047d8` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-07_2026-07-31_r2.md` | 8465 | `b36f9d2615d30e0b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-08_2026-07-31_r2.md` | 4427 | `daa1dfaa0f356592` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-09_2026-07-31_r2.md` | 8460 | `f4c7340f8eaf812d` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-10_2026-07-31_r2.md` | 5216 | `bcee23ab941d74a7` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-11_2026-07-31_r2.md` | 11463 | `2172b47fbde22310` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-12_2026-07-31_r3.md` | 13169 | `e763ca0a79271fca` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-13_2026-07-31_r3.md` | 4494 | `b2b7dd12fc18d5f8` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-14_2026-07-31_r3.md` | 9318 | `09b7fcd6c03ad32f` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-15_2026-07-31_r2.md` | 3764 | `adb18bfc49d6e57b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-16_2026-07-31_r2.md` | 3271 | `2f6876f3fc506863` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-17_2026-07-31_r2.md` | 5057 | `a484543434bea321` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-18_2026-07-31_r2.md` | 12797 | `d502d0fa3e626c12` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-19_2026-07-31_r2.md` | 8902 | `2ceb70d7cc15f1d1` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-20_2026-07-31_r2.md` | 18060 | `7d96f4862353bb37` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-21_2026-07-31_r2.md` | 10130 | `b5108601cc830776` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-22_2026-07-31_r2.md` | 10327 | `fab83ab0bff3b464` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-23_2026-07-31_r2.md` | 6172 | `0cb380c69987acfc` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-24_2026-07-31_r2.md` | 9425 | `3ded710847a00220` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-25_2026-07-31_r2.md` | 11928 | `366a9d57c36cb3cd` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-26_2026-07-31_r2.md` | 7971 | `3a98629b3f5984c0` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-27_2026-07-31_r2.md` | 17587 | `6d95955e1100ab84` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-28_2026-07-31_r2.md` | 4360 | `1f8737ef5ad1a75e` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-29_2026-07-31_r2.md` | 14813 | `5ce3b383308b718e` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md` | 3790 | `1eed6ad19df66715` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md` | 2196 | `90f18b632e66e9a5` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-02_2026-08-27_r2.md` | 8816 | `950f0dea28a2fc00` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md` | 2551 | `151a4baa17c84bde` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-04_2026-08-27_r2.md` | 2582 | `4fcfe69eccb803df` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-05_2026-08-27_r1.md` | 3536 | `4cfbf9ca5e783963` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-06_2026-08-27_r2.md` | 2667 | `ef845f7da28c5e30` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md` | 12991 | `c16a5d678397eaa3` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-08_2026-08-27_r2.md` | 2110 | `9ac4eed2dedb8364` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md` | 18277 | `fcf87f8840689bb0` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-10_2026-08-27_r2.md` | 4036 | `288a54eb7064abfd` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-11_2026-08-27_r2.md` | 6927 | `77eed7e3227f0908` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-12_2026-08-27_r2.md` | 8449 | `a100b0dff6b172d1` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-13_2026-08-27_r2.md` | 7908 | `4237a5d9c82533f7` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-14_2026-08-27_r2.md` | 2458 | `006b697ae60c456f` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-15_2026-08-27_r2.md` | 2245 | `1db94a94b7453d52` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-16_2026-08-27_r2.md` | 3056 | `fbc6d5f9505b6395` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-17_2026-08-27_r2.md` | 4734 | `6cbaa826a2eb87f6` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-18_2026-08-27_r2.md` | 1643 | `8de395e9682253df` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-01.md` | 10833 | `e426733818ee9fed` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-02.md` | 25392 | `f552bc31de6ff5f0` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-03.md` | 17604 | `54d0a6c6a51cf700` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-04.md` | 12523 | `8643a3bcfcf7077b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-05.md` | 8097 | `ac01eee18d1aedd7` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-06.md` | 18750 | `50240bbbd644ee3f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-07.md` | 9288 | `018caac4d8771fea` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-08.md` | 8129 | `ccfd646354beac2c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-09.md` | 8575 | `a89dd1de8c2469fb` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-10.md` | 7640 | `836088d27bc5e5f1` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-11.md` | 8318 | `3dbf55f634213c89` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-12.md` | 6414 | `597c26f3943c0a5f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-13.md` | 6842 | `bdbb56b8ac62bb58` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-14.md` | 6819 | `b7410c19b7748ddd` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-15.md` | 7288 | `7c69cfcf94de13ac` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-16.md` | 8563 | `c1fc00918ceaaf93` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-17.md` | 12583 | `fe1eb6c65134b70d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-18.md` | 3804 | `fb162bca9d42e347` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-19.md` | 10482 | `bc70602a52e482fa` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-20.md` | 9449 | `9ca8a633dc85d803` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-21.md` | 8888 | `da5470e6b2bf0d8e` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-22.md` | 7235 | `00e1a2ef2b72042d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-23.md` | 9028 | `d2b650e789d13e6c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-24.md` | 13380 | `f36aa02b4844383c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-25.md` | 5340 | `ea6abd0a12bbb6ad` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-26.md` | 7985 | `3955892a430e2a09` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-27.md` | 30827 | `a5239bc362ea6c3d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-28.md` | 7038 | `dd9dd3e5dbff83c7` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-29.md` | 5485 | `a365882dabcf087c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-30.md` | 6055 | `ec76614acc3846d8` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-31.md` | 9917 | `7f19ee004dab6544` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-32.md` | 4990 | `a3de1f6ea5815efd` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-33.md` | 4616 | `d30aee2deafa848b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-34.md` | 18323 | `0b2db43359f56d9b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-35.md` | 5042 | `6500853e1273c15a` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-36.md` | 4554 | `ca696bba0b3e91a8` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-37.md` | 7328 | `30f669626a902f8f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-38.md` | 4703 | `9d1379139d8725de` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-39.md` | 5390 | `3c57167813aee005` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-40.md` | 2949 | `943b7ca9a7a4ad40` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md` | 1838 | `52ca153d113673a2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md` | 679 | `076fcbf4e856f798` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md` | 717 | `629c2e6c8e7102ef` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md` | 539 | `c223934bd0023094` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-4_Spartoi 產品架構與命名重新鑑定報告.md` | 696 | `1439c6073dce4c61` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md` | 237 | `03b6a8977cdbd232` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/AI_AGENT_SPEC_HG-KSEOS_SDLC_PRW_HLPE_to_SQS-THC_整合收斂方案_2026-08-02_r2.md` | 3356 | `a5c345a500bf9e17` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/AI_AGENT_SPEC → SQS-THC Agent Engineering Stack 快速落地方案.md` | 653 | `39b96807f15b2cfa` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/HG-KSEOS／SDLC_PRW_HLPE → SQS-THC 導入工程鑑定.md` | 684 | `e07ba215ac506f76` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/SQS-THC Agent Engineering 三方案整合收斂鑑定.md` | 609 | `d76fb8c73476b721` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AQT_v3.0_XQXS_Taleb_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 1747 | `fded431a7fc8602d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes_AGENT_SPEC_HG-KSEOS_SDLC_PRW_HLPE_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 2287 | `17ad0c6ec9fcf1e0` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/SQS-THC_x_Hermes_x_Spartoi_v2_x_SP-TS_整合收斂方案_2026-08-02_r2.md` | 4752 | `bd8a844e6d9a28f2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/Hermes Agent OS → SQS-THC 分析、抽取與整合實作方案.md` | 727 | `29cf8d32ed2cef91` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/SP-TS-00～SP-TS-10 → SQS-THC 導入鑑定與實作方案.md` | 818 | `a72b6ef63ec1e363` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/SQS-THC 三方案整合收斂與 Hermes 優先策略鑑定報告.md` | 755 | `b96405c7c5c60b77` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/Spartoi v2.0 → SQS-THC 分析、抽取與整合實作方案.md` | 1064 | `020eae83404ac3d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md` | 2836 | `81188c292959d8c4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Spartoi_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 3116 | `9826d36308c9e6a9` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/SQS-THC_XQXS_AQT_Taleb_整合收斂方案_2026-08-02_r2.md` | 1686 | `ed25c04fe3d5572a` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × AQT v3.0 功能抽取與開發整合方案.md` | 31 | `f051b15424a93300` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × XQ／XS × AQT 收斂工程鑑定.md` | 610 | `f5c96c6f9f497dad` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × XQ／XS 整合施工方案.md` | 533 | `458f482893bb3bd4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × 塔勒布思想二次整合方案.md` | 601 | `94def01cf029e5bd` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md` | 591 | `b9157d1cafa393d1` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md` | 548 | `cb123dfadb4edf6d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md` | 775 | `36deb3702a937860` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/HC-Spartoi-AgentOS_藍圖_r2.md` | 2459 | `5d3570798f736b9b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-1_《TW-ICT_FSDT-Stack vs Spartoi》金融工程架構交叉鑑定報告.md` | 1023 | `bdbf5185a907e329` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-2_《TW-ICT_FSDT-Stack 優先、Spartoi 後置整合》最佳開發順序鑑定報告.md` | 825 | `a90a460aa89872e8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-3_《HG-Spartoi AgentOS》架構與工具鏈工程鑑定報告.md` | 914 | `260e7a8aaf8b8c96` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-4_修正後的 HG-Spartoi 定義.md` | 280 | `d1ffbc21b443df22` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-5_《HG-Spartoi 是否等同金融工程版 Cursor》工程鑑定報告.md` | 864 | `43b40f97bcfab8dd` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-6_《Hermes Desktop＋Codex Worker＋XQ／XS 金融終端》工程鑑定報告.md` | 793 | `587136a2b494480d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md` | 2136 | `bf289c4c1897b86c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-11_AgentOS 架構基底.md` | 257 | `eb0527df9473e01f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-1_連動XQ全球贏家.md` | 518 | `baafeb0bef7ad051` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-2_AgentOS Kernel Lite.md` | 474 | `e120fcccbf2a6b50` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-3_現成 runtime.md` | 493 | `b4e7ba7a4b59b440` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-4_導入外部熱門且新的 AI 量化交易工具  agentic quant runtimes.md` | 511 | `6704d879599fb868` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-5_外部工具策略.md` | 409 | `75913108ba03b29c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-6_External Quant Data  Factor  Database Tool Tier.md` | 438 | `4d362c6633cdc021` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-7_台股當沖 AI 量化工具.md` | 429 | `eb51dc9db696ec07` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-8_TW Day-Trading ICT Cold-Start Kernel.md` | 482 | `51af9cf7d6e349b2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-9_Spartoi TW Day-Trading AgentOS Kernel.md` | 466 | `f939cfaebc388ac3` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS_升級討論-10_外部 AI Quant OS.md` | 290 | `8d9fcf1aef29cbe7` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/Spartoi_SEM8_vNext_重構升級藍圖_r2.md` | 1146 | `b43231c48764d33f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-1.md` | 330 | `38c2062e5a4a8154` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md` | 516 | `c45aba8d878be41f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-3.md` | 377 | `93179146a753678c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-4.md` | 334 | `42414f0693c2879d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-5.md` | 392 | `8cb267f56b5b44e4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-6.md` | 317 | `faaba3563d0c26db` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-7.md` | 359 | `d3770d0cb607e5ac` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級&7-child-PRW_總藍圖.md` | 2121 | `a1664f15544708ef` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-00.md` | 1759 | `cf7c393ea9fb739d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-01.md` | 3087 | `f9c1620afea5dcb8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-02.md` | 1483 | `ff15257269c9fffa` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-03.md` | 1462 | `3b93e448a2a6f62c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-04.md` | 1421 | `fd9d9874abbd637b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-05.md` | 1470 | `b095b64b49b82176` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-06.md` | 1223 | `84d44b7ac2e9cbd2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-07.md` | 1202 | `87592cae2e78909b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-08.md` | 1427 | `48683ba8332d9e2f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-09.md` | 1248 | `47c532dca4186233` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-10.md` | 1205 | `0ad7ea12816abbb5` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_External_Agent_AgentOS_Agentic_Software_Adapter_Catalog.md` | 594 | `493df794e0adc94f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_SRU_OROCHI_7ChildPRW_補強方案.md` | 2007 | `3b4c3c5e2d4e2a9d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-1.md` | 355 | `28ebdecf4ddd5083` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-2.md` | 425 | `d5435b656e1114e5` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-3.md` | 248 | `cf60dbacb9e777b0` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-4.md` | 320 | `2ce7d3c37da3c829` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/AUDIT_SQS-THC_P0-CIP-PACK_草案_v2026.08.06-draft-r1_實質草案級骨架全量審查報告_v2026.08.06-r1.md` | 588 | `60d9ef463d55ebba` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/AUDIT_TW-ICT_FSDT-Stack_P0-CIP-PACK_草案_v2026.08.06-draft-r1_實質草案級骨架全量審查報告_v2026.08.06-r1.md` | 860 | `906fe84b1fd16b08` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` | 15779 | `0d7c38267632a23f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.06-r1.md` | 1205 | `48c46611a55f6715` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_全冊藍圖_v2026.08.06-r2.md` | 5650 | `3fe44302c317c872` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_專家角色職位與專精領域總表_v2026.08.06-r1.md` | 904 | `04a730b0aeb0961c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md` | 813 | `578464c5cee62354` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_指定整合_當基座_導入_壓製_使用的內外部工具_開源項目_方法論_工作流_架構_PROMPT_SKILLS_角色設計_v2026.08.06-r1.md` | 1186 | `ed4427921f36ca7d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_v2026.08.06-r1.md` | 1426 | `db524f8166e6a1bf` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md` | 2117 | `e8798008e5d12968` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md` | 842 | `84b8b7446a25c249` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_v2026.08.06-r1.md` | 905 | `a7a38badaeed8c77` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md` | 7975 | `8a90e9299e34b1e7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_草案_v2026.08.06-draft-r2.md` | 14139 | `b7d1211f9020d3c9` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.06-r1.md` | 1014 | `e3fa06871dcff698` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_全冊藍圖_v2026.08.06-r2.md` | 11344 | `a0c261ebec82479b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_專家角色職位與專精領域總表_v2026.08.06-r1.md` | 690 | `0a965122bf0ba477` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md` | 724 | `7997366df6d8bdf2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_指定整合_基座_導入_壓製_工具開源方法工作流架構PromptSkills角色設計_v2026.08.06-r1.md` | 630 | `85f0bdba421536b9` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_v2026.08.06-r1.md` | 1768 | `07d8207d0aa187dc` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md` | 2450 | `f35064e90c818060` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md` | 775 | `b90c173d5a0a6cb6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_v2026.08.06-r1.md` | 1763 | `5a9d8d92ffb2bf31` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md` | 8653 | `dc95237e57a4b2c3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_草案_v2026.08.06-draft-r2.md` | 17377 | `1dc31f1417661ab2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` | 15779 | `0d7c38267632a23f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/TW-ICT_FSDT-Stack_P0-CIP-PACK_v2026.08.06-rFINAL-r2.md` | 12987 | `cd1b90d70fc2a161` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/SQS-THC_藍圖_2026-08-01_r2.md` | 1838 | `52ca153d113673a2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md` | 3768 | `8f42c2a37919a110` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_草案_v2026.08.09-draft-r1_實質草案級骨架全量審查報告_2026-08-09_r1.md` | 969 | `d604af8d336e8ce4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_全冊藍圖_2026-08-09_r2.md` | 13583 | `cac03502a57678e4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md` | 1154 | `ef719b20756ac6bb` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_專家角色職位與專精領域總表_2026-08-09_r2.md` | 532 | `4fafe16dfdc5a906` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_必須實作驗收交付總規格_2026-08-09_r2.md` | 1421 | `9a43790eb5138fa2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_目標功能_SPEC_開源工具SKILLS安裝測試_驗收檢測交付_2026-08-09_r3.md` | 1930 | `d16b5f32a1715c69` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_總藍圖_2026-08-09_r2.md` | 13501 | `487a183c653f467e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_草案_v2026.08.09-draft-r2.md` | 14642 | `9346bd015713304c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/AUTHORITY_LEDGER.md` | 23 | `7fac390ea61e1201` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/DOC_GROUP_MAP.md` | 11 | `c6ba1a0f8bc1f1a7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/MASTER_INDEX.md` | 57 | `1380b19fd01db0ca` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/README.md` | 57 | `a2411110ad4b39ae` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/REQUIREMENT_TRACE_MATRIX.md` | 79 | `a6e803433281ff9c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/SOURCE_MANIFEST.md` | 255 | `fc3e87a1b24364a4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/agents/AGENTS_ARCHITECTURE.md` | 33 | `8e2a4c0c890890bd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/ANTI_HOMOGENIZATION_REPORT.md` | 48 | `64eb123f0b8ca309` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/AUDIT_REAUDIT_REPORT.md` | 52 | `dbec1f61283f6843` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/EVIDENCE_READBACK.md` | 47 | `e053c411967e400e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/PATCH_R2_REACCEPTANCE_REPORT.md` | 52 | `dbec1f61283f6843` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/R2_VALIDATION.json` | 64 | `439b8fde800a3c3e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/SOURCE_LOCATOR_VALIDATION.md` | 158 | `9be3d368bff9a375` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/TT_CR_RISK_REGISTER.md` | 19 | `5cccf66e1f7f7239` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/cases/WALKING_SKELETON.md` | 20 | `d56fb08f7433a92a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/cases/WORKED_CASES.md` | 955 | `1fcfd04f6eb6cb60` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/CROSS_REFERENCE_INDEX.md` | 8 | `7e34586b70253c29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_CHECKSUMS.sha256` | 7 | `8fb3f7938b95b0cc` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_MANIFEST.md` | 7 | `b872eda219df41fd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_README.md` | 7 | `8fd829e691c6cf3c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01_Authority_Product_Financial_Core.md` | 1224 | `a4dfee34bdae2c53` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/CROSS_REFERENCE_INDEX.md` | 8 | `ee66209055621594` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_CHECKSUMS.sha256` | 9 | `9af27006be8e1b81` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_MANIFEST.md` | 9 | `1e6ea8cc8b4c384d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_README.md` | 7 | `41be123efbc0994c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02_Taiwan_Data_Research_ICT_Risk.md` | 1871 | `db948e7c69f10bb7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/CROSS_REFERENCE_INDEX.md` | 8 | `7bc0959cd2e5dede` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_CHECKSUMS.sha256` | 7 | `441b43f266aa4808` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_MANIFEST.md` | 7 | `6c870de76badca30` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_README.md` | 7 | `b58f339ad60761aa` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03_RBWI_Execution_Agent_Harness.md` | 1252 | `7b9efaf9207cbfcd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/CROSS_REFERENCE_INDEX.md` | 8 | `9408e92e344468a0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_CHECKSUMS.sha256` | 6 | `192267f1f0452b98` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_MANIFEST.md` | 6 | `1273b1c925861a01` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_README.md` | 7 | `df6786de362f3574` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04_Quant_Validation_Model_Risk.md` | 440 | `1d9d256451e64f34` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/CROSS_REFERENCE_INDEX.md` | 8 | `7adfe5fe4ab11d91` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_CHECKSUMS.sha256` | 6 | `73867c32c6556ee6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_MANIFEST.md` | 6 | `8c3b1193967a0ef7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_README.md` | 7 | `1e1abb8af4948db0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05_Assurance_Knowledge_Recovery.md` | 435 | `a1e01f19ccb6de9a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/CROSS_REFERENCE_INDEX.md` | 8 | `5171b5f9e4421512` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_CHECKSUMS.sha256` | 6 | `497a097609053d29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_MANIFEST.md` | 6 | `ccca29caebc4dea2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_README.md` | 7 | `fa888413a92c70a0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06_Learning_Evidence_Release.md` | 464 | `46172deee832b42a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/CROSS_REFERENCE_INDEX.md` | 8 | `889ee567f92e6db5` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_CHECKSUMS.sha256` | 5 | `0b04e97aca252d24` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_MANIFEST.md` | 5 | `2be88131501cb073` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_README.md` | 7 | `81502d7bc2d9835d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07_Tool_Provider_PRW_Windows.md` | 402 | `111a5a03ea9dc89f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-00_PRODUCT_CONSTITUTION.md` | 440 | `b35ad18968099f3b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-01_INTENT_REQUIREMENT_FINANCIAL_CHANGE.md` | 209 | `fbe83a57e06af164` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-02_TW_RULES_RIGHTS_SECURITY.md` | 323 | `c59614e7921eb325` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-03_FINANCIAL_KERNEL_TYPED_INTERFACES.md` | 546 | `bb2dfc71ab89182a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-04_PIT_FIVE_CLOCKS_DATA.md` | 432 | `401a7f21e518b063` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-05_RESEARCH_REGIME_UNIVERSE_SCENARIO.md` | 546 | `d8699914a67b3eba` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-06_ICT_SMC_SETUP_DECISION_COMPILER.md` | 323 | `73e6e1fd77d2fcec` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-07_RISK_AUTH_SURVIVAL_TCA.md` | 204 | `ca1eef93d1d158c3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-08_RBWI_FAST_LOOP_HUMAN_GATE.md` | 207 | `7e9c53bb986f7cda` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-09_XQ_OMS_EMS_RECONCILIATION.md` | 437 | `6f571157516dec14` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-10_AGENTOS_HERMES_CODEX_HARNESS.md` | 578 | `91bde276b9e495b1` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-11_QUANT_RESEARCH_ML.md` | 209 | `99135739a48cad67` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-12_BACKTEST_VALIDATION_MODEL_RISK.md` | 209 | `25bdad0b7d090dc8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-13_SRE_INCIDENT_RECOVERY.md` | 204 | `c863340ddbee0650` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-14_RAG_SOURCECAPSULE_AIKD.md` | 209 | `7087f556810f5711` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-15_LEARNING_PROMOTION_ROLLBACK.md` | 204 | `3589c5195b429922` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-16_EVIDENCE_NRTV_RELEASE_CLAIM.md` | 237 | `13ead39b23005a4a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-17_TOOL_PROVIDER_CFSES_PRW_DELIVERY.md` | 387 | `67129fb3c15a18ff` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md` | 70 | `a1d50589ba15a169` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HITL_ACTION_TIER_MATRIX.md` | 33 | `c1cf3b04c8e40a29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/CURRENT_VERSION_DRIFT_REGISTER.md` | 43 | `f55f6847c5548e99` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/INSTALLATION_MATRIX.md` | 159 | `6dc98882b74abe84` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/WINDOWS_EXECUTABLE_RECIPES.md` | 1 | `ef2d33279eb2ac42` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/provenance/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_FINAL_PACK_DOC00-DOC17_實質完整定案版正文全量審查報告_2026-08-09_r1.md` | 730 | `5dba3fa61f33ed79` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/rbwi/RBWI_PHASES_WAVES.md` | 51 | `db4b0e2a83c9ad95` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ACCEPTANCE_CARDS.md` | 48 | `36fb8459cf701226` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ARCH_WF_PS_REGISTRY.md` | 850 | `04598aa98b5ba29a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/BROWNFIELD_MIGRATION_LEDGER.md` | 17 | `8be95939753802d6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/CONTROL_ARTIFACT_REGISTRY.md` | 266 | `3cd79f34c966a1b1` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/CONTROL_REGISTRY_INDEX.md` | 19 | `6e600ac0bf2308d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/DELIVERABLE_LEDGER.md` | 274 | `41ac4bb9767a9389` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/FINANCIALIZED_CARRIER_MATRIX.md` | 25 | `73d04007377e95d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/LEDGER_REGISTRY.md` | 402 | `fc55c3ca561fecb7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/NAMED_DONOR_PROJECTION.md` | 18 | `fcf1272830c5dce4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ROLE_REGISTRY.md` | 216 | `126aa7112f535b2e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/SKILL_REGISTRY.md` | 278 | `cee8ca3ec7842a9a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/SPEC_REGISTRY.md` | 442 | `0f9a48e16c16a1d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TEST_REGISTRY.md` | 252 | `5dc69b39fe1ab59d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TOOL_REGISTRY.md` | 546 | `b852246fe2bf7f1d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TW_V3_REGISTRY.md` | 381 | `beb0f08d5dcfba83` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/WP_REGISTRY.md` | 630 | `074ddcd51c8793ce` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/XQ_DENOMINATOR_REGISTER.md` | 3417 | `4d1bdb5505610929` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/CHECKSUMS.sha256` | 95 | `88e0a251a543024e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/PACKAGE_MANIFEST.json` | 594 | `7f83c947d3b3fe7b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/PACKAGE_READBACK.md` | 16 | `49ffc39d3407f9f2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/RELEASE_MANIFEST.md` | 24 | `e64abe0340a36937` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_草案_v2026.08.08-r1_實質草案級骨架全量審查報告_2026-08-09_r1.md` | 599 | `34ea67f1a710c271` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_不可降級不可壓平成小節或附錄的一級章節_r2_2026-08-08.md` | 2807 | `ca379dc86f219487` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_主體主軸核心角度_r2_2026-08-08.md` | 1924 | `5069a36a8f7c4b4e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_全冊藍圖_v2026.08.08-r2.md` | 4564 | `18c5bdea50334c40` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_專家角色職位與專精領域總表_2026-08-08.md` | 605 | `3c6be28c85d20f5b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md` | 1752 | `d718b4fd7bcfbb05` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_指定整合當基座導入壓製使用的內外部工具開源項目方法論工作流架構PROMPT_SKILLS角色設計_r2_2026-08-08.md` | 1580 | `0230eaac37ca99f3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_整合校正10問_2026-08-08.md` | 1066 | `6fce887517eafe84` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_整合校正10問_回答_2026-08-08.md` | 1445 | `664af06ced15b2a3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2_2026-08-08.md` | 1809 | `b7382622f67cbb75` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_總藍圖_v2026.08.08-r2.md` | 4986 | `9d5d11f6b2f000c0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_草案_v2026.08.09-r2.md` | 8785 | `734c4d429007cc5e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/TW-ICT FSDT Stack：OpenSpec／GStack／Matt Pocock Skills「Coding SPEC → Financial SPEC」承接完整性鑑定報告.md` | 1239 | `cdd76bdea42c5b32` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md` | 5030 | `322161904817f21e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G02_工程契約工具技術供體與施工登錄.md` | 7060 | `67acf69a05830b00` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G03_追溯驗收移交與Readback.md` | 374 | `3f1d00cf5f150728` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.08-r1.md` | 1745 | `6e57a07a25fde4e6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_主體_主軸_核心_角度_v2026.08.07-r1.md` | 1281 | `cafa063eee4b08a8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_專家角色職位與專精領域總表_v2026.08.07-r1.md` | 1012 | `b3430cd5967f1670` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.07-r1.md` | 1214 | `4c9e93891026a71c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_指定整合_當基座_導入_壓製_使用的內外部工具_開源項目_方法論_工作流_架構_PROMPT_SKILLS_角色設計_v2026.08.07-r1.md` | 1029 | `c4fdb6a8c70f0976` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_DELIVER_v2026.08.07-r1.md` | 890 | `46591b26fbbe63db` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/HG-KSEOS_實作前開發文檔包_v2026.08.06-r2.md` | 10395 | `7e287444c9911297` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/Spartoi_總系統級_SP-TS - 捷徑.lnk` | 17 | `9f136c8832438942` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/XQ／XS_專業技術文檔 - 捷徑.lnk` | 17 | `64f18372a518f34a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/TW-ICT_FSDT-Stack實作前開發文檔 - 捷徑.lnk` | 12 | `17d2b9cbc3407362` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_專家角色職位與專精領域總表_2026-08-09_r2.md` | 532 | `4fafe16dfdc5a906` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-1_ICT & SMC 台股當沖 Agent System.md` | 1939 | `ed64044861cccc35` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-2_Authority、RBWI Replacement 與 OpenSpec／Spec Kit／gstack／Superpowers／mattpocock-skills.md` | 1410 | `d4b552052087cca5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-3_TW-ICT v3.0 上位知識架構、RBWI r2 Legacy 覆蓋度與外部新技術生命週期鑑定報告.md` | 1204 | `05820c6b1ec9810f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md` | 555 | `05c779f594c03a88` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md` | 1619 | `f32f46d746454664` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_五套 Fullbook 融合為 ICT-First 台股當沖執行體系暨 TW-ICT RBWI vNext 重構鑑定報告.md` | 2100 | `83b7d4a255554732` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md` | 1259 | `426052081640e032` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md` | 3768 | `8f42c2a37919a110` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-1_TW-ICT Financial-Spec-Driven Trading Stack 整合鑑定與落地方案.md` | 603 | `800622b2aed75fce` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-2_新增 P0 架構規則.md` | 463 | `2ec97a2b32281fd6` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-3_《TW-ICT Financial-Spec-Driven Trading Stack》全量整合鑑定報告.md` | 726 | `c143393d4bf8ff23` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-4_《Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0》對齊 TW-ICT v3.0 全量鑑定與升級報告.md` | 1042 | `7107c75c59f39832` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-5_《TW-ICT Financial-Spec-Driven Trading Stack》產品級定位、同級性與架構規模鑑定報告.md` | 861 | `b2e86d56cb8bea65` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-6_《TW-ICT Financial-Spec-Driven Trading Stack》工具級工程現實、核心載體與底層整合鑑定報告.md` | 974 | `10ecaeb9cdaa54e3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-7_薄契約主幹＋功能原子化模組＋現成工具 Adapter.md` | 401 | `52b5b8cefa0bca14` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-8_《TW-ICT Financial-Spec-Driven Trading Stack》導入塔勒布思想與 AQT v3.0 的時機、深度及邊界鑑定報告.md` | 676 | `659b32f648243aa3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/Spartoi_Financial-Spec-Driven_Trading_Stack_藍圖_r2.md` | 2681 | `2b926b1ca92b5c75` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-10_Spartoi 最佳金融工程方案重構與 2026 量化工具選型報告.md` | 1125 | `2318a47a841bc95d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-11_Spartoi Trading SPEC Stack 回補與金融工程整合修正版.md` | 878 | `68299bdc2d22795f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-1_「Spartoi SPEC STACK」主線.md` | 743 | `7036f3030eab908a` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-2_Spartoi AQT Quant Assurance Pack.md` | 504 | `12dafa2841544a42` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-3_Spartoi STACK 前置整合必要性與最佳開發路徑評估報告.md` | 880 | `ee1ebeddede6f1ef` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-4_Spartoi 多層內外架構整合鑑定與修正版總體設計.md` | 932 | `7ee4421e4224bdf4` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-5_Spartoi-MARCA 與 Spartoi-AgentOS／7-child-PRW 架構重疊、衝突及互補性鑑定報告.md` | 938 | `16ed2bc979899b35` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-6_OpenSpec／GStack、Harness Engineering 與「每日微型交易軟體」模型再鑑定.md` | 1021 | `db39fe54f45d635b` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-7_OpenSpec／GStack 與 Qlib／RD-Agent 路徑再評估暨 Spartoi 最佳金融工程方案.md` | 925 | `b614b6d90ce61e0d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-8_Spartoi STACK 命名、OpenSpec／GStack 交易化移植與產業採用分析報告.md` | 878 | `20bdf442494bd712` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-9_Spartoi 每日 RUNBOOK／WI 與 Playbook 定位修正報告.md` | 867 | `b1da2fdf1c2eaeb9` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/SEM8／SEM³ 對 TW-ICT FSDT Stack r2／RBWI v3 r2 的再鑑定報告.md` | 750 | `5f71fc13107647f5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/ΣHybrid — SEM³ Gate & Fidelity Upgrade Blueprint · v1.0.0.txt` | 516 | `695bc3ef687bd429` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/CA-CORPUS_MC4 r4 _ WP r4_SEM8修補_重構升級藍圖筆記-5.md` | 315 | `8bf6363a7edbf5b2` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/DOC-0001_SEM8-ICT-TW_升級patch規格藍圖_v2026.03.18-r2.md` | 695 | `7b0b068d2a62229d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖.md` | 783 | `5f91e518eb535cb5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.1.0-r2.md` | 719 | `61dfccd21be36852` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.2.0-r1.md` | 847 | `2b3adfe3ec2d2290` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8_藍圖.md` | 822 | `22cf529bb1dcee1d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM³/TriRAG_SEG 升級藍圖_v1.1.1.txt` | 385 | `457d2b2d3efd9d52` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM³/TriRAG_語意還原度（Semantic Faithfulness）升級方案.txt` | 352 | `0304a49593e0b6c1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md` | 263 | `a8500d954ef8edfd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-2.md` | 134 | `dbf78a6906e2530f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-3.md` | 309 | `3f09fdf504b887e5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-4.md` | 240 | `88fc307f6c04bc03` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-5.md` | 200 | `8221a5d6e8232731` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-6.md` | 221 | `ed8ad064bf57ac0e` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-7.md` | 192 | `097cfbaf09849b25` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-8.md` | 151 | `37e7a2561b4caa4c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-9.md` | 227 | `a3cbb49be8788cdd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8／SEM³ 對 TW-ICT FSDT Stack r2／RBWI v3 r2 的再鑑定報告.md` | 750 | `5f71fc13107647f5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/ΣHybrid — SEM³ Gate & Fidelity Upgrade Blueprint · v1.0.0.txt` | 516 | `695bc3ef687bd429` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/CA-CORPUS_MC4 r4 _ WP r4_SEM8修補_重構升級藍圖筆記-5.md` | 315 | `8bf6363a7edbf5b2` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/DOC-0001_SEM8-ICT-TW_升級patch規格藍圖_v2026.03.18-r2.md` | 695 | `7b0b068d2a62229d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖.md` | 783 | `5f91e518eb535cb5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.1.0-r2.md` | 719 | `61dfccd21be36852` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.2.0-r1.md` | 847 | `2b3adfe3ec2d2290` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8_藍圖.md` | 822 | `22cf529bb1dcee1d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM³/TriRAG_SEG 升級藍圖_v1.1.1.txt` | 385 | `457d2b2d3efd9d52` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM³/TriRAG_語意還原度（Semantic Faithfulness）升級方案.txt` | 352 | `0304a49593e0b6c1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md` | 263 | `a8500d954ef8edfd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-2.md` | 134 | `dbf78a6906e2530f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-3.md` | 309 | `3f09fdf504b887e5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-4.md` | 240 | `88fc307f6c04bc03` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-5.md` | 200 | `8221a5d6e8232731` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-6.md` | 221 | `ed8ad064bf57ac0e` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-7.md` | 192 | `097cfbaf09849b25` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-8.md` | 151 | `37e7a2561b4caa4c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-9.md` | 227 | `a3cbb49be8788cdd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md` | 2136 | `bf289c4c1897b86c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi_總系統級&7-child-PRW_總藍圖.md` | 2121 | `a1664f15544708ef` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/ICT台股當沖流程_0執行手冊_v1.7.0+.md` | 588 | `d0685fb8dec5e4e1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/ICT股票分析總表_v1.2.1.md` | 406 | `6f7885357ded07d8` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/Spartoi｜P1_台股當沖隔日沖流程_執行手冊_v2.1.0.md` | 2495 | `81bf79e7069337c3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/Spartoi｜台股當沖隔日沖_RUNBOOK&WI_v2.0.0.md` | 4436 | `c97a73686df8f10c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/TW-ICT_RUNBOOK&WI_v3.0.0_重構升級藍圖_r2.md` | 3109 | `7409282b595ddc47` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/討論&原意/《Spartoi RUNBOOK／WI v2.0.0》週日工作流、劇本、股池與偏見對齊 TW-ICT v3.0 第二次深度鑑定報告.md` | 1179 | `b7ce5f1f02f94259` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/討論&原意/《Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0》對齊 TW-ICT v3.0 全量鑑定與升級報告.md` | 1042 | `7107c75c59f39832` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md` | 5408 | `40dbad69f95116b3` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md` | 15017 | `8b24552df8c06194` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md` | 13910 | `cf53c7ba47f23936` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md` | 6575 | `1ce5ce5c75625e8b` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-04.md` | 8728 | `043e11077b75ba24` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-05.md` | 4084 | `3b27ba6d5b59070b` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-06.md` | 2795 | `d63a97aba34762b9` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-07.md` | 7502 | `eb1af9c2a925060b` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-08.md` | 4053 | `8e4c91b7e9169d9a` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-09.md` | 1648 | `91bd81f55530b5d8` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-10.md` | 9660 | `32337c346b189478` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-11.md` | 6155 | `e4861e939703f899` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-12.md` | 5015 | `c5ee1727df69a173` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-13.md` | 5863 | `5c865243809c3641` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md` | 4489 | `8d23830e3341b8c1` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-15.md` | 5121 | `f0aa7eda95db1512` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16.md` | 13217 | `1ee6352c8e03bdc4` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md` | 7354 | `08800e556dd0e90a` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-18.md` | 2668 | `b81327e5a1880b88` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-19.md` | 5564 | `868dfbd5bdc18656` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md` | 48894 | `dbff497779fce751` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md` | 9856 | `75dd56317ead881b` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md` | 8350 | `10ab984e6f3f436b` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md` | 4652 | `5be9540226605ec6` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md` | 7790 | `b39177ce5e9177f3` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25.md` | 2690 | `ce4629fcd012240e` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26.md` | 3857 | `53409f14b426bacc` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md` | 2759 | `d8972bcd6affdebe` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md` | 5688 | `03c0d432a7459d24` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md` | 12393 | `58da77b9eb59cc1d` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_不可降級不可壓平成小節或附錄的一級章節_r2.md` | 4633 | `a5accbca7c713e54` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md` | 1186 | `52cbd267bf3437ea` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_專家角色職位與專精領域總表.md` | 803 | `bf41063fb3acbf38` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md` | 2428 | `bfbd461115253d55` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md` | 4636 | `8032d76d6ce36e99` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md` | 5216 | `f81ed77726783835` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG｜整合校正十問.md` | 832 | `01a3f2c933fe72a8` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 2166 | `db3fe55e6336a9c5` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 1908 | `eae610cee1c79cae` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md` | 7182 | `f0eb41ae4593be8c` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SWOF_SQS-THC_PIPD-LS-PKG_全DOC藍圖.md` | 6273 | `3ddb214e9bc11525` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00_藍圖+skeleton.md` | 2658 | `98b920063bca40ac` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01_藍圖+skeleton.md` | 8097 | `359ac397bd15bf12` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02_藍圖+skeleton.md` | 10162 | `13571cd43a846d45` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03_藍圖+skeleton.md` | 5051 | `77708a5e90525e19` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-04_藍圖+skeleton.md` | 4032 | `1024a0d3b8c391fc` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-05_藍圖+skeleton.md` | 2709 | `bc00ee320a48a6d7` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-06_藍圖+skeleton.md` | 4430 | `7031e8402e1048da` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-07_藍圖+skeleton.md` | 3196 | `d9fc56ea4bcfb538` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-08_藍圖+skeleton.md` | 2515 | `dc8f041dd769098b` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-09_藍圖+skeleton.md` | 3607 | `5009326b41c86d3c` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-10_藍圖+skeleton.md` | 3746 | `73a1071ce068b28d` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-11_藍圖+skeleton.md` | 4103 | `fdd91c87c1142395` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-12_藍圖+skeleton.md` | 3287 | `6cab7c68395aead7` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-13_藍圖+skeleton.md` | 3560 | `b3a8eee811f261ea` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14_藍圖+skeleton.md` | 3844 | `d7d9c3b8069251ca` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-15_藍圖+skeleton.md` | 2261 | `e1b741a0eb31961f` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16_藍圖+skeleton.md` | 3859 | `443972dfd077e067` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17_藍圖+skeleton.md` | 3488 | `e859efadd69a9fa9` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-18_藍圖+skeleton.md` | 3597 | `5c68037b286ec6b8` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-19_藍圖+skeleton.md` | 2820 | `f268c9e5ee415d2f` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20_藍圖+skeleton.md` | 3723 | `22b0292980e698cc` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21_藍圖+skeleton.md` | 2520 | `fca742f5d605c97f` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22_藍圖+skeleton.md` | 1681 | `95e4b7dcb98f6da8` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23_藍圖+skeleton.md` | 1842 | `89ccdebc0373726d` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24_藍圖+skeleton.md` | 3671 | `d7b50924a0e9e305` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25_藍圖+skeleton.md` | 1656 | `a810c5790d9cd2ed` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26_藍圖+skeleton.md` | 2067 | `153fd51dff7551fd` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27_藍圖+skeleton.md` | 1089 | `e6a569a18f0ad777` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28_藍圖+skeleton.md` | 2060 | `e11daf70126248d6` |
| R6_SWOF_ARCHIVE | `【6】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29_藍圖+skeleton.md` | 10714 | `c3bb68684b4d9851` |

<!-- /SOURCE_INDEX_APPENDIX -->
