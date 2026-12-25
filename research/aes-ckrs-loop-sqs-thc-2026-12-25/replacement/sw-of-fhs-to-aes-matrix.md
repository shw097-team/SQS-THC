# SWOF / FHS → AES 1.0.0 全棧／全內鏈取代矩陣

> 法位：本研究整合映射，不是 AES、SQS-THC 或金融 Owner 的正式變更核准。
> `SWOF`、`FHS` 在本報告依授權前提視為「尚未實作、無證可行的基座／技術」；
> 因此本表只把其文件中可辨識的功能需求重新表達為 AES full-stack 可承接的
> contract/control/verification 元件。它不把設計文件或結構 receipt 升格為
> runtime、production、live-trading、host attestation 或獨立金融核准。
> 表內「SST_PLP」縮寫指
> `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md`。

## 1. 邊界先行：AES 取代什麼、不取代什麼

AES 1.0.0 是可落地（本機 `TEST_ENV_ONLY`）的 **thin native-first control plane +
雙核心（AES-CKRS、PA-ASES）+ 三個功能外掛（CKRS、Blueprint Compiler、FDE Stack）
+ 七個 JIT duties**。它適合取代 SWOF/FHS 的工程控制、研究、驗證、工具准入、
任務派送、交接與效果治理需求；它**不接管** SQS-THC 的金融契約真理、
Five Clocks 語義、R09 風控硬否決、R00 人類授權、R13 券商世界事實或任何
production/live 責任。這些仍是原金融 Owner 的單一寫作者。

歷史來源也給出同一方向：SST_PLP r2 明言「保留原五 Kernel 金融產品……逐步拆除
FHS 通用工程硬依賴；讓 SQS MVP/Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF`
仍可用」，並把 `src/kernel/fsdt` 保留為 financial contract 單一寫作者。
（`R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`、
`L330-L340`、`L607-L618`）

更強的邊界原文：SWOF DOC-03 明定「金融事實之唯一 canonical writer 屬 SQS Finance
Domain／source-resolved `src/kernel/fsdt`，HGK WorkOrder、PIPD lifecycle、
Fabric effect 與 SWOF 投影不得在自己的命名空間再主寫金融真理」
（`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md:L304-L338`）。
SWOF DOC-14 亦把 Shared Fabric 的許可效力限制為「寫入本地設計／觀測 receipt」，
不是世界效果，且不得攜帶 human_approval/risk_clearance/broker_fill/order_action
（`R6_SWOF_ARCHIVE/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md:L110-L129`）。

此外，R6 的 10 問/50 D-ID 只有 D-033/D-044/D-075 三條 locked，其餘 47 條未經
Owner 核准（`Owner approvals=0/47`），claim ceiling 為 `DESIGN_RESEARCH_ONLY`
（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md:L26,L46`）。
因此本表的每一列都是研究提出的新映射，必須經 Owner/HGK scoped WorkOrder 才能變成
正式工程變更。

## 2. FHS 七根依賴 → AES 原生控制鏈

