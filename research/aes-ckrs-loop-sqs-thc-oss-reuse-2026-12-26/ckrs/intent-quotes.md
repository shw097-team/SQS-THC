# Intent Quotes（原意、痛點、需求、目標與限制；精確 locator）

> 短引只為導讀定位；完整 context 回原始行。來源均為作者端設計/研究文件，不代表 Owner 核准或 runtime。

## 1. 用戶被動／原始意圖（重用外部輪子、避免重造）

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1880`
  > 有許多功能、基礎設施、項目，並不需要我們自己「設計、製造、寫代碼、接線」，其實可以最大化的運用外界現有輪子/開源/工具/方案/平台/基座/方法論
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1882`
  > 不過度治理、不過度工程化
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L489`
  > 不自己重複造外部現有可用輪子、整合導入近3個月討論熱度高的開源工具/方法
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L503`
  > 可大幅整合導入使用「HERMES / CODEX 、外部開源/插件/工具/套件、外部實際整合方案應用」的原生能力，避免自造輪子和重工?
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L506`
  > 是否有原本要自己「設計、建立、接線、整合」的項目，已經可以直接大幅整合使用現有最新"輪子/開源/技術選型/工具/套件/插件/方法論/方案"，減少重工/重設計，可縮短整個開發實作的時間?
- `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md:L8`
  > 是否有「自己造輪子，重複自造現有外部工具現成可用的"功能、架構/框架、工作流、流水線、角色、SKILLS、RUNTIME、治理....等等實作內容項目」的潛在風險?
- `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/SQS-THC Agent Engineering 三方案整合收斂鑑定.md:L10`
  > 以「不自己造輪子、加速SQS-THC落地可用，整合使用外部工具現成架構&功能，提升SQS-THC的功能表現，低磨合、功能導向優先、高效輕便治理、符合SQS-THC的設計原意」為方向

## 2. 產品原意與安全起點

- `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70`
  > SQS-THC = SQS Conformance Envelope + TW-ICT FSDT Financial Contract Kernel + TW-ICT RBWI Operational Contract + Spartoi AgentOS Control Truth + Hermes Manager／Host + Codex Bounded Worker + AQT Assurance Interface + XQ／XS Read-Radar-Watch-Manual Adapter + Talebian Survival Guard Policy Pack
- `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L75-L81`
  > operating_mode: RADAR_ONLY; broker_write_enabled: false; autonomous_order_submission: false; human_in_the_loop: MANDATORY; external_actions: OFF; live_status: BLOCKED
- `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`
  > 非目標包括：建立第二個 Financial Kernel；把 Hermes memory 當 control truth；把 XQ UI／log 當 Execution Book of Record；把工具人氣當 admission；以 checksum 取代 semantic/runtime evidence；以 human approval 覆寫 survival/security/rights veto

## 3. 設計／升級原意與邊界

- `R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L75`
  > 保留必要治理，刪除治理副本；保留能力，刪除重複控制面；直接使用成熟工具，只自行建造不可外包的權威邊界。
- `R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L600`
  > | R-01 | Reuse capability, not authority | 外部工具提供能力，不取得 owner truth |
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L436-L442`
  > 五金融 Narrow-waist：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation；安全因果：Rights/PIT → MethodVariant → Candidate → R09 Veto → R00 Human → OrderIntent → ProviderAttempt → Broker ACK/Fill → Position/Cash/BookOfRecord → Reconciliation
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`
  > 用盡可能薄的單機 Windows／Hermes 原生能力…讓 SQS MVP／Full 在 GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF 仍可用
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31`
  > claim_ceiling: AUTHOR_DESIGN_ONLY; original_reader: UNBOUND; host_target: Hermes v0.23.2; host_state: HOST_PENDING; repo_binding: REPO_UNBOUND; fin_order: DENY

## 4. 外部工具與衝突

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52`
  > 原 Owner/BASE → Native → 已准入 OSS → thin adapter → 有 Need/FitGap 的新套件 → 有證據才新增服務
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1107`
  > 兩來源若 HARD 對 DEFER_WITH_TRIGGER 衝突，不自動變成 EVAL，列 HARD_SOURCE_FITGAP_HOLD 等原 ECP Writer/Owner 核查
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1109`
  > 下列 440 表是設計施工矩陣而非外部元件採購表；不會在本次對真 Repo 安裝任何套件。
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L449`
  > NEG SBOM 當 R18 Publisher
- `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L586`
  > broker_live_submit 禁建任何 Token/Connector；submit/replace/cancel/modify 全數 DENY

## 5. R4 專業方法／限制短引

- `R4_PRO_TECH_DOC/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-01_2026-07-28_r2.md:L94`
  > 六Gate形成非補償順序：G1/G4/G5硬否決 → G2受理順序 → G3上下行分離 → G6跨期驗證。任何綜合分數只能在硬否決全部通過後使用。
- `R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md:L38`
  > CH-20 可以提出最佳化與配置方案，卻不能自行批准其風險；CH-21 可以拒絕、要求減碼或暫停，卻不能把自己的風險偏好偽裝成 Alpha 研究。
- `R4_PRO_TECH_DOC/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md:L94`
  > 禁止名稱相似→同義、圖形相似→同 predicate、較新來源→自動 supersession、價格幾何→可見訂單、model label→交易授權
- `R4_PRO_TECH_DOC/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-00_2026-07-27_r1.md:L79`
  > 教育與可重現研究優先、模擬/人工次之，半自動/限額自動交易只在獨立授權後；AI 是候選貢獻者非資金所有人/風控/法遵/Publisher