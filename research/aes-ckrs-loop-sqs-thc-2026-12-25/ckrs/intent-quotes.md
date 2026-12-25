# Intent Quotes（短引與精確來源）

> 短引只為方便閱讀與定位；每條仍應回原檔上下文。所有位置以 R# root 的相對路徑 + 行號表示。

## 1. 原始意圖／唯一產品

- `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L66-L69`
  > 「以 `SQS-THC` 作唯一金融產品，而不是把 SWOF、AQT、XQ 各自立為交易產品。」

- `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L68`
  > 「成功樣貌：有一份可路由且原子可驗收的金融 Semantic Contract……保留人類授權、獨立風控與外部交易事實。」

## 2. 設計／升級原意

- `R2_DESIGN_INTENT/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md:L58-L71`
  > 「FSDT 金融主權；外部工具只能 substrate/donor/adapter」「Ports/Adapters＋selected reuse；禁止 clone/second package manager/browser/runtime」

- `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`
  > 「逐步拆除 FHS 通用工程硬依賴；讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用。」

- `R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`
  > 「非目標包括：建立第二個 Financial Kernel；把 Hermes memory 當 control truth；把 XQ UI／log 當 Execution Book of Record。」

## 3. 傷害與反例

- `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md:L122`
  > 「`Computed≠ObservedMethod≠QualifiedSetup≠RiskAuthorized≠HumanApproved≠OrderIntent≠…≠ReconciledBoR`。」

- `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L157-L168`
  > 「Paper/GUI 誤為成交」「R09 否決被模型改寫」「FHS Exit 只用 grep」「重型治理壓垮 MVP」

## 4. 不可當作已驗收的來源自限

- `R6_SWOF_ARCHIVE/藍圖/SWO F_SQS-THC PIPD-LS-PKG_總藍圖.md:L8-L18`
  > 「`claim_ceiling: DESIGN_DRAFT_AUTHOR_STATIC_CHECK`」「`owner_approval: UNBOUND`」「`checker_execution_receipt: NOT_AVAILABLE`」
  （註：此為短引排版，正式 locator 為
  `R6_SWOF_ARCHIVE/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md:L3-L18`）

- `R6_SWOF_ARCHIVE/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md:L28-L30`
  > 「不是逐個來源 atomic clause 已獲真正獨立驗收的 PI_READY，亦不是 PD_REPO_BOUND、LIVE、PRODUCTION。」

- `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L32`
  > 「`claim_ceiling: AUTHOR_DESIGN_ONLY`」「`original_reader: UNBOUND`」「`repo_binding: REPO_UNBOUND`」「`fin_order: DENY`」

## 5. 金融／安全／時間邊界

- `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md:L82-L91,L165`
  > 「生存條件先於收益條件，且不可被加權抵銷。」

- `R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-12_2026-07-31_r3.md:L113`
  > 「保留 event/observed/known/decision/effective clocks 與 rights。」

- `R6_SWOF_ARCHIVE/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L586-L588`
  > 「`broker_live_submit`：禁建任何 Token/Connector；零允許正例；GUI ACK 冒 Fill → `BROKER_FACT_MISSING`。」

- `R1_SQS_THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md:L443-L488`
  > ECP 宣告 FSDT DOC-06 canonical clock owner；五個核心 logical clocks：event_time、observed_at、technical_ready_at、authorized_available_at、decision_time。
