# 三來源交叉比對與鑑定綜合

> 本檔是 Main 的整合工作台（canonical report 的證據附件），不是第二份
> canonical report。所有 R# locator 指向授權來源；`FACT` 有原文，
> `INFERENCE` 是本研究的判斷，`HOLD` 是未證／待 Owner。
>
> 編輯縮寫圖例：`R6 主線`、`SST_PLP`、`R1 DOC-00`、`R2 交叉鑑定` 分別對應
> canonical report §15 所列完整路徑；完整可移植 locator 見該節 claims table。

## 1. 來源家族與年代

| 家族 | 檔案／bytes／lines | 檔案年代 | 角色 | 立即邊界 |
|---|---:|---|---|---|
| `R6_SWOF_ARCHIVE` | 71 / 70,519,686 / 391,063 | 設計主體 2026-10、最新 SST_PLP r2 2026-11-21 | 以 SWOF/PIPD 工程生命週期與 FHS Exit 為主角度 | 最新 SST_PLP 自標 `claim_ceiling: AUTHOR_DESIGN_ONLY`、`original_reader: UNBOUND`、`repo_binding: REPO_UNBOUND`、`owner_decisions: PENDING` |
| `R1_SQS_THC` | 102 / 127,592,641 / 845,324 | 2026-07-31..2026-08-27（有日期檔名） | SQS-THC 工程、FSDT、ECP、專業技術主文 | 大量是 r2 重寫與作者側 self-check；來源自標 runtime/paper/shadow/live 多為 NOT_RUN/BLOCKED |
| `R2_DESIGN_INTENT` | 314 / 55,830,316 / 445,205 | 2026-03-18..2026-08-09（有日期檔名） | 原意、討論、整合收斂、SSOT、P0-CIP/RBWI 控制包 | 有 29 組完全相同 SHA-256 鏡像；討論稿／鑑定稿不是批准 |
| 合計 | 487 / 253,942,643 / 1,681,592；CJK 13,603,123；unique SHA 456 | — | — | 全量只做 metadata/hash/keyword map；深讀集中在高權威核心文檔 |

`FACT`：最新 SST_PLP r2 的 frontmatter 直接宣告其法位與待辦：
`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31`。
它同時在 L68 定義「逐步拆除 FHS 通用工程硬依賴」且讓
`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 下 SQS 仍可用。
`INFERENCE`：因此 R6 最新文檔不是在證明 FHS/SWOF 已可行，而是在提供「移除依賴」的設計命題；
把它誤讀成已驗收基座會反轉原意。

## 2. 三來源的共同核心（AGREE）

| 共同命題 | R6（SWOF/archive） | R1（SQS-THC current） | R2（design intent） | 研究判斷 |
|---|---|---|---|---|
| 唯一產品主權是 SQS-THC 的金融 domain，不是 SWOF/AQT/XQ/AgentOS | 主線 §1.2：唯一金融產品、SWOF 作 Shared Fabric，不得建第二 Product；`R6.../P0/R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L66-L69` | SQS DOC-00 非目標：不得建第二 Financial Kernel、Hermes memory 非 control truth、XQ UI 非 BoR；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140` | 最終整合交叉鑑定：FSDT 是唯一金融 Kernel，三方案不可並列施工；`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md:L50-L68` | **核心共識**；AES 只可做研究/工程控制，不得成第二金融 writer |
| 生存先於收益、獨立風控硬否決、NoTrade/ABSTAIN 是合法終態 | SST_PLP RC08 防 R09 veto 被模型改寫；`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L158`；SWOF Archive 主線核心鏈含 R09 VETO/R00；`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L96-L106` | FSDT DOC-01：資本/權利/控制/責任 ruin 先於收益，收益不能抵銷吸收狀態；`R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md:L82-L91,L165` | P0-CIP 總藍圖 Preserved pain 明確列「金融時間/風險語義遺失」；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md:L80` | **不可降級不變量**；AES 不可生成/解除 R09 veto |
| 人類授權、HITL、禁自主下單 | SWOF 核心鏈 order intent→R00 human→bounded token；`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L99-L104`；SST PLP `broker_live_submit` 零正例；`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L586-L588` | SQS DOC-00 非目標不得 broker write；DOC-05/ECP 以 HITL/typed effect 約束 | R2 討論與整合累積要求 HumanGate 掌握不可逆副作用；`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md:L54` | **安全硬邊界**；本次研究只研究，`FIN_ORDER=DENY` 保留 |
| 交易真相不可由 UI/Paper/模型冒充；資料 PIT/rights/time 必須可回讀 | 核心不可降級式：Computed≠...≠BrokerACK≠Fill≠ReconciledBoR；`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L122`；RC07/RC10；`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L156-L160` | ECP DOC-03 Five Clocks/PIT；ECP DOC-10 External Execution Facts/BoR；FSDT DOC-01 survival/risk；見 R1 inventory 與 lane | P0-CIP Preserved pain：Paper/CI/hash 被誤升格；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md:L80` | **Domain truth 不可被 AES 取代**；AES 只做 evidence/effect control |
| 不要多套重複控制面／工廠；薄契約、現有輪子 adapter、可逆升級 | SST PLP RC02/RC06/RC18、非目標 L174；SWOF 主線 §1.2 非目標 | SQS DOC-05 Typed Delivery/Host/Worker/Harness；DOC-00 13-DOC/36-H1 責任面 | 三組整合交叉鑑定 L22：同一控制面三度描述、Gate/Phase 分叉、工具表多份化為主要風險；L68 建議收斂 | **架構共識**：AES thin control plane 對應此共同的 anti-overengineering 原意，但須避免與 SQS/HGK 形成雙控制面 |
| 文件／hash／設計 PASS 不等於 runtime／實作／production | SWOF 十問 §0、§3、TT-001..016；SST_PLP L37/L62/L70 | SQS DOC-00 L71/L103；FSDT DOC-01/05/12 區分 design vs runtime | R2 交叉鑑定 L24、§00.2「名詞不等於涵蓋」；`R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md:L73-L84` | **證據層級分離**；本研究只宣稱 corpus research + local structural receipts |

