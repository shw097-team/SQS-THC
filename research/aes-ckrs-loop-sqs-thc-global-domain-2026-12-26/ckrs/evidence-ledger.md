# Evidence Ledger（Phase 3 全域域與外部技術整合）

> claim ceiling: `SOURCE_BASED_DESIGN_ANALYSIS_ONLY_AND_LOCAL_STRUCTURAL_RECEIPTS`。
> 所有本地 receipts 為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。

## 1. CKRS evidence-verify（material claims；claim-level）

source root：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫`。

| Claim | 主張 | Provenance | Independence | Semantic alignment | Challenge | Disposition |
|---|---|---|---|---|---|---|
| `C-P3-01-author-design-only-across-generations` | R3 r4、R5 L1 PLP r2、R5 SST 11-21 r2 為作者端 `AUTHOR_DESIGN_ONLY`，非 Owner/Reader 核准或 Host 實測 | `VERIFIED_FILE_SHA256_AND_LOCATOR`：3/3 valid；r4 L11、PLP r2 L16、SST L20 | `TWO_OR_MORE_ORIGINS`：3 個不同來源檔、3 origins | `DECLARED_QUOTE_BOUND`：caller-bound 原文 `claim_ceiling: AUTHOR_DESIGN_ONLY`（r4 L11）；非獨立 entailment | `RESISTED`：query `release: GRANTED`，3 candidates、0 match | `VERIFIED`（`verification/p3-author-design-only/evidence-result.json`，SHA-256 `363adb73…943b4c`） |
| `C-P3-02-hermes-target-version-drift` | R3 技術選型→R3 r4→R5 SST 11-21 作者目標 Hermes 版本 v0.22.5→v0.23.1→v0.23.2；皆設計 pin，非安裝/執行 | `VERIFIED_FILE_SHA256_AND_LOCATOR`：3/3 valid；技術選型 L7、r4 L25、SST L23 | `TWO_OR_MORE_ORIGINS`：3 個不同來源檔、3 origins | `DECLARED_QUOTE_BOUND`：quote `host_target: Hermes v0.23.2`（SST L23） | `RESISTED`：query `HOST_INSTALLED: YES`，3 candidates、0 match | `VERIFIED`（`verification/p3-hermes-version-drift/evidence-result.json`，SHA-256 `48238f63…10449e`） |

Challenge receipts：`ckrs/verification/p3-author-design-only/challenge-query-fbf72339bf05ee7e.json`、
`ckrs/verification/p3-hermes-version-drift/challenge-query-04371b931a6e0272.json`。
整體 `research_status=BLOCKED`（`NO_BOOKABLE_EVIDENCE`，coverage channels 空），與兩筆 claim-level
`VERIFIED` 分開；不是全部主張已驗證，也不是 runtime/release 證明。

## 2. Corpus 與 lanes

- **680 files** / **381,159,982 bytes** / **2,476,689 lines** / **24,174,972 CJK**；
  unique SHA-256 **635**、duplicate SHA groups **41**（`evidence/corpus-inventory.json`）。
- 校正世代：G0 533（R4 117+R1 102+R2 314）、G1 124（R3 55+R5 69）、G2 23（R3 10+R5 13）；
  14 檔日期污染修正見 `evidence/generation-corrections.md`。
- Lane claims：l1 73（69 FACT/3 GAP/1 INFERENCE）、l2 55（48 FACT/7 GAP）、
  l3 78（68 FACT/9 GAP/1 INFERENCE）＝ **206 claims**（185 FACT / 19 GAP / 2 INFERENCE）；
  均為文件級設計/研究事實，不是 runtime 或 Owner 核准。
- Locator validation：`evidence/locator-validation.json`（R1–R5 portable locators 存在與行號
  界線，零 invalid；不作語義 entailment）。
- CKRS report-audit：`ckrs/report-audit.json`（13 requested dimensions 全覆蓋、strict source
  coverage on 680-file root；heuristic 非逐行語義簽核）。

## 3. 外部 web evidence

- `tools/external-tool-evidence-phase3.md`、`tools/web-evidence-phase3.json`：
  2026-12-26 fresh `web_search` 只回傳 3 組（OpenSpec v2.4.2 public release、
  DuckDB Parquet／SQLite WAL/FTS5 docs、pytest/Hypothesis docs）；MLflow/Temporal 未回傳，
  沿用 Phase2 baseline；其餘 440 技術僅來源表抽取，未逐項 web 查核。
- Web search 只支持外部存在/版本/公開文件；不證明 install/license/CVE/SBOM/Windows/runtime qualified。

## 4. 未做／不可升格

- 無真 Windows/Hermes/Codex/XQ/FDA/Broker runtime，無原 Owner/Reader/Checker/Publisher 簽章。
- 無獨立語義簽核或全 680 檔逐行深讀；report-audit coverage 1.0 只是字串覆蓋 heuristic。
- AES/CKRS local receipts（doctor/plan/lane/grant/manifest/manual verify/GitHub readback）
  全 `TEST_ENV_ONLY`；AES `loop audit` packaged runtime 仍 `FAIL_CLOSED`，不造假補 TRC/EDL/FSOC。
- R4 專業文獻與 SQS-THC/SWOF/FHS 無歷史連結（literal 0）；不可宣其為 approved method 或收益證據。
