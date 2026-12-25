# Evidence Ledger（Phase 2 升級版研究）

本 ledger 分開 provenance、independence、semantic alignment、challenge 四軸；
SHA-256 / locator / 檔案存在 / 檢索命中**不是**語義 entailment，也不是 runtime 或
Owner 核准。所有 local receipts 為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。

## 1. 經 CKRS `evidence-verify` 實際核證的 material claims

來源根：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫\【3】升級規劃`（R3 主標的）。
輸入與結果：`ckrs/verification/`。

| Claim | 主張 | Provenance | Independence | Semantic alignment | Challenge | Disposition |
|---|---|---|---|---|---|---|
| `C-P2-01-r3-author-design-only` | R3 r4 藍圖、r1 方案、4stage 藍圖均自限 `AUTHOR_DESIGN_ONLY`；非 Owner/Reader 核准、非 host probe、非 checker 已跑、非 release 已授予，金融下單仍 DENY | `VERIFIED_FILE_SHA256_AND_LOCATOR`：3/3 valid；來源為 r4 L11、scheme L8、4stage L6 | `TWO_OR_MORE_ORIGINS`：3 個不同實體檔，independent_support_count=3，same-origin collapsed=0 | `DECLARED_QUOTE_BOUND`：caller-bound 原文 `claim_ceiling: AUTHOR_DESIGN_ONLY`（r4 L11）；非獨立模型 entailment | `RESISTED`：query `release: GRANTED`，3 candidates，0 match | claim status `VERIFIED`（`verification/p2-release-ceiling/evidence-result.json`，result SHA-256 `500010ec8ecd20ff5acb7a64aac2d27a16ca8d27b8e899ebce953b525ce68c12`） |
| `C-P2-02-five-narrow-waists-listed` | R3 三份主要文件明列五語義窄腰（Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation）；r4 明言五對五不是微服務拓撲、不改原 Source-of-Truth | `VERIFIED_FILE_SHA256_AND_LOCATOR`：3/3 valid；來源為 r4 L126、scheme L156、4stage L63 | `TWO_OR_MORE_ORIGINS`：3 個不同實體檔，independent_support_count=3，same-origin collapsed=0 | `DECLARED_QUOTE_BOUND`：原文 `語義五窄腰`（r4 L126）；非 deterministic entailment | `RESISTED`：query `五對五是微服務拓撲`，3 candidates，0 match | claim status `VERIFIED`（`verification/p2-five-narrow-waists/evidence-result.json`，result SHA-256 `b5b605de70b8bb485d031607d2247ea3f55a701f247914203ba872ad9871ab3c`） |

Challenge receipts：

- `ckrs/verification/p2-release-ceiling/challenge-query-fbf72339bf05ee7e.json`
- `ckrs/verification/p2-five-narrow-waists/challenge-query-a3bc7b12f3d1ae06.json`

整體 `research_status` 仍為 `BLOCKED`（`status_reason: NO_BOOKABLE_EVIDENCE`），因為
`coverage` 未配置 memory/web coverage channels；這只說 coverage 通道未填，不推翻
兩個 claim 的 claim-level `VERIFIED`，也不能把整體讀成「全部主張已驗證」。

> 獨立性僅為**授權 corpus 內的文件級獨立**（三個不同實體檔案），不是外部組織
> 獨立、不是人類簽章、不是 R16/R18。Semantic axis 是 caller 宣告的 quote binding，
> 不是模型獨立推論證明。

## 2. Corpus 級計數與來源分母

- 授權 corpus：664 files / 281,383,013 bytes / 2,001,566 lines / 15,323,985 CJK chars；
  619 unique SHA-256；41 duplicate SHA-256 groups（`evidence/corpus-inventory.json`）。
- 主標的 R3：65 files / 23,260,953 bytes / 212,468 lines / 1,514,240 CJK chars。
- R3 全語料關鍵詞：`AES=0`、`CKRS=0`、`PA-ASES=0`、`七根=0`；`五窄腰` 有作者端設計
  文字命中。因此「以 AES/CKRS 取代 FHS/SWOF」是 Phase 2 的 INFERENCE，不是 R3 決策。
- 12 個 scoped exact-lexical query ledgers：`ckrs/searches/{440,513,fhs,hermes,microrefactor,openspec,ph00,pipd,plp,swof,upgrade,wnm}/query-ledger.json`。
- Locator 驗證：`evidence/locator-validation.json`（只檢查檔名/行號界線，非語義蘊含）。
- 完整 664 檔清單：`ckrs/source-manifest.json`；R3 全 65 檔索引：canonical report 附錄。

## 3. 證據等級

| 等級 | 意義 | 本次狀態 |
|---|---|---|
| L0 | 檔案存在 / SHA / lines / metadata | 664 files inventory |
| L1 | 原文明文與精確 locator，只代表文件主張 | R3 主要藍圖/方案/討論 |
| L2 | 多文件相互支持或衝突 | 五窄腰、PH00、WnM/B、440/513 母數、衝突清單 |
| L3 | 本次實際操作之 local receipts | CKRS evidence-verify/challenge、JIT DAG、report-audit、manifest、AES doctor/activation/grant、web search |
| L4 | 真 runtime / 真 host / 獨立 checker | **未達**：R3 `native_host: NOT_PROBED`、`independent_checker: NOT_RUN` |
| L5 | production / 外部簽章 / 正式 release | **不宣稱**：`release: NOT_GRANTED`、`FIN_ORDER=DENY` |

## 4. 本次未做 / 不可升格

- 未對 R3 65 檔逐行做人類/獨立語義簽核；全量是 metadata/hash/keyword map，核心
  藍圖/方案/討論才是深讀對象。
- 未連線真正的 SBL / HGK / Hermes / Windows XQ / FDA / Broker / Production；
  沒有 runtime、paper、live、production attestation。
- 未安裝或 license/SBOM/CVE/Windows 驗證任何外部工具；fresh web_search 只有
  OpenSpec / Temporal / MLflow 3 主題，其餘為 R3-secondary official URL；`GAP-WEB-01` 保留。
- `aes loop audit` 的 packaged runtime 結果（見 `control/receipts/aes-loop-audit.json`）
  若為 `FAIL_CLOSED` 即如實保留，不補造 TRC/JIT/EDL/FSOC 證據。
- `verifier lane` 是同模型內部 verifier，不是外部 R16/R18、不是人類核准或 host attestation。