## 3. 三來源的分工與差異（COMPLEMENT / CONFLICT）

### 3.1 R2：最接近使用者原始意圖與整合取捨

- `FACT`：R2 的「必須涵蓋」文件把 must-cover 定義成
  `Why`→`Who owns truth`→`What`→`How`→`Failure`→`Evidence`→`Change`→`Consumer`
  八問，並定義 C1–C8 的 FSDT 主權、Coding SPEC→Financial SPEC、防過度工程等
  Mandatory Coverage Gate（`R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md:L58-L84`）。
- `FACT`：三組整合交叉鑑定指出，三份方案各自都自稱不建第四 Stack，
  但「一致」不等於「可直接並列施工」；主要重疊是同一控制面被三度描述、
  Gate/Phase 命名分叉、工具決策表多份化、Quant/Software Assurance 邊界不清、
  Knowledge/SRE/Release 重複落地（同檔 `L22-L24`、`L59-L68`）。
- `FACT`：SQS-THC 討論-5 明確區分產品身份與 Runtime/Worker 執行身份，
  並反對把整個 Runtime 都歸為 Codex 或由某一 Agent Host 擁有整個產品
  （`R2_DESIGN_INTENT/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md:L82-L110`）。
- `INFERENCE`：R2 的原意不是「先堆一套最完整的 AgentOS」，而是
  FSDT 金融 Kernel 先行、控制面薄、Spartoi/Hermes 等只做 bounded 重用；
  這比 R6 的龐大 PIPD/Shared Fabric 設計更接近使用者要的單人可操作價值。

### 3.2 R1：最接近現行工程與技術邊界的「產品事實層」

- `FACT`：SQS-THC DOC-00 非目標明文禁止建立第二 Financial Kernel、
  把 Hermes memory 當 control truth、把 XQ UI/log 當 Execution Book of Record、
  把工具人氣當 admission、以 checksum 取代 semantic/runtime evidence
  （`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`）。
  同一 DOC-00 又明言本版是作者側正文重建，不能宣稱 runtime/paper/shadow/live 已做
  （`...DOC-00...:L71`；frontmatter 尚可核對）。
- `FACT`：FSDT DOC-01 把生存條件置於收益條件之前，且明文不能被加權抵銷；
  模型/策略/成本/執行器/Agent 只可提供受限輸入
  （`R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md:L82-L91,L165`）。
- `FACT`：R1 的 ECP 文檔集列出具名主權：Five Clocks/PIT、台股制度、
  ICT price objects、Independent Risk/Human Authority、OrderIntent/ExecutionPlan、
  External Execution Facts/Reconciliation/BoR、Role/SoD 等，形成跨 DOC 的責任分界
  （可見 `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md` 等標題，詳細 lane report）。
- `INFERENCE`：R1 提供可直接作為「金融 domain 不可被 AES 取代」的邊界，
  但文件多為 r2/r3 重寫與 author-side self-check；沒有本次獨立 runtime 驗收。

### 3.3 R6：最接近工程生命週期與「移除 FHS 通用依賴」的目標架構