| 原 FHS/通用工程需求 | 起點（archive） | 用 AES 1.0.0 取代後的契約 | 保留的失敗／負例 | 驗證 receipt 與限制 |
|---|---|---|---|---|
| startup：不能因 FHS init 缺失而中止 | SST_PLP `RC01/L151`、七根表 `L374` | Native Codex Goal + AES GoalCard/GoalBinding；CKRS brief 可先 `SOURCE_READ/DRAFT`，不需先啟動外部基座 | FHS 斷線不得成為普通研究的硬前置；缺 host capability 要明示 `HOST_PENDING` | `host-receipt.json`（LOCAL_PROCESS_PROBE，非 host attestation）；AES `plan/import-native` |
| build：build 不被單一外部治理票鎖死 | `L375` | Git + Python + AES TRC 工具准入的目標契約（`python`、`git`、`pytest`、`node`、`mise` 等 8 項），每項要求 pin/probe/consumer/rollback（本機 TRC verdict=`FAIL_CLOSED`：`TOOL_CONSUMER_RECEIPT_MISSING:T206`／`TOOL_PROBE_REF_INVALID:missing`；此列不是已驗收） | 無權限或 SHA/版本不符不得宣 build qualified；不把工具存在當已消費 | `core/toolchains/r14-toolchain.json`；TRC `tools project/verify` |
| CI：CI Green 不得冒充獨立 checker | `L376`、`L48-L53` | AES Verification JIT duty + AcceptanceReceipt/ReviewerReceipt（fresh、read-only、no-repair）+ CKRS report-audit | `CI_PASS`/自評不得升格 `ACCEPTED` 或 R16；結構 receipt 只到 `TEST_ENV_ONLY` | `orchestrate verify-accept`、CKRS `report-audit.json`、`manifest-verify` |
| profile：角色 profile 不等於金融權威 | `L377`、`L143-L145` | AES LaneMatrix 的 bounded `researcher` / `verifier_readonly` + host-native subagent；每個 child 有 disjoint write_scope/time bound | profile 名稱 `risk` 不得持有 R09 veto；subagent 不得變第二 canonical writer | `lanes.json`、Delegation/Lease receipts、`activation.json` |
| runtime：不能有第二 dispatcher／queue | `L378`、`L174` | Native Codex 是唯一 scheduler；AES thin control plane 只記 ticket/grant/lease/effect；CKRS O0–O8 是動態 DAG，不是 daemon | 雙 dispatcher、同 effect 盲重送、越界 subagent 一律 fail-closed | `control/state.db`、DispatchTicket/ExecutionGrant/EffectAttempt、`jit-state.json` |
| GENIE／SWOF shared fabric：可選、不得變成核心硬依賴 | `L68`、`L555-L572`、`L1348-L1359` | AES-CKRS research handoff + read-only evidence/projection contracts；`SQS_ONLY`/`CKRS-only` 模式可獨立完成研究 | Port 不得新增 R09/Issuer 權限；`ProviderOFF` 不得使 SQS 核心失效 | CKRS brief/manifest/binding；AES `--ckrs-binding` activation |
| DEV-admission：repo 寫入/世界效果必須有最小權限 | `L380-L382`、`L610-L620` | AES PlanRevision(CAS) → LaneLease/ExecutionGrant → bounded effect → readback；Plan/Scope 變更令 stale review/acceptance 失效 | 無 grant 或授權過期寫入＝DENY；UNKNOWN effect 先 reconcile；不得 `git push --force` | `orchestrate grant/verify-grant/effect-*`；AES state receipts |

## 3. SWOF 八 Shared Ports → AES 可替換承載（不是新金融權限）

| 原 Port／功能需求 | SWOF 設計（archive） | AES 1.0.0 / CKRS 0.7.0 取代承載 | 不可越權邊界 |
|---|---|---|---|
| SW-01 FinancialDecisionProjection | SQS report → SWOF 只讀投影 | CKRS canonical report + evidence ledger + AES manifest/handoff；每條財務結論附 source locator 與 claim ceiling | 只讀投影，不得回寫 Financial Truth；`no_trade=true` 不得被下游升格 Trade |
| SW-02 CapabilityResultEnvelope | GENIE tool/knowledge → SQS 只讀 evidence | AES ToolRealization receipt（TRC）+ CKRS evidence/challenge result + `evidence-ledger`；引用/摘要/digest 可重驗 | citations 不是金融 Oracle；工具 receipt 不是 R16 資格 |
| SW-03 BoundedTaskExchange | Hermes↔GENIE 有預算/期限 REQUEST/RESPONSE | AES DispatchTicket + DelegationReceipt + LaneLease + budget/work_scope；CKRS JIT node ticket | 無新 issuer；`action=broker_submit` 永遠 DENY；不得把 task ticket 當 DEV Permit |
| SW-04 RiskSummaryProjection | R09 → 只讀 veto 摘要 | AES 只可保存/投影「原 R09 owner 的 veto evidence」為 read-only claim；以 scope/constraint card 顯示 | AES 不是 R09、不能生成 veto 或解除 veto；NoTrade/ABSTAIN 是合法終態 |
| SW-05 ScreenObservationEnvelope | FDA/XQ 只讀畫面觀測 | CKRS `operator-fed-intake` 若僅平台文字，明標 `OPERATOR_FED_NOT_DIRECT_FETCH`；真截圖/窗口 raw 未授權則 `NOT_PERFORMED` | 畫面截圖/UI ACK 非 BrokerFill；禁止 zero-mouse/未授權 GUI 操作 |
| SW-06 DomainOracleProjection | Domain oracle/synthetic fixture → assurance | CKRS `evidence-verify`/`evidence-challenge` + AES acceptance cases/oracle digest/reviewer receipt（只作本地結構） | mock/synthetic oracle 不得稱 R16 qualified；未做語義對齊＝`NOT_PERFORMED` |
| SW-07 ContractHandoffEnvelope | PI/PD/Admission 只讀交接 | AES GoalBinding + PlanRevision + activation + CKRS binding + DeliveryManifest/handoff；所有 digest/hash 可讀回 | handoff 不是執行許可；`effect_prohibited` 必須保留 |
| SW-08 ExternalFactProjection | R13 已對帳 broker fact 只讀摘要 | AES 不在範圍內重建外部世界；只可收錄已授權的 read-only raw hash/locator/attestation，並標 `UNVERIFIED` 或 `OUT_OF_SCOPE` | 券商回執/持倉/成交真相仍屬原 R13；AES 不能自行合成 broker fact |

