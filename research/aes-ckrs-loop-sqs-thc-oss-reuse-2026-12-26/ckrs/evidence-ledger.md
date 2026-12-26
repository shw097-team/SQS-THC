# Evidence Ledger（Phase 4 外部開源整合導入與最小自建）

> claim ceiling：`SOURCE_BASED_DESIGN_ANALYSIS_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`。
> 所有 AES/CKRS local receipts 為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。

## 1. CKRS evidence-verify（material claims；claim-level）

source root：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫`。

| Claim | 主張 | Provenance | Independence | Semantic alignment | Challenge | Disposition |
|---|---|---|---|---|---|---|
| `C-P4-01-author-design-only-across-generations` | R3 r4、R5 L1 PLP r2、R5 SST 11-21 r2 均僅作者端 `AUTHOR_DESIGN_ONLY`；Phase-4 外部採用是研究裁決，非核准或已安裝 | `VERIFIED_FILE_SHA256_AND_LOCATOR`：3/3 valid；r4 L11、PLP r2 L16、SST L20 | `TWO_OR_MORE_ORIGINS`：3 個不同來源檔、3 origins | `DECLARED_QUOTE_BOUND`：caller-bound 原文 `claim_ceiling: AUTHOR_DESIGN_ONLY` | `RESISTED`：query `release: GRANTED`，3 candidates、0 match | `VERIFIED`（`verification/p4-author-design-only/evidence-result.json`） |
| `C-P4-02-hermes-target-version-drift` | R3 技術選型→R3 r4→R5 SST 11-21 作者目標 Hermes 版本 v0.22.5→v0.23.1→v0.23.2；皆設計 pin，非安裝/執行 | `VERIFIED_FILE_SHA256_AND_LOCATOR`：3/3 valid；技術選型 L7、r4 L25、SST L23 | `TWO_OR_MORE_ORIGINS`：3 個不同來源檔、3 origins | `DECLARED_QUOTE_BOUND`：quote `host_target: Hermes v0.23.2`（SST L23） | `RESISTED`：query `HOST_INSTALLED: YES`，3 candidates、0 match | `VERIFIED`（`verification/p4-hermes-version-drift/evidence-result.json`） |

Challenge receipts：`ckrs/verification/p4-author-design-only/challenge-query-fbf72339bf05ee7e.json`、`ckrs/verification/p4-hermes-version-drift/challenge-query-04371b931a6e0272.json`。
整體 `research_status=BLOCKED`（`NO_BOOKABLE_EVIDENCE`，coverage channels 空），與兩筆 claim-level `VERIFIED` 分開；不是全部 187 claims 已驗證，也不是 runtime/release 證明。

## 2. Corpus 與 lanes

- **680 files** / **381,159,982 bytes** / **2,476,689 lines** / **24,174,972 CJK**；unique SHA-256 **635**、duplicate SHA groups **41**（`evidence/corpus-inventory.json`）。
- 世代校正：G0 533（R4 117+R1 102+R2 314）、G1 124（R3 55+R5 69）、G2 23（R3 10+R5 13）；14 檔日期污染修正見 `evidence/generation-corrections.md`。
- Lane claims：l1 72（71 FACT / 1 GAP）、l2 50（38 FACT / 10 GAP / 2 INFERENCE）、l3 65（64 FACT / 1 GAP）；合計 **187 claims**（173 FACT / 12 GAP / 2 INFERENCE）。均為文件級設計/研究事實，不是 runtime 或 Owner 核准。
- Locator validation：`evidence/locator-validation.json`（60 occurrences、23 distinct cited files、0 invalid；僅路徑與行號界線，不作語義 entailment）。
- CKRS report-audit：`ckrs/report-audit.json`（13 requested dimensions、strict source coverage on 680-file root；coverage 為字串 heuristic，非逐行語義簽核）。

## 3. 外部 web evidence

- `tools/external-tool-evidence-phase4.md`、`tools/web-evidence-phase4.json`：2026-12-26 fresh `web_search` 實際回傳 3 組（OpenSpec v2.4.0/v2.4.2 公開 release/changelog、DuckDB Parquet／SQLite FTS5/WAL 官方 docs、pytest/Hypothesis 官方 docs，Hypothesis latest 6.179.2/quickstart 6.179.0）；MLflow、Hermes v0.23.2 未回傳，沿用 Phase2/3 baseline。Web search 只支持公開存在/版本/文件，不證明 installed/license/CVE/SBOM/Windows/runtime qualified。

## 4. 未做／不可升格

- 無真 Windows/Hermes/Codex/XQ/FDA/Broker runtime、無 Owner/Reader/Checker/Publisher 簽章、無安裝外部套件、無 license 原文核、無 Windows probe。
- AES/CKRS local receipts（doctor/plan/lane/grant/manifest/manual verify/GitHub readback）全 `TEST_ENV_ONLY`；AES `loop audit` packaged runtime 仍 `FAIL_CLOSED`，不造假補 TRC/EDL/FSOC。
- `src/kernel/fsdt/__init__.py` 是 `PRE-SEEDED skeleton` 且價格/數量用 Python float，與 FSDT 禁未約束 float 有 implementation gap，不能當金融核心完成證明。
- R3/R5 對 `AES`／`CKRS`／`PA-ASES` literal 0；R4 對 SWOF/FHS/SQS-THC/GENIE/OpenSpec literal 0；不可捏造 lineage。