- `FACT`：SWOF 主體主軸把使命限定為 SQS-THC 唯一金融產品，
  原始痛點包括數百份語義重疊、重複 Gate/AgentOS/Factory、方法變體沒有
  實際確認時點、假風控 Veto/假 HA/假 checker、文件 PASS 被當 Live PASS
  （`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L64-L69`）。
- `FACT`：同檔把成功樣貌定義為可路由、原子可驗收的金融 Semantic Contract，
  並堅持 `KEEP/CONVERGE/REQUALIFY` 而非 reset；非目標包括第二交易 SSOT、
  第二 Risk Governor、自行推算 Broker Fill、全新 AgentOS、把 199 實體做成
  199 microservices、用 AI 擔任真實 R00/R09/R16/R18（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L68-L69`）。
- `FACT`：SWOF SPEC_LEDGER 反覆聲明它是 `DESIGN_CANDIDATE / REPO_NOT_BOUND /
  BROKER_WRITE_DENY`，`TEST 預期` 全是待執行 Oracle；無真 checker receipt
  不填 PASS（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L28-L30`）。
- `FACT`：SWOF 十問的 `owner_resolution_coverage=0/50`、`decision_mapping_coverage=50/50`
  只表示編出 50 個決策原子而非 Owner 已裁決；`REPO_NOT_BOUND`、外部 currentness
  未完整綁定（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG｜整合校正十問.md:L56,L66,L104-L121,L563`）。
- `FACT`：SWOF 主線 TT 清單 18 項中 TT-002/006/007/008/009/015/016 仍 OPEN/BLOCKED，
  明定缺真 Owner/Repo/市場權利/獨立 checker 時不能宣 production 或自動交易
  （`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L634-L657`）。
- `INFERENCE`：R6 雖有大量高價值需求工程與反例，但其法位自控嚴格，
  根本不能充當「已可行基座」；FHS 更是最新 SST_PLP 明確要移除的通用硬依賴。

### 3.4 lane 深讀後的增量裁決（Main 整合）

| 新發現 | 來源證據 | Main 裁決 |
|---|---|---|
| 47/50 Owner decision 未簽；Q08 SWOF 共用只是 OWNER_APPROVAL_REQUIRED 建議 | R6 十問回答 `L26,L46` | 不得把 SWOF 八 plane/Shared Fabric 說成已被 Owner 批准或已可行 |
| 金融唯一 writer 的文字邊界：`src/kernel/fsdt`；HGK/PIPD/Fabric/SWOF 都不能在其 namespace 主寫金融真理 | R6 DOC-03 `L304-L338` | 強制列為架構不變量；AES 只讀投影/控制 |
| SWOF DOC-14 的唯一允許效力是本地設計/觀測 receipt，不是世界效果 | R6 DOC-14 `L110-L129` | 八 Ports 全面 read-only 化；不得攜帶 human_approval/risk_clearance/broker_fill/order_action |
| PI/PD late binding 對本案是 `NOT_BOUND / NOT_RUN_DESIGN_ONLY`，PD-10 皆 `NOT_ADMITTED_DESIGN_ONLY` | R6 DOC-21 `L344-L366,L874-L896` | 本次不宣 PD_REPO_BOUND；AES late binding 前仍是 HOLD |
| 六 Receiver challenge 只證 candidate bytes，不授予 R00/R16/R18；BASE18 全部 ASSET_NOT_BOUND/HOLD | R6 DOC-24 `L35-L90`；DOC-28 `L39-L121,L1324-L1354` | 不以 ACK 替代金融/獨立驗收；AES handoff 與金融核准分帳 |
| R2 無 literal「五窄腰」；R6 DOC-00 與 DOC-16 列法不同 | R2 lane 掃描；R6 DOC-00 `L5231`；DOC-16 `L12217` | exact list 是 GAP-HOLD；保留「關鍵邊界各有唯一 writer」原則即可 |
| Five Clocks 多版本衝突；最新 ECP DOC-03 指定 FSDT DOC-06 canonical | R1 ECP DOC-03 `L443-L488`；FSDT DOC-06 `L396-L436`；R1 DOC-02/03/ECP DOC-09 不同 column sets | 列為 P0 design-gate：AES adapter 禁止猜測 alias；Owner 需 formal closure |
| ECP-5 自限 projection；ECP-6 依賴 SWOF lineage 欲升 operational authority；R1 正式 ECP 仍 static + independent re-audit NOT_EXECUTED | R2 ECP 討論-5 `L122-L164`；討論-6 `L565-L644`；R1 ECP DOC-01 `L1-L43` | 不宣 accepted cutover；ECP/RBWI/AES operational authority 由 Owner 裁決 |
| R1 SWOF 僅控制插件（skills/session policy），非金融/ICT truth | R1 ECP DOC-04 `L105-L119,L1701-L1712` | AES 取代 SWOF 最直接的目標是控制插件/路由，不是整體金融 domain |

## 4. 衝突與裁決矩陣

| 衝突／張力 | 來源證據 | 本研究裁決 | 後續 Owner/Gate |
|---|---|---|---|
| R6「全量 PIPD/Shared Fabric 生命週期」 vs R2「薄契約/不重複控制面」 | R6 主線 §4、§6；R2 交叉鑑定 L22-L68 | 將 PIPD 的完整性要求視為**需求來源**；實作承載收斂到 AES 薄控制面 + 原金融 kernel；不建第二 runtime | Owner 需核可 PIPD 原法位與 AES 的映射；本輪只 HOLD/TT |
| R1/HGK governance vs AES control plane | SQS README/AGENTS（repo snapshot）與 R1 文件均要求 HGK sole governance；R6 SST PLP 又說保留 Hermes native-first、移除 FHS 通用 HARD | AES 只能是**本研究/工程的 local control plane**；不得取代 HGK 的 normative/WorkOrder/release 權位，AES 輸出作為 HGK 可消費證據 | 正式導入前需 HGK Owner 的 ChangeSet/WorkOrder；本輪不宣正式接管 |
| R6 FHS Exit 程式設計 vs 沒有真 repo raw | SST_PLP L370-L382, L610-L620 明言 Proposed/REPO_UNBOUND | FHS 七根全部先映射成 AES 契約與負例，不宣已刪除或已驗證 | 真 repo late binding、AST/import/transitive edge 掃描、Windows host raw |
| R6「199/231 denominator 不可降」 vs 不要把 199 做成 199 services | R6 主線 L136-L146；非目標 L69 | 保留 denominator 為需求/本体清單；實作為少數薄 contract + 現有工具，不建 microservices | 需求→AES closure map 尚需 owner 與 checker |
| R1 文件自稱 financial kernel/實作狀態 vs 本次無 fresh runtime | R1 DOC-00 L71 自限；SST PLP L598 只讀 repo 歷史 | 將「已實作」分為 `DOC_CLAIMED`/`REPO_SNAPSHOT_OBSERVED`/`LOCAL_TESTED`/`INDEPENDENTLY_VERIFIED`；本報告只到前兩層 | 若後續工程需要，跑 canonical unittest/整合測試並由 fresh checker 讀回 |

## 5. 需求母數與降級風險（給下游）

1. **不能把 487 檔物理掃描當 487 個語義 PASS**：本研究 inventory 是
   bytes/hash/headlines/keyword 的完整覆蓋；核心深讀另由 3 個來源 lane 完成，
   未逐行語義審完所有 1.68M 行。
2. **不能把 199 Native/231 Crosswalk/54 TECH 等母數合併或去重相加為已驗收**：
   R6 SPEC_LEDGER 明言各母數「彼此不去重相加為已驗收 atom」
   （`...SPEC_LEDGER_DELIVER_r2.md:L49-L53`）。
3. **不能把 AES/CKRS 映射說成歷史已決議**：corpus inventory 的 `CKRS`/`AES-CKRS`/
   `PA-ASES` 命中為 0，`AES` 僅 30 次（且多在非核心段），`FHS` 主要集中
   最新 SST_PLP；因此 AES 取代是**本輪授權的新方案**，需 Owners 批准。
4. **不能把財務/風控/外部事實降級為文件處理**：AES 可以取代 FHS/SWOF 的
   engineering substrate/control plane，但不可取代 R09/R00/R13/R16/R18 與
   Five Clocks/PIT/RuleSnapshot/RightsEpoch。

## 6. 主結論（給 canonical report）

`SQS-THC` 的真正核心不是 SWOF/FHS，也不是任何 AgentOS/工具棧，而是
**以 FSDT Financial Contract Kernel 為中心的單一金融產品 + 可回讀證據 +
人類/風控主權**。R1 的現行技術與 ECP 文件提供 domain 邊界；R2 提供
原始意圖與反過度工程的整合取捨；R6 提供最完整的需求工程與 FHS Exit/
SWOF Shared Fabric 的設計反例。三者交叉後，AES 1.0.0 全棧最合理的角色是
**取代 FHS/SWOF 的工程控制、研究、工具准入、子代理並行、效果治理與交接**，
而不是取代 SQS-THC 的金融真相。這是本研究對 SWOF/FHS→AES 的核心鑑定。