## 4. SWOF 工程生命週期／PIPD 需求 → AES 全內鏈

| SWOF/PIPD 需求 | 歷史來源要點 | AES 1.0.0 全棧取代 | 保留／未替代 |
|---|---|---|---|
| IntentCard → SourceFreeze → ProfileBinding | 主線規劃採 PIPD v1.1 八技能、SourceFreeze、Profile、ClaimCeiling | Owner 問題 → AES GoalCard/GoalBinding（objective、constraints、verification、stop_conditions、scope_ref）＋ CKRS `brief.json` OutcomeContract/scope/dimensions | PIPD 原法位不是 AES 自造；此研究只作候選對應；正式 PIPD 仍需原 Owner/Reader |
| SF-EELS 雙閉環／PIPD 62 CH／v1.1 八技能／PI-PD compiler 角色 | R6 主線要求金融語義、SourceFreeze、PI 18 區、PD-10 late binding、ECP/TQAEP 由原 Owner/Reader 接收（`R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L81-L123,L200-L275`） | 可由 AES Blueprint Compiler（OIRP→SBB→AMBP 2.0→OpenSpec→ABAR）+ PlanRevision/closure/handoff 承接其**結構編譯／需求追蹤／檢查點** | 原 PIPD normative PI/PD/ECP/TQAEP 法位、Original Reader ACK、R16/R18 簽署與金融 domain 責任**不可**由 AES 自簽替代 |
| PI → PD → ECP → TQAEP 流程 | 要求需求原子、late binding、effect-bounded ECP、獨立 TQAEP | Blueprint Compiler（OIRP→SBB→AMBP 2.0→OpenSpec→ABAR）＋ AES PlanRevision/CAS → Grant/Lease → Effect → Acceptance | 真 repo late binding、獨立金融/工程 Receiver acks 未證；Blueprint 只產生結構工作，不是金融核准 |
| 需求原子化與驗收 | 複合要求逐原子，各有 Owner/Reader/POS/NEG/first-fail | AES RCC closure contract（REQ→capability→task→case）+ acceptance cases；CKRS 每 material claim 有 locator/evidence axes | RCC 為 `STRUCTURAL_PASS_ONLY`，不是語義正確性證明 |
| 原子研究與證據 | SWOF 要求 207/243 來源 SHA 掃描、locator、反證、claim ceiling | AES-CKRS 0.7.0 OutcomeContract + O0–O8 動態 DAG + 14 query-ledgers + corpus inventory + evidence challenge + manifest | 本次真正讀到 487 檔 metadata；語義深讀集中核心文件，不能宣稱逐行讀完 13.6M CJK |
| 多專業視角／角色覆層 | 20 roles/21 skills/12 WorkSurface，角色是視角不是額外主體 | Native subagent 並行（3 active）＋ AES LaneMatrix 4 lanes；Dynamic 3+1 verifier；Main 唯一 canonical writer | 同一模型的多角色不構成真正獨立 human checker；k 只作 fresh internal verifier |
| 工具/OSS/provider 准入 | 54 TECH/440/513/378 等，不把名稱當能力 | AES TRC + r14 toolchain（8 mandatory ACTIVE，含版本/executable SHA/consumer/Rollback）+ SBB decision | 本研究只證明掛載 stack 的 local receipts；不代表 SQS-THC 已安裝/驗收所有外部工具 |
| Harness / JIT / 自進化 | SWOF 四飛輪、六自能力，但缺 bounded 實作證據 | AES JIT seven duties：Context、Skill、Harness、Trajectory、ToolRealization、Verification、Evolution；Native scheduler、bounded rounds/strategies | Evolution 只可在 bounded prefab/replay 條件；本輪不提出自我改寫金融策略 |
| 世界效果與 recovery | 未知 GUI 效果/UNKNOWN effect 要 fail-closed，不能盲重試 | AES EffectAttempt 狀態機 `IN_FLIGHT/APPLIED/UNKNOWN/NOT_APPLIED`，`UNKNOWN` 先 reconcile；RoundGuard max 3 rounds/2 strategies | 本研究不操作券商/GUI/下單；`FIN_ORDER=DENY` 保留 |

