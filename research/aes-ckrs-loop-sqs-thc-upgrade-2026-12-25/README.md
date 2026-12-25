# SQS-THC 升級版研究 — AES 1.0.0 × CKRS 0.7.0 LOOP（Phase 2）

以 Phase 1 研究（`research/aes-ckrs-loop-sqs-thc-2026-12-25/`）為主角度，針對
`source/歷史資料庫/【3】升級規劃`（R3）進行深度研究、交叉比對與鑑定評估，對
SQS-THC 的用戶原始意圖、設計/升級原意、需求/痛點、技術選型、目標與要求提出
完整升級、修補與擴充。

## 先讀這個

1. **Canonical report**：`ckrs/research-report.md`（12 維度 + R3 全部 65 檔索引）。
2. **SWOF/FHS → AES 取代矩陣**：`replacement/sw-of-fhs-to-aes-upgrade-matrix.md`。
3. **Phase 1 → Phase 2 delta 與決策**：`patch/phase1-to-phase2-delta.md`、
   `patch/decision-register.md`。
4. **Evidence**：`ckrs/evidence-ledger.md`、`ckrs/coverage-matrix.csv`、
   `ckrs/source-manifest.json`、`ckrs/reverse-audit.md`、`ckrs/intent-quotes.md`。
5. **Receipts**：`control/receipts/`、`ckrs/report-audit.json`、
   `ckrs/delivery-manifest.json`、`ckrs/verification/`、`analysis/harness-loop.md`。

## 硬性前提與聲稱上限

- `SWOF`、`FHS` 為**尚未實作、無證可行**的基座/技術；其工程需求一律改寫成 AES
  全棧/全內鏈，或 R3 已提及且經查核的外部工具。金融真相仍由 SQS 原五 Kernel
  （`src/kernel/fsdt`、PIT/FiveClocks、R02/R09/R00/R13/R16/R18 等）持有。
- R3 65 檔**沒有** `AES`/`CKRS`/`PA-ASES` 字面；「以 AES/CKRS 取代」是 Phase 2 的
  推論/映射，不是 R3 或 Owner 的決議。
- R3 文件自限 `AUTHOR_DESIGN_ONLY`、`original_reader_ack: NOT_OBSERVED`、
  `native_host: NOT_PROBED`、`independent_checker: NOT_RUN`、`release: NOT_GRANTED`、
  `financial_order: DENY`。不得升格為 runtime/Owner/Release PASS。
- 所有 AES/CKRS local receipts 為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`；
  不是 host attestation、production、live trading、broker write、R16/R18 或外部獨立認證。
- `l4-verifier` 為同模型內部 verifier lane，不是外部獨立審查。
- fresh web search 僅取得 OpenSpec / Temporal / MLflow 3 主題；其餘為 R3-secondary
  official URL 或未查核，`GAP-WEB-01` 保留（詳見 `tools/external-tool-evidence.md`）。
- `aes loop audit` 的 packaged runtime 結果以 `control/receipts/aes-loop-audit.json`
  為準；若 `FAIL_CLOSED` 即如實保留，不補造 TRC/JIT/EDL/FSOC 證據。

## 目錄

| 路徑 | 內容 |
|---|---|
| `PLAN.md`, `TASKS.tsv`, `control/` | Goal / PlanRevision / lanes / scope / receipts / state.db |
| `evidence/` | 664 檔 corpus inventory、corpus map、locator validation |
| `lanes/` | 3 條來源/技術 lane + 1 條 fresh verifier lane |
| `patch/` | Phase 1→2 delta、decision register |
| `replacement/` | SWOF/FHS 需求→AES/外部工具取代矩陣 |
| `tools/` | 外部工具 web evidence（fresh vs R3-secondary 分開） |
| `ckrs/` | brief、jit-state、searches、verification、canonical report、必要 artifacts、manifest |
| `analysis/` | acceptance cases、harness-loop trace |
| `scripts/` | inventory、evidence verification、source manifest、audit view、locator validation 等可重跑腳本 |
