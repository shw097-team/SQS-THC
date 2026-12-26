# Intent Quotes（原意、痛點、需求、目標與限制；精確 locator）

> 短引只為導讀定位；完整 context 回原始行。來源均為作者端設計/研究文件，
> 不代表 Owner 核准或 runtime。

## 1. 原始意圖／產品定位

- `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70`
  > SQS conformance、FSDT kernel、RBWI、Spartoi AgentOS、Hermes、Codex、AQT、XQ/XS、Talebian guards 的產品公式。
- `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L75-L81`
  > 「首發安全起點是 RADAR_ONLY、broker write 關閉、外部動作關閉、強制 HITL，live 被阻斷」。
- `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md:L38-L46`
  > 「SQS-THC-first／SQS-constrained 下的權威守恆、typed contract、受限智能體、獨立驗證與 survival veto」。

## 2. 設計／升級原意

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L11-L18`
  > 「claim_ceiling: AUTHOR_DESIGN_ONLY」「original_reader_ack: NOT_OBSERVED」「native_host: NOT_PROBED」「independent_checker: NOT_RUN」「release: NOT_GRANTED」「financial_order: DENY_UNLESS_SEPARATE_ORIGINAL_AUTHORIZATION」。
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126`
  > 「語義五窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`
  > 「用盡可能薄的單機 Windows／Hermes 原生能力…逐步拆除 FHS 通用工程硬依賴；讓 SQS MVP／Full 在 GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF 仍可用」。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31`
  > 「claim_ceiling: AUTHOR_DESIGN_ONLY」「original_reader: UNBOUND」「host_target: Hermes v0.23.2」「host_state: HOST_PENDING」「repo_binding: REPO_UNBOUND」「fin_order: DENY」。

## 3. 使用者痛點／需求／目標

- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L71-L96`
  > 五類金融產品痛點 D-P01..D-P05 與工程/文書/跨產品整合痛點 P05..P12。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L50-L65`
  > 「JTBD-F」「JTBD-E」與盤前/盤中/事後 Before→After 表。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L130-L177`
  > I/P/G/F 需求原子帳；「每項可被獨立拒絕、不得以功能名代替風險授權」。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L382-L397`
  > NoTradeCompliance、PITLeakageCount、RightsViolationCount 等量測綱與反例，明示「不是本回合實測結果」。

## 4. 技術選型／外部輪子

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L7`
  > 「主 Host 指定：Hermes v0.22.5（不是 v0.22.6/0.22.7；本機實際 Host 尚未取得）」。
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1107`
  > 「唯一鍵 = 原 Namespace::原 ID，不按名稱合併 … 440 表是設計施工矩陣而非採購表」。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L368-L390`
  > 17 技術區塊、Reuse-first／NoFit／VersionPin／成本/退出規則。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519`
  > R5 SST 11-21 的具名候選與版本：Hermes v0.23.2 TARGET、OpenSpec v2.1.1 AUTHOR_CANDIDATE、Spec Kit v1.4.3、Superpowers v7.0.2、gstack v1.102.1.0、GSD v1.22.0 等，全部 `NOT_INSTALLED/UNVERIFIED`。

## 5. R4 專業域語料（G0 方法）代表短引

- `R4_PRO_TECH_DOC/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md:L53`
  > 「生存優先的非對稱暴露工程」是本輪 AIKD 整合標籤，非塔勒布原書逐字理論名。
- `R4_PRO_TECH_DOC/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-01_2026-07-28_r2.md:L94`
  > 六項 Hard Gate 採非補償順序；任何綜合分數只能在硬否決通過後使用。
- `R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-09_2026-07-24_r1.md:L307-L309`
  > 「PolicyIntent 不能直接成為 Order；PortfolioIntent 與 RiskDecision 由 DOC-13 產生，DOC-14 才能把批准意圖轉為 OrderIntent。」
- `R4_PRO_TECH_DOC/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md:L94`
  > 禁止名稱相似→同義、圖形相似→同 predicate、較新來源→自動 supersession、價格幾何→可見訂單、model label→交易授權。
- `R4_PRO_TECH_DOC/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-00_2026-07-27_r1.md:L79`
  > 教育與可重現研究優先、模擬/人工次之，半自動/限額自動交易只在獨立授權後；AI 是候選貢獻者非資金所有人/風控/法遵/Publisher。