## 5. 交叉風險判定（需在後續開發保留）

1. **最高風險是雙控制面／雙 writer**：若把 AES Goal/Plan/Grant 與 SQS-THC
   的 HGK/WorkOrder/Financial Truth 混為同一權威，會產生第二 control plane。
   正確邊界是「AES＝研究/工程執行控制；SQS-THC＝金融 product/domain truth；
   原 Owner/Reader 保留正式核准」。
2. **第二風險是把 AES 結構 receipt 當 semantic/host/production PASS**：
   local doctor/activation/manifest 都是 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。
3. **第三風險是研究 corpus 內對 AES/CKRS 幾近零覆蓋**：inventory 中 `AES` 30
   次、`CKRS`/`AES-CKRS`/`PA-ASES` 0 次、`FHS` 54 次且集中在最新 SST_PLP；
   因此 SWOF/FHS→AES 是本研究的新映射，不是歷史已採納事實。
4. **第四風險是對 SWOF 文件樂觀宣稱的誤讀**：archive 本身明言
   `claim_ceiling: DESIGN_DRAFT_AUTHOR_STATIC_CHECK`、`owner_approval: UNBOUND`、
   `repo_context: NOT_LATE_BOUND`、`checker_execution_receipt: NOT_AVAILABLE`；
   不能把它的「全量」設計文字當實作完成。
5. **第五風險是外部事實缺口**：R13 broker facts、R09 real veto、XQ 真 host、
   live rights、production cutover 都未被本次授權/執行；必須維持 `DENY/OUT_OF_SCOPE/HOLD`。

## 6. 遷移順序（建議，不冒充已執行施工）

1. **P0 凍結邊界**：把 SQS-THC `src/kernel/fsdt` 設為 financial contract 唯一
   writer；AES 只讀金融輸出與寫研究/工程 receipts。
2. **P1 建最小薄契約**：GoalCard + PlanRevision(T01..T12) + LaneMatrix +
   HostReceipt + CKRS brief/JIT；先跑離線研究與驗證。
3. **P2 接管 FHS 七根**：startup/build/CI/profile/runtime/GENIE/DEV-admission
   逐根建立 AES native contract + 負例（缺 FHS/GENIE 仍可離線研究）。
4. **P3 接管八 Ports**：先 SW-02/03/06/07（工具、任務、oracle、handoff），
   再 SW-01/04/05（決策、風控、屏幕投影）；SW-08 只做 read-only 外部事實證據，
   永不由 AES 自證 broker truth。
5. **P4 真實 late binding**：由具權 Owner 在原 Repo attach actual
   `HEAD/ACL/dirty/PolicyEpoch`，把 PROPOSED 改成 scoped WorkOrder；在此之前
   全部停留 `DESIGN/DRAFT/LOCAL_TESTED`。
6. **P5 產業化／production gate**：需外部獨立審查、真 host/資料/Broker raw、
   license/rights、rollback 演練；不在本研究 claim ceiling 內。
