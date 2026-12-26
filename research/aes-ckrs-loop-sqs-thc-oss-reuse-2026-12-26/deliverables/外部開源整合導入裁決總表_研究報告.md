# SQS-THC 外部開源／插件／工具／套件與實際整合方案最大化導入｜研究報告（Phase 4）

> **研究日期**：2026-12-26（Asia/Taipei）
> **Mission**：`SQS-THC-AES-OSSREUSE-20261226`
> **Goal / Plan**：`goal-sqs-thc-oss-reuse-loop` / `plan-sqs-thc-oss-reuse-loop`
> **主角度**：本 session SQS-THC Phase 1–3 研究（意圖／原意／需求總表、全域研究鑑定、全域產品／技術／功能／能力域及外部技術整合總表與研究報告）
> **授權 corpus**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫`【1】～【5】全 **680 檔 / 381,159,982 bytes / 2,476,689 lines / 24,174,972 CJK**
> **控制棧**：AES `1.0.0`（AMBP `2026.12.23-r14`）＋CKRS `0.7.0`
> **Claim ceiling**：`SOURCE_BASED_DESIGN_ANALYSIS_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`；所有來源均為作者端設計／研究文件；AES/CKRS local receipts 皆 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。**不是** Owner 核准、Host 已實測、runtime、R16/R18、production、live trading 或券商寫入。
> **核心紅線**：`SWOF`、`FHS` 是尚未實作、無證可行的基座／技術；其需求由 AES 全棧／全內鏈或已查核外部工具承接。`src/kernel/fsdt` 唯一金融 Writer、R02/R09/R00/R13/R16/R18、HG-KSEOS、`FIN_ORDER=DENY` 不可外包。

---

## 1. 執行摘要

1. **本輪不是「買工具／裝套件」報告，而是外部能力最大化導入與最小自建裁決。** 來源優先序是 `原 Owner/BASE → Native → Qualified OSS → thin adapter → 有 Need/FitGap 的新套件 → 有量測證據才新增服務`；440/513/54/378 是不同 namespace 的設計分母，不是安裝清單或服務數（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52,L1109`；`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L453`）。

2. **「不重造輪子」是用戶明示需求，不是 AI 偏好。** R3 對話直接要求盤點不必自己設計／製造／寫碼／接線、可最大化運用外界現成輪子／開源／工具／方案／平台／基座／方法論的項目，並明示「不過度治理、不過度工程化」（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1880,L1882,L489`）；R2 亦要求檢查整合方案是否潛藏重造輪子、重複自造功能／架構／工作流／角色／skills／runtime／治理的風險（`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md:L8`）。

3. **最小自建公式是「一套金融真相＋一條不可偽造的 authority／effect／evidence 因果鏈」。** 其餘商品化能力（資料庫、搜尋、列式分析、schema validation、測試/property、實驗追蹤、CI/SBOM、telemetry、spec view、Host/UI adapter）優先外部採用；碰到 canonical 契約、Owner 權限、研究流程、桌面效果或金融世界事實的工具，只能做最薄 typed adapter／port。

4. **Protected core 共 11 類，不可外包**：`src/kernel/fsdt` 單一金融 Writer；R02/R09/R00/R13/R16/R18 與 Human/SoD/HITL；FiveClocks/PIT/Rights/RuleSnapshot/ClosedBar；金融 domain contracts；OriginalID–Child–NEG–Requiredness–Oracle；獨立 validation／TQAEP／claim ceiling；Broker BoR／UNKNOWN reconcile；HG-KSEOS 治理／發行；anti-corruption ports；append-only evidence ledger；三 OFF baseline 的失敗封閉語義。外部工具只能提供能力、計算或投影。

5. **最薄自建面只有 8 個元件、6 個 logical ports**（M-01..M-08）：以 schema、純 guard/reducer、fixture 與 receipt 實作，**不是 8 個服務**。需要自帶 scheduler、queue、DB、UI framework 或第二 control plane 的設計立即超界。MVP 波次為 `M0` 凍結邊界、`M1` 本地資料/測試切片、`M2` TQAEP/ports、`M3` 真 repo E2E、`M4` 條件式 TRC 試點、`M5` Host/XQ/Broker 唯讀 late binding、`M6` 才談獨立 release（`deliverables/minimal_self_build.tsv`；`lanes/l2-minimal-core/lane-report.md` §5–§7）。

6. **外部導入 master table 有 61 列 A-01..A-61**：`ADOPT_THIN_ADAPTER` 12、`CONDITIONAL_PILOT` 16、`DIRECT_ADOPT_NATIVE` 14、`DO_NOT_BUILD` 5、`REFERENCE_ONLY` 12、`REUSE_EXISTING_NATIVE` 2。另有 14 個 domain 裁決（D-01..D-14）、17 個技術區（Z-01..Z-17）、10 個整合藍圖（BP-01..BP-10）、8 個最小自建 invariant（M-01..M-08）。`MUST_SELF_KEEP` 不計入外部候選列，而是 domain／minimal 的 protected core 軸（`deliverables/adoption_summary.json`；`deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json`）。

7. **母數對帳（63 vs 61 不可相加）**：l1 survey 有 **63 個 U1 觀測列**（含合併／重複觀測與內部 SWNDF 概念）；Main 總表是 **61 個 A 導入裁決列**（AES/CKRS 拆為 A-01/A-02、同邊界工具合併、SWNDF 留在 MUST_SELF_KEEP／域邊界、並補入 Phase2/3 registry 的 MCP、Ruff、Superpowers/gstack/GSD、Prometheus/Grafana 等）。兩者是不同分析單位，不是漏列，也不是已安裝數；對帳欄位保留在 `adoption_summary.json` 與 master JSON 的 `candidate_count_reconciliation`。

8. **可大用 vs 只薄接 vs 不可外包**：可大用包括版本控制/GitHub、Pydantic/JSON Schema、Python stdlib、SQLite WAL/FTS5/BM25、DuckDB/Parquet/Arrow、pytest/Hypothesis、GitHub Actions/lockfiles/Dependabot、SBOM/SLSA/Sigstore；只可薄接包括 AES/CKRS、Native Codex、OpenSpec/Spec Kit（lossless view）、MCP（allowlist）、Hermes（optional UI/manager）、XQ/XS/FDA、資料供應商；不可外包的是 FSDT、PIT/Rights/時間因果、R09/R00/R13/R16/R18、HGK Issuer、Broker BoR 與 Release／Owner 核准。

9. **所有外部工具皆為研究候選，不是安裝／合格證明。** 一律預設 `NOT_INSTALLED / UNVERIFIED / NEED_BIND`；必須蒐集 `Need → FitGap → pin/version/commit/SHA → license/ToS/rights → Windows/Host probe → POS/NEG fixture → consumer ACK → ProviderOFF → rollback/exit`。本研究未在真 repo 安裝任何套件，也未執行真 Windows/Hermes/XQ/FDA/Broker/Production 測試。

10. **本輪 fresh web 證據只支持公開文件／版本存在性**：2026-12-26 平台 `web_search` 五條查詢實際回傳 3 組（OpenSpec v2.4.0/v2.4.2 公開 release/changelog；DuckDB Parquet、SQLite FTS5/WAL 官方文件；pytest 官方文件與 Hypothesis 最新文件頁 6.179.2／quickstart 6.179.0）；MLflow、Hermes v0.23.2 兩組因額度未回傳，只能沿用 Phase2/3 baseline 並標明為 baseline，不是本輪 fresh。詳 `tools/external-tool-evidence-phase4.md`、`tools/web-evidence-phase4.json`。

11. **高風險與衝突全部保留**：MLflow/Qlib 的 ECP `HARD` 與 DOC17 `RESEARCH_ONLY/EVAL` 衝突維持 `HARD_SOURCE_FITGAP_HOLD`；Temporal/Restate/Kafka/Redis/K8s/Neo4j/GraphRAG 不預設；Hermes v0.23.2 僅設計 pin、`HOST_PENDING`；R4 與 SWOF/FHS/SQS-THC 無歷史 lineage；R3/R5 對 `AES`／`CKRS`／`PA-ASES` literal 為 **0**；14 檔日期污染已校正；34/35 ICT、80/83 B、五 Seam vs 七根、FiveClocks alias 皆列 HOLD。

12. **AES/CKRS 全棧執行鏈**：Goal/Plan/TASKS、CKRS brief/O0–O8、三條研究 lane 與一條 fresh verifier lane、證據 ledger／reverse audit／intent quotes／source manifest／delivery manifest、AES plan binding／activation／grant／verify、AES loop audit 與 GitHub push readback 均保留 receipt。所有 local receipts 仍 `TEST_ENV_ONLY`；`aes loop audit` packaged runtime 預期 `FAIL_CLOSED`，不造假補件。

---

## 2. 研究範圍、方法與證據等級

### 2.1 Corpus 與世代校正

| Root ID | 檔案數 | Bytes | Lines | CJK chars | 角色 |
|---|---:|---:|---:|---:|---|
| `R4_PRO_TECH_DOC` | 117 | 100,406,615 | 570,959 | 8,806,132 | 2026-07 專業技術文獻（Taleb、AQT v3.0、TW-ICT／ICT&SMC、XQ&XS） |
| `R1_SQS_THC` | 102 | 127,592,641 | 845,324 | 8,161,442 | SQS 工程 DOC-00..12、TW-ICT FSDT Stack、ECP、專業技術包 |
| `R2_DESIGN_INTENT` | 314 | 55,830,316 | 445,018 | 2,253,114 | 意圖討論、SSOT/實作前、RBWI、Legacy Spartoi/TISAQ/SEM8 |
| `R3_UPGRADE_PLAN` | 65 | 23,260,953 | 212,468 | 1,514,240 | SWOF 升級整合、Taleb/AQT/MS-CEP、4stage、PLP 微重構 r4／方案 |
| `R5_LEGACY_ARCHIVE` | 82 | 74,069,457 | 402,920 | 3,440,044 | SWOF PIPD-LS 71 檔（10/15–10/21）＋SWOF_PLP 11 檔（11/13–11/21） |
| **合計** | **680** | **381,159,982** | **2,476,689** | **24,174,972** | unique SHA-256 635；duplicate SHA groups 41 |

世代人工校正（frontmatter／封面）：**G0 最初原始 533 檔**（R4 117＋R1 102＋R2 314）、**G1 中期升級 124 檔**（R3 55＋R5 69）、**G2 目前最新 23 檔**（R3 10＋R5 13）。inventory 自動 `effective_date` 曾把 14 檔 R3/R5 內文引用日誤列 G0，詳 `evidence/generation-corrections.md`；本報告世代判斷以人工校正為準。R5 SST 11-21 r2 為日期最新作者文件（Hermes v0.23.2 target），但 `AUTHOR_DESIGN_ONLY`、`HOST_PENDING`、`REPO_UNBOUND`，不取得跨 corpus 正式 supersession 權。

### 2.2 方法與證據邊界

1. **AES/CKRS 掛載**：AES 1.0.0（AMBP 2026.12.23-r14）與 CKRS 0.7.0 version/doctor receipt `VERIFIED_READBACK`；CKRS tree pin `25df2984125a6f44b1acd0c569fd29b9d84ce276bb901ff2dc119f47c79e8a7a`。本地 receipts 標 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。
2. **Goal/Plan/TASKS + 動態 DAG**：Mission `SQS-THC-AES-OSSREUSE-20261226`；12 tasks T01–T12；三條研究 lane（`l1-external-adoption`、`l2-minimal-core`、`l3-source-wheels`）＋一條 fresh verifier lane（`l4-verifier`）；disjoint worktree 與 write scope，Main 只在 repo／workspace run 合成與定稿。
3. **三路並行研究**：l1 72 claims／14,873 CJK（63 個 U1 外部候選觀測、10 整合藍圖、14 域 mapping）；l2 50 claims／12,784 CJK（11 類 protected core、8 最薄自建、M0–M6）；l3 65 claims／14,026 CJK（R1–R5 具名輪子／440／513／54／378 與用戶原意短引）。合計 **187 claims**（173 FACT、12 GAP、2 INFERENCE）。
4. **CKRS 精確檢索**：12 個 scoped query ledgers（OpenSpec、Hermes、SQLite、DuckDB、MLflow、pytest、Hypothesis、Temporal、MCP、external-wheels、ai-to-ai、microrefactor），見 `ckrs/searches/*/query-ledger.json`；命中是字面檢索，不是語義判決。
5. **合成產物**：`deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md/.json`、14 domain TSV、17 zone TSV、61 candidates TSV、10 blueprints TSV、8 minimal self-build TSV、`replacement/sw-of-fhs-to-aes-phase4-matrix.md`、`taxonomy/adoption_taxonomy.md`。
6. **Fresh verifier**：`l4-verifier` 審查報告／總表／locator／claim ceiling／外部證據／最小自建邊界／母數；findings 修補後 re-review（`lanes/l4-verifier/`）。同模型內部 lane 不是外部 R16/R18、不是人審或 host attestation。

### 2.3 證據等級與不可升格清單

| 證據 | 能證明 | 不能證明 |
|---|---|---|
| R1–R5 原始文件 locator／短引 | 作者端曾如此設計、要求或記錄 | Owner 核准、已實作、已安裝、已合格、live |
| `evidence/corpus-inventory.json` | 680 檔存在、大小、行數、SHA、日期 heuristic | 逐行語義正確、完整閱讀、獨立來源 |
| `evidence/locator-validation.json` | locator 路徑存在與行號界線 | 語義 entailment、無反例 |
| CKRS report-audit | 13 dimensions 與來源覆蓋字串檢查 | 研究完整性或真理 |
| CKRS evidence-verify／challenge | 指定的 material claim claim-level VERIFIED；整體 `research_status=BLOCKED` | 全部 187 claims 都獨立驗證 |
| AES/CKRS local receipts | 本地結構與控制流一致性 | Host attestation、R16/R18、production、live |
| fresh `web_search` | 公開官方文件／版本存在觀測 | 已安裝、license 已清、Windows probe、runtime qualified |
| GitHub readback | 遠端分支/檔案存在與 SHA-256 一致 | Release 核准、生產就緒或外部獨立審查 |

---
## 3. 用戶原始意圖（original_intent）

### 3.1 原始產品意圖：SQS-THC 是單一金融產品，不是通用 AI 作業系統

SQS-THC 的正式產品公式把 `SQS Conformance Envelope + TW-ICT FSDT Financial Contract Kernel + TW-ICT RBWI Operational Contract + Spartoi AgentOS Control Truth + Hermes Manager／Host + Codex Bounded Worker + AQT Assurance Interface + XQ／XS Read-Radar-Watch-Manual Adapter + Talebian Survival Guard Policy Pack` 分列（`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70`）。首發安全起點是 `RADAR_ONLY`、broker write 關閉、外部動作關閉、HITL 強制、live BLOCKED（同檔 `L75-L81`）。原文件同時明列非目標：不得建立第二 Financial Kernel、不得把 Hermes memory 當 control truth、不得把 XQ UI/log 當 Execution Book of Record、不得以工具人氣取代 admission、不得以 checksum 取代 semantic/runtime evidence、不得以 human approval 覆寫 survival/security/rights veto（`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`）。

### 3.2 用戶重用外部輪子的直接原話

- R3 用戶 Prompt 要求盤點「有許多功能、基礎設施、項目，並不需要我們自己『設計、製造、寫代碼、接線』，其實可以最大化的運用外界現有輪子／開源／工具／方案／平台／基座／方法論」，並以單人非工程／非金融背景、全 AI Native E2E、無人值守研究、快速迭代及「不過度治理、不過度工程化」為目標（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1880,L1882`）。
- 同一對話把「不自己重複造外部現有可用輪子、整合導入近 3 個月討論熱度高的開源工具／方法」列為工程評估準則（同檔 `L489`）；技術選型對話直接問：「可大幅整合導入使用『HERMES／CODEX、外部開源／插件／工具／套件、外部實際整合方案應用』的原生能力，避免自造輪子和重工?」及「是否有原本要自己『設計、建立、接線、整合』的項目，已經可以直接大幅整合使用現有最新輪子／開源／技術選型／工具／套件／插件／方法論／方案，減少重工／重設計，可縮短整個開發實作的時間?」（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L503,L506,L1362,L1936`）。
- R2 用戶亦直接問是否有「自己造輪子，重複自造現有外部工具現成可用的『功能、架構／框架、工作流、流水線、角色、SKILLS、RUNTIME、治理...等等實作內容項目』的潛在風險」，方向是「不自己造輪子、加速 SQS-THC 落地可用，整合使用外部工具現成架構&功能，提升 SQS-THC 的功能表現，低磨合、功能導向優先、高效輕便治理、符合 SQS-THC 的設計原意」（`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md:L8`；`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/SQS-THC Agent Engineering 三方案整合收斂鑑定.md:L10`）。

### 3.3 原始痛點：不是「工具不夠多」，而是「自造與權威混淆」

R3 對話把「不適合全自動化、無法 Native E2E、過度工程、不支援全系統唯一單人單機 OWNER/issuer」列為要先修補的問題（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md:L14`），並以低風險、彈性 B 批次避免「過度治理、過度工程」化風險（同目錄 `SWOF_SQS-THC_PLP_微重構升級_討論.md:L18`）。同一來源也提醒反向風險：重造資料庫、Git、CI、RAG、agent framework、paper engine 只增加維護，但直接綁 donor 會形成第二 truth 與 lock-in（`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L166`；`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52,L1109`）。因此採「**外部能力最大化，但 authority 不移轉**」。

### 3.4 核心使用者與 JTBD

最小可行使用者是「單人、單機、Windows-first、非工程／非金融背景的產品 Owner」：需要 AI Native E2E 與無人值守研究降低成本；但任何 Candidate、研究回測、GUI ACK、CI green 都不等於 Active 策略或 Broker Fill；NoTrade、ABSTAIN、NoCandidate 是合法終態。外部工具只能做研究、知識、工程、證據、觀測、可視化加速器，不能做金融決策或效果權威。

---

## 4. 設計／升級原意（design_intent）

### 4.1 薄契約、輕治理與 authority boundary

R2 輕治理收斂結論要求「保留必要治理，刪除治理副本；保留能力，刪除重複控制面；直接使用成熟工具，只自行建造不可外包的權威邊界」（`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L75,L286-L290,L335`）。其工程原則是 `Reuse capability, not authority`：外部工具提供能力，不取得 owner truth（`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md:L600`）。本研究落成 master table 的兩個正交欄：`native_capability_evidence_architecture`（借什麼）與 `protected_boundary_negatives`（絕不讓渡什麼）。

### 4.2 五 Kernel／五窄腰／R00–R19 的不被工具取代

R3 能力鑑定明定 `Intent`、`Method/Analysis`、`Risk/NoTrade`、`External Execution Facts`、`Evidence/Reconciliation` 五個金融語義窄腰，是契約責任而非五個微服務；安全因果鏈是 `Rights/PIT → MethodVariant → Candidate → R09 Veto → R00 Human (if applicable) → OrderIntent → ProviderAttempt → Broker ACK/Fill → Position/Cash/BookOfRecord → Reconciliation`（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L436-L442`）。R3 能力鑑定亦要求 R00 真人金融交易授權不可委託、R09 獨立風控 hard veto、R16 Checker、R18 Publisher、原金融 Writer、Broker 世界事實與 Fabric/HGK 執行主權互不替代（同檔 `L383`），並拒絕以 SWOF/FDA/XQ UI/agent 取代金融／世界效果（同檔 `L1252`）。

### 4.3 升級方向：單機 Windows-first、局部薄 adapter、避免第二控制面

R1 工程文件已提出 Windows-first、single-workstation、local-first；服務化只在 benchmark、restore、operational owner 成立後的選項（`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L625`）。R5 設計升級原意以 `Modular Monolith + typed ports + thin adapters + local SQLite/FTS5/DuckDB/Parquet` 為首選，只有真 Scope、負載或可靠性反證才考慮獨立服務（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L282`），並把先架 Kubernetes/Kafka/Redis/Temporal/Restate/Neo4j/新 Graph AgentOS 再找需求列為明確拒收的反向設計（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md:L33`）。這是 Phase4 對 Temporal/Restate/Kafka/Redis/K8s/Neo4j 全部 `CONDITIONAL_PILOT` 或 `DO_NOT_BUILD` 的依據。

### 4.4 三 OFF baseline 與 SWOF/FHS 的處置

R5 SST 把「用盡可能薄的單機 Windows／Hermes 原生能力，逐步拆除 FHS 通用工程硬依賴，讓 SQS MVP／Full 在 `GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 仍可用」寫成設計命題，並保留安全邊界：一個 Human Owner 不等於原 R09 金融風控、R13 Broker 世界事實、R16 Independent Checker、R18 Publisher 的合併權限（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68,L72`）。`SWOF` 與 `FHS` 仍是未實作、無證可行的基座；Phase4 不把它們當可安裝前置，也不把需求誤標成「已被外部工具完成」，而以 AES 全棧／全內鏈或已查核外部工具在 `replacement/sw-of-fhs-to-aes-phase4-matrix.md` 逐項承接；三 OFF baseline 仍是合法最低前提。

---

## 5. 需求、痛點、定位與目標（requirements / pain_points / positioning / goals）

### 5.1 需求（requirements）

| 需求族 | 要求 | 外部採用／自建邊界 | 來源 |
|---|---|---|---|
| RQ1 單一金融主權 | 一套金融真相、FSDT 唯一 Writer；R09/R00/R13/R16/R18、HGK 不可外包 | 外部只做 validation／analytics／view；FSDT 自守 | `R3...能力鑑定報告.md:L1280-L1281,L1252`; `R1...DOC-01...:L185` |
| RQ2 全棧重用、不重造 | 原 Owner/BASE → Native → 已准入 OSS → thin adapter → 有 Need 新套件 → 有證據才新服務 | commodity 直接採用，canonical 只薄接 | `R3...技術選型...升級藍圖.md:L52`; `R5...設計升級原意_需求.md:L282` |
| RQ3 薄契約／低磨合 | typed ports、schema、純 guard/reducer、receipt；避免第二 DB/queue/scheduler/control plane | 8 個最小自建 invariant；其餘外包 | `R2...輕治理...鑑定報告.md:L75,L335`; `lanes/l2-minimal-core/lane-report.md` §3 |
| RQ4 PIT／時間／權利 | FiveClocks、ClosedBar、RightsEpoch、effective-dated RuleSnapshot；拒 look-ahead、future data、未閉棒、未授權 | SQLite/DuckDB/Arrow 作引擎；因果與 rights 自守 | `R1...DOC-01...:L187`; `R2...P0-CIP...:L600`; M-02 |
| RQ5 研究可重現但不升格 | Trial lineage、OOS/cost/capacity、paper/shadow 與獨立 validation 保留；研究不自動成 Active 策略 | 條件式 MLflow/Qlib（HOLD）、參考 DVC/vectorbt/Nautilus 等 | `R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-12_2026-07-24_r1.md:L549`; `R3...升級藍圖.md:L1107` |
| RQ6 觀測／供應鏈只是證據 | CI、SBOM、簽章、OTel 不可取代 R16/R18 或 Checker | GitHub Actions/Syft/Cosign/SLSA 可薄接；不由工具發行 | `R5...SST...:L449`; `tools/external-tool-evidence-phase4.md` |
| RQ7 UX 是投影 | UI/dashboard/operator surface 只讀；不自動下單、不取代真相 | Hermes 可選；Streamlit/Charts/Plotly 條件試點 | `R5...SST...:L420-L451`; `deliverables/technical_zone_adoption.tsv` |
| RQ8 Windows single-host | 單機、低運維、可還原；避免未證多服務 | local file/Git/LastGood；K8s/DB/queue 延後 | `R1...DOC-03...:L625`; `R5...技術選型基座.md:L33` |
| RQ9 可退出／可證偽 | 每個外部方案須 pin/license/Windows probe/consumer/ProviderOFF/rollback/exit | master table 每列保留 boundary/negatives | `lanes/l1-external-adoption/lane-report.md` §4; `deliverables/external_candidates.tsv` |

### 5.2 痛點（pain_points）

1. **重造商品能力**：資料庫、搜尋、CI、RAG、agent framework、paper engine 自行開發增加維護，直接綁 donor 又形成第二 truth 與 lock-in（`R1...DOC-01...:L166`）。故「能外部化就外部化，不能外包的 authority 才自建」。
2. **過度治理／過度工程**：R2/R3 多份檢討指治理副本、第二控制面、過度流程與不必要服務堆疊拖慢單人／單機迭代；用戶明示「不過度治理、不過度工程化」與「低磨合、高效輕便治理」。
3. **金融語義被工具化**：把 GUI ACK 當 Broker Fill、把研究回測當 Active 策略、把 LLM/RAG 當 Truth、把 checksum 當 semantic/runtime evidence、把 SBOM/CI 當 R18 Publisher，都是來源明列禁止升格。外部方案越強，越需 claim ceiling 與 protected boundary。
4. **模型／工具版本漂移**：Hermes 由 v0.22.5 → v0.23.1 → v0.23.2、OpenSpec 由 v2.0/v2.1.1 → fresh v2.4.2，都是觀測值；tag 不是已安裝或 qualified。若沒有 pin/probe/退出，版本會反過來控制架構。
5. **術語與母數膨脹**：199/231/101/42/440/513/54/378/18/34/20/21/12/24 是不同 namespace；440 是設計施工矩陣不是採購表；SWOF/FHS 未證卻容易被誤當基座。
6. **本地單機與外部託管拉扯**：單人單機想要低運維，但被多服務平台拉走；本研究以 local-first、single-workstation 為預設，跨服務只在量測瓶頸與 Owner Need 下試點。

### 5.3 定位（positioning）

SQS-THC 定位為「以單一金融主權為核心、以薄契約與外部成熟能力最大化整合的個人金融研究／驗證／受限執行產品」；不是通用 AgentOS、trading terminal 或 MLOps 平台，也不以安裝最多工具作為成熟度。外部採用策略是 **External-first, minimal-self-build, authority-preserving**：商品化能力外包、研究工具條件試點、canonical 與治理自守、UI/報告皆唯讀投影。

### 5.4 目標（goals）

1. 在保持 `src/kernel/fsdt`、R09/R00/R13/R16/R18、HGK 與 `FIN_ORDER=DENY` 不變下，以最少自建達成 SQS MVP／Full 可研究、可驗證、可回退學習閉環。
2. 把 61 個外部候選做成可追溯 Decision Card，區分直接採用、薄 adapter、條件試點、參考、不做、自建保護；升級須有 Need/FitGap/pin/license/probe/consumer/ProviderOFF/rollback。
3. 用 14 domain／17 zone／10 blueprint 把外部方案落到 interface、glue、negative fixture 與邊界，而不是停在工具名錄。
4. 透過三 OFF baseline、claim ceiling、獨立 verifier lane 與 AES/CKRS receipts，確保「沒有證據不宣告、沒有 Owner 不降 HOLD」。
5. 最終目標不是工具最多，而是**刪掉最多可刪自建、保留最少不可外包 invariant、用最快可驗證方式取得可信研究與受限執行能力**。

---
## 6. 功能與能力域裁決（functions）

### 6.1 14 個 Core Domain 的 adoption map（D-01..D-14）

完整欄位含 evidence 錨點見 `deliverables/domain_adoption_decisions.tsv` 與 `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md` §1。

| Domain | 域 | 主要外部候選 | 裁決摘要 | 剩餘最小自建 | Protected core |
|---|---|---|---|---|---|
| D-01 | Product/Identity/Authority/Control Plane | AES 1.0.0 Goal/Plan/Lane/Grant；Git/GitHub；OpenSpec 只在 view | `REUSE_EXISTING_NATIVE + ADOPT_THIN_ADAPTER` | 薄 OwnerMap/Parent+Delta/ClaimCeiling 對應＋CR ledger | 產品身份／權威／單一 Owner／HGK 治理 |
| D-02 | FSDT Financial Contract Kernel | Pydantic/JSON Schema 只作 validation；Python 3.11/stdlib | `MUST_SELF_KEEP + ADOPT_THIN_ADAPTER` | 最小 FSDT contract objects/schema/Delta/ID bridge | `src/kernel/fsdt` 唯一金融 Writer、units/currency/clock/error/risk semantics |
| D-03 | Time/PIT/FiveClocks/Market/Rights | SQLite WAL/FTS5、DuckDB/Parquet/Arrow、TWSE/TPEx RuleSnapshot | `ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT` | FiveClocks/PIT/RightsEpoch/ClosedBar thin adapter＋RuleSnapshot adapter | PIT/Rights/time causal order、lookahead/RIGHTS_DENY |
| D-04 | Context/Evidence/Universe/Candidate/ICT-SMC/Scenario | R4 ICT/SMC 方法語料作 reference；無 OSS 可直接取代語義 | `REFERENCE_ONLY + MUST_SELF_KEEP` | 最小 ICT/SMC term/MethodVariant/Case/Scenario/Invalidation schema | ICT canonical/SMC auxiliary、方法 oracle、情境/失效與 34/35 CR |
| D-05 | RBWI/Finance Workflow/HITL/PhaseGraph | AES Plan/Grant/Lease/Effect；Temporal/Restate 條件試點 | `ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT` | 最薄 WorkOrder/Phase/Stop/Resume/HITL token map | HumanApproval/R09/R00/terminal stops 與 effect admission |
| D-06 | Independent Validation/Portfolio Risk/Survival | pytest/Hypothesis 只作 tests；Taleb/AQT 只作方法參考；R09 原判決 | `MUST_SELF_KEEP + REFERENCE_ONLY` | 最小 RiskAuthorization/Veto/Survival/VetoReceipt schema | Risk/ruin/unknown/irreversibility veto、R16 |
| D-07 | Decision/Execution/BoR/Reconcile | Fabric FDA/Lease/7 slots、XQ/XS、原 R13/BoR；不引入外部 order router | `REUSE_EXISTING_NATIVE + CONDITIONAL_PILOT` | 最薄 OrderIntent/EffectAttempt/UNKNOWN reconcile adapter | R09/R00/R13、BoR、Fill/ACK 分型、UNKNOWN reconcile |
| D-08 | Research/Backtest/Experiment/Validation/Paper-Shadow | pytest/Hypothesis、NumPy/SciPy；MLflow/Qlib 條件 HOLD；其他參考 | `ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT + REFERENCE_ONLY` | 最薄 Trial/Experiment/Evaluation/OOS/TCA 接口 | OOS/cost/capacity/paper/shadow/推廣資格與獨立 validation |
| D-09 | Knowledge/RAG/Memory/Replay/AIKD/NRTV | SQLite FTS5/BM25、DuckDB/Parquet、QMD optional；向量/圖 DB 延後；W3C PROV | `ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT` | SourceCapsule/provenance/anchor/Replay/NRTV adapter | approved prose/Kernel/rights/revocation、citation/abstention、NRTV |
| D-10 | AgentOS/Harness/Roles/Skills/Prompts | AES 1.0.0、Native Codex、Hermes optional UI、MCP typed SDK | `REUSE_EXISTING_NATIVE + ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT` | Role/Skill/Prompt binding＋delegated WorkOrder＋allowlist | R00/R09/R16/R18 分權、Plan/Grant、Maker/Checker 分離 |
| D-11 | CFSES/Tools/Providers/Repo Delivery/Supply | Git/GitHub/Actions、Python/Pydantic/JSON Schema/uv、pytest/Hypothesis、SBOM/SLSA/Sigstore | `DIRECT_ADOPT_NATIVE + ADOPT_THIN_ADAPTER` | CapabilityManifest/ProviderBinding/Qualification/Exit adapter | 工具/授權/版本/Exit/consumer ACK/ProviderOFF/rollback |
| D-12 | Reporting/Operator Surface/UI | Hermes optional、Streamlit/Lightweight Charts/Plotly conditional、XQ/XS view | `CONDITIONAL_PILOT + ADOPT_THIN_ADAPTER` | 最薄 read-only projection/cockpit/report/export adapter | UI/log/dashboard 只是投影；FDA 7 slots 不可外包 |
| D-13 | Governance/Evidence/Claim Ceiling/Owner Checker | AES/CKRS receipts、OTel、GitHub provenance、W3C PROV；原 HGK/R16/R18 | `MUST_SELF_KEEP + ADOPT_THIN_ADAPTER` | EvidenceEnvelope/claim ceiling/CR/TT/Decision/acceptance mapping | Owner/Issuer/Checker/Publisher、HG-KSEOS、ClaimCeiling、Release/RTO |
| D-14 | External Integration/Method Ecosystem/AES-CKRS | AES/CKRS、OpenSpec/SpecKit view、MCP typed adapter、R4 methods reference | `ADOPT_THIN_ADAPTER + REFERENCE_ONLY` | AES↔FSDT/HGK/R16 適配層與採納登錄表 | 金融 Writer/R09/R00/R13/R16/R18/HGK 不被 AES/CKRS/外部取代 |

### 6.2 17 技術區塊（Z-01..Z-17）與 10 藍圖（BP-01..BP-10）

17 技術區是來源 R3 的分類軸，不是 17 個服務：Z-01 Native Agent Host、Z-02 Coding Executor、Z-03 Spec/PIPD/Blueprint、Z-04 Test/TDD/Skills、Z-05 Language/Schema/Deps、Z-06 Local State/Search、Z-07 PIT Analytics/Columnar、Z-08 Numeric/ETL、Z-09 Quant/Experiment、Z-10 Knowledge/RAG/Graph/Memory、Z-11 UX/Chart、Z-12 Repo/CI、Z-13 Agentic CI、Z-14 XQ/XS Desktop/FDA、Z-15 Finance/Risk Core、Z-16 SRE/Telemetry、Z-17 Supply/Scale（完整對映 `deliverables/technical_zone_adoption.tsv`；來源 `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L54`）。

10 個整合藍圖見 `deliverables/integration_blueprints.tsv`：BP-01 AES/CKRS 研究工程控制面、BP-02 local-first 資料與搜尋、BP-03 spec/blueprint view、BP-04 test/property/fixture、BP-05 local observability/effect evidence、BP-06 research/experiment conditional stack、BP-07 knowledge/replay/provenance、BP-08 desktop/XQ/FDA 7-slot boundary、BP-09 CI/supply chain/release evidence、BP-10 optional Host/Codex runtime。十個藍圖共用 receipt envelope、deny reason 詞彙、capability registry、fixture/golden 管理與 ProviderOFF/fallback 矩陣；不應被實作成十個平台。

---

## 7. 技術選型與外部整合比較（comparison）

### 7.1 61 個外部／既有候選的決策分布

| 決策 | 數量 | 說明 | 代表候選 |
|---|---:|---|---|
| `ADOPT_THIN_ADAPTER` | 12 | 能力成熟但須以最薄 port 接 domain contract | AES、CKRS、Native Codex、OpenSpec、MCP、OTel、DuckDB、Syft、Cosign、SLSA/OpenSSF、W3C PROV、TWSE/TPEx |
| `CONDITIONAL_PILOT` | 16 | 只在具名 Need／量測瓶頸／Owner 核准後隔離試點 | Hermes v0.23.2、Spec Kit、pandas/Polars、scikit-learn、TA-Lib、MLflow、Qlib、QMD、Prometheus/Grafana、Temporal、Restate、XQ、pywinauto/UIA、FinMind、Shioaji、Streamlit/Charts |
| `DIRECT_ADOPT_NATIVE` | 14 | commodity native 能力，配合 pin/license/probe/consumer 後可省自建 | GitHub Actions、AGENTS.md/SKILL.md、Python 3.11、Pydantic、JSON Schema、pytest、Hypothesis、Ruff、uv、SQLite、Parquet、Arrow、NumPy/SciPy、Dependabot |
| `DO_NOT_BUILD` | 5 | 不自建也不預設導入，無 Need 不碰 | A2A、pgvector/Qdrant/Neo4j/GraphRAG、Kafka/Redis、PostgreSQL/TimescaleDB、Kubernetes/Docker OCI |
| `REFERENCE_ONLY` | 12 | 只作方法／設計／benchmark 參考 | Superpowers、gstack、GSD、DVC、vectorbt/NautilusTrader、skfolio/MAPIE/PyOD/pyextremes、Pandera/Great Expectations、Langfuse/Phoenix、gh-aw、Jupyter、Velero、WeKnora/Zotero |
| `REUSE_EXISTING_NATIVE` | 2 | 先重用既有 SQS/Fabric/SBL/HGK 資產與原 Writer | Git/worktree/GitHub（既有 VCS 能力）、Fabric FDA Router/Lease/Capability Matrix |
| **合計** | **61** | 全部為研究裁決，不是安裝／合格計數 | `deliverables/external_candidates.tsv` |

> 注意：`MUST_SELF_KEEP` 是 domain/minimal 的 protected core 軸，不列為外部候選列；`63` 個 l1 U1 觀測列與 `61` 個 A 導入裁決列的差異已於 §1.7 與 `candidate_count_reconciliation` 對帳。
> 機器可讀的 `deliverables/external_candidates.tsv` 與 `EXTERNAL_ADOPTION_MASTER_TABLE.json` 逐列附 `adoption_status=HOLD_NOT_INSTALLED_NEED_FITGAP`，避免把任何研究裁決誤讀成已安裝／已合格。

### 7.2 Fresh web 支援與版本觀測（2026-12-26）

| 主題 | 本輪平台實際回傳 | 可支持 | 不可支持 |
|---|---|---|---|
| OpenSpec | v2.4.0（2026-12-11）、latest v2.4.2（2026-12-21）公開 release/changelog；AI-native spec-driven framework；`.agents/skills` | 公開 release 與 spec view 候選 | installed、license 已清、Windows probe、PIPD canonical |
| DuckDB / SQLite | DuckDB 官方 Parquet overview/tips（read/write、COPY、rows/file_size、per_thread_output）；SQLite FTS5（BM25/auxiliary）與 WAL（locking/checkpoint/VFS caveats） | 本地分析／全文檢索候選 | financial truth、format upgrade、Rights/PIT、Windows 實測 |
| pytest / Hypothesis | pytest 官方文件（fixtures/parametrisation/plugins/scope/autouse/raises/warnings）；Hypothesis latest 6.179.2、quickstart 6.179.0；property-based testing；design 未列 pytest 原生插件但可整合 | test/property fixture 候選 | independent R16、domain oracle、Owner approval |
| MLflow / Hermes | **本輪未回傳**（額度限制）；沿用 Phase2/3 baseline：MLflow 官方 tracking/model registry 主題、Hermes release/tag 觀測 | baseline 只作歷史觀測引用 | fresh、installed、Host 合格 |

來源 anchor：`tools/external-tool-evidence-phase4.md`、`tools/web-evidence-phase4.json`；OpenSpec 對照 R5 SST 作者候選 v2.1.1（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519`）；Hermes 版本漂移見 `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L7`、`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L25`、`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L23`。Fresh web 只證明公開資料存在，不證明任何工具已安裝或已 Qualification。

### 7.3 外部方案的比較維度

1. **邊界距離**：越遠離金融真相與 canonical writer 的工具（Git、JSON Schema、pytest、SQLite、Parquet、SBOM）越可大用；越靠近 owner/authority/order/evidence 的工具（OpenSpec、MLflow、Hermes、XQ/FDA、MCP）越只能薄接或條件試點。
2. **Windows 單機相容性**：DuckDB/SQLite、Python stdlib、pytest 較適合單機；Temporal/Restate/Kafka/Redis/K8s/Neo4j 在單人單機無量測瓶頸時屬反向設計（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md:L33`；`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L282`）。
3. **版本／授權風險**：所有工具皆有版本漂移與授權未核風險；vectorbt 曾有 Commons Clause/fair-code 限制需商業審查，Shioaji 憑證/費用/權利未證，FinMind 權利/retention 未證；MLflow/Qlib 仍有 ECP HARD vs DOC17 衝突。
4. **可退出性**：能否 ProviderOFF 後回到本地路徑（FTS5、stdlib unittest、本地 Markdown/TSV/JSON、Git snapshot）是採用的硬門；沒有退出路徑的不進 critical path。
5. **是否形成第二真相**：任何自帶 DB/schema/scheduler/model registry/control plane 的工具，都必須 prove「只是 adapter/projection」，否則列 `DO_NOT_BUILD`。

### 7.4 替代方案比較

- **DB/搜尋**：SQLite WAL/FTS5/BM25 為預設；DuckDB/Parquet/Arrow 作列式分析與重播；QMD/vector/graph 只在 Recall Need 且既有 FTS5 不足時試點；Neo4j/GraphRAG 不預設（`R4_PRO_TECH_DOC/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md:L295`；`deliverables/technical_zone_adoption.tsv` Z-06/Z-07/Z-10）。
- **Schema/測試**：Pydantic＋JSON Schema＋pytest＋Hypothesis＋stdlib unittest；Pandera/Great Expectations 只列參考，避免第二 validation framework（M-01/M-04）。
- **Spec view**：OpenSpec 只作 lossless view importer/exporter；Spec Kit 只在真 gap 下試點；不得擁有 PIPD/SBL canonical（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L398`；BP-03）。
- **研究／實驗**：MLflow/Qlib 保持 HOLD；DVC/vectorbt/NautilusTrader/skfolio/MAPIE 等只作參考與 benchmark；不能把研究平台當 Trial SSOT（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1126-L1127,L1541,L1549`；`R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-12_2026-07-24_r1.md:L549`）。
- **觀測/CI/供應鏈**：OpenTelemetry 只作 local trace→EvidenceEnvelope；SBOM/Sigstore/SLSA/OpenSSF 只作 release scope 證據；CI green、SBOM、簽章皆非 R16/R18 或 Publisher（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L449`）。
- **Host/UI/桌面**：Hermes 只 optional UI/manager；XQ/XQScript 只 observation/compile/backtest provider；pywinauto/UIA 必須在 FDA message-level permission 與 exact build/lease 下；broker_live_submit 永久 DENY（同檔 `L586`；A-52..A-54/A-58）。
- **資料供應商**：TWSE/TPEx 官方 rule/calendar 只做 immutable RuleSnapshot；FinMind/Shioaji 只條件式歷史/唯讀，憑證、費用、權利未證，Live 不預設（A-55..A-57）。

---
## 8. 最小自建與取捨（tradeoffs）

### 8.1 8 個最薄自建 invariant（M-01..M-08）

| ID | 最小自建 invariant | 核心契約 | 可外部供應 | 不可外包／拒收條件 |
|---|---|---|---|---|
| M-01 | FSDT Contract & Domain Schema Kernel | canonical typed objects、units/currency/tick/lot、clock/error、Sensitivity/authorization invariants | Pydantic/JSON Schema 只作驗證；DuckDB/Parquet 只作資料 | 不可外包或拆成第二 Kernel；缺 owner/reader/schema→HOLD |
| M-02 | PIT / Rights / Market Rule Thin Gate | ClockVector/RuleSnapshot/RightsEpoch、as-of 查詢與拒收 | SQLite/FTS5/DuckDB/Arrow、TWSE/TPEx snapshot | 時間因果與 rights 判斷不可由 DB/LLM/UI 反向定義 |
| M-03 | Financial Decision / Effect / Reconcile Boundary | RiskAuthorization/VetoReceipt、OrderIntent/EffectAttempt/Receipt、UNKNOWN state machine | Fabric FDA/Lease、XQ/XS 7 slots | 金融 Writer/Risk/BoR/Release 不可外包；GUI ACK≠Fill；Live DENY |
| M-04 | Evidence / Claim / Independent Acceptance Envelope | EvidenceEnvelope/ClaimCeiling/Oracle/POS-NEG/四軸 provenance | CKRS、OTel、W3C PROV、Git/SHA、pytest/Hypothesis | 獨立 checker/Publisher/HGK 不可自簽；coverage≠semantic truth |
| M-05 | Thin External Adapter / Port Layer | typed ports、ProviderOFF、fallback、version/capability manifest | Pydantic/JSON Schema、stdlib adapters | 不得把外部 model/schema/API 反向當 canonical；第二 runtime/queue/DB 不自建 |
| M-06 | WnM / B / Work Control Bridge | AES PlanRevision/Grant/Lease/EffectAttempt 對應 R5 WnM/B/PH；WF-01..06/18 phase | AES 1.0.0、Native Codex、Git worktree、CKRS DAG | 不建第二 scheduler/queue/PIPD compiler；B→W PASS 不可偷渡 |
| M-07 | Minimal Operator/Report Surface | read-only projection of artifacts/evidence/replay/risk；Markdown/TSV/JSON/靜態 HTML | Markdown/TSV/JSON；Streamlit/Charts conditional | 不建完整 trading terminal/chart/Agent UI；UI/dashboard 不當真相 |
| M-08 | Governance / Adoption / Exception Register | decision ledger：Need/FitGap/pin/license/owner/consumer/ProviderOFF/exit/claim ceiling | AES/CKRS receipts、Git commit、source inventory | Owner/HGK/PolicyEpoch/Release 不可外包；CR/TT 保留 HOLD |

### 8.2 六個 logical ports 與資料流

M-01..M-08 不是 8 個服務，而是共用少量介面的薄層；可壓成 6 個 logical ports：Kernel/Contract、Control/Work、Data/Knowledge、Research/Validation、Execution Fact/World、Provider/Adoption。單向資料流是 `canonical source/contract → guard/reducer（schema、PIT/rights、grant/lease）→ external adapter/provider → effect/readback → evidence/reconcile → claim ceiling`。任一 port 若需要自帶 scheduler、DB、policy engine 或第二 control plane，即判定設計超界。

### 8.3 自建觸發條件（何時才可以自己造）

只有同時滿足以下條件才允許新增自建元件： (a) 外部能力無法表達不可外包 invariant；(b) 有具名 Owner Need、可量測 SLO/安全/Windows 缺口；(c) 不形成第二 writer/DB/control plane；(d) license/退出/ProviderOFF/rollback 可接受；(e) 有 POS/NEG fixture 與獨立 acceptance oracle。否則只能 `DIRECT_ADOPT_NATIVE`、`ADOPT_THIN_ADAPTER`、`CONDITIONAL_PILOT`、`REFERENCE_ONLY` 或 `DO_NOT_BUILD`。

### 8.4 不採納方案與淘汰自建

- **不採納**：一次下載 440/513/54/378、把 17 技術區當 17 服務、把 OpenSpec/Spec Kit 當第二 PIPD Writer、把 MLflow/Qlib 當 Trial SSOT、把 SQLite/DuckDB 當金融真相、把 RAG/LLM/GraphRAG 當方法 Truth、把 CI/SBOM/簽章當 R18、把 Hermes/XQ/FDA UI ACK 當 Broker Fill、把研究回測或 paper PnL 當 Active 策略、把 SWOF/FHS 假設成可用基座、把 packaged `aes loop audit` 假裝 PASS。
- **可刪／可薄化**：重複 DB/查詢引擎、自寫 JSON schema validator、自寫 test runner/property engine、自造 CI/供應鏈平台、自造 UI framework/trading terminal、第二 scheduler/queue、通用 RAG/Graph 平台、通用實驗追蹤平台、重複的 spec compiler 或 blueprint compiler。
- **不可刪保護**：R02/R09/R00/R13/R16/R18、HITL/SoD/Maker-Checker 分離、PIT/Rights/ClosedBar、OriginalID–Child–NEG、Broker BoR/UNKNOWN reconcile、claim ceiling、ProviderOFF、三 OFF baseline、`FIN_ORDER=DENY`。

### 8.5 關鍵取捨

| 取捨 | 選項 A | 選項 B | 本輪裁決 |
|---|---|---|---|
| 重用 vs 自建 | 直接用 commodity OSS 省工時 | 自建可控但重工 | 先外部；authority boundary 才自建 |
| 功能速度 vs 安全 | 讓外部工具直寫 canonical/order | 薄 adapter/read-only | 安全優先；速度靠外圍商品化 |
| 本地 vs 雲服務 | 單機 local-first 低運維 | 雲端服務可擴張 | local-first；有量測瓶頸與 Owner Need 才試點 |
| 研究豐富 vs 真相 | 多模型/平台/GraphRAG | 薄契約與可截斷 projection | 研究可豐富，Truth 只留一套 |
| 治理 vs 輕量 | 完整治理平台 | 過度輕量會失保護 | 保必要保護、刪治理副本 |
| 彈性 vs pin | 跟最新版本 | 嚴格 pin/退出 | 版本觀測不等於准入；先 pin/probe |

---

## 9. 反證、衝突與 HOLD（counterevidence）

### 9.1 未被證據支持的升格主張

| 主張 | 反證／限制 | 處置 |
|---|---|---|
| 「外部工具已採用／已安裝／已合格」 | 本研究未安裝任何套件；R3/R5 440 表只是設計施工矩陣；web hit 只證公開文件存在 | 全部保持 `HOLD_NOT_INSTALLED`；須 new probe/license/consumer |
| 「AES/CKRS 是 R3/R5 的歷史決議」 | R3/R5 原文 `AES`／`CKRS`／`PA-ASES` literal = 0；由 Phase1–4 推論 | 標研究推論，需原 Owner CR 正式化 |
| 「SWOF/FHS 已成立、可用」 | `SWOF_ABI_UNBOUND`、`HOST_PENDING`、`REPO_UNBOUND`；三 OFF baseline 是設計命題 | 不當 installed/base；需求以 AES 全棧或外部工具承接 |
| 「MLflow/Qlib 已可由作者改 OPTIONAL」 | ECP HARD 與 DOC17 RESEARCH_ONLY/EVAL 衝突未解（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1107,L1126-L1127,L1541,L1549`） | 保留 `HARD_SOURCE_FITGAP_HOLD`，交原 Owner/FitGap |
| 「R4 專業文獻是 SQS 的正式技術選型」 | R4 對 SWOF/FHS/SQS-THC/GENIE/OpenSpec/AQTDT literal 0；全屬專業方法／研究語料 | 只作 G0 method/reference，不當 lineage 或 requirement |
| 「54/378/972 已是服務或已合格」 | 54 Golden 全 `EXPECTED_NOT_OBSERVED`；378 是 54×7 適用矩陣；972 是候選配對 | 不作部署數；保留分母身份 |
| 「CI green / SBOM / 簽章 = R18 / Release」 | 來源明列不能當 Publisher/R18；簽章只證 key/identity，不證金融真相 | 只能當 release scope 證據，需獨立 checker |
| 「Model/LLM/研究測試結果 = Truth」 | Taleb/AQT/TW-ICT/ICT&SMC 明禁單一 metric/模型/回測升格 | 全部只作 Candidate／支援證據 |
| 「R5 SST 已 supersede 全部舊冊」 | SST 自標 AUTHOR_DESIGN_ONLY、reader UNBOUND、SUPERSESSION_PENDING、Q/H open | 多世代並列；不自動採取代權 |
| 「CKRS audit coverage 1.0 = 全 680 檔語義深讀」 | report-audit 只做 filename/locator 字串檢查；corpus 有 381MB | 只作 heuristic；不作閱讀率或真理證明 |

### 9.2 必須保留的 HOLD／衝突清單

1. **MLflow/Qlib Requiredness 衝突**：ECP HARD vs DOC17 RESEARCH_ONLY/EVAL → `HARD_SOURCE_FITGAP_HOLD`。
2. **Hermes 版本漂移與 Host 未證**：v0.22.5 → v0.23.1 → v0.23.2；`HOST_PENDING`；tag≠installed。
3. **OpenSpec/Spec Kit 作者候選版本**：R5 SST 列 v2.1.1、本輪 web 觀測 v2.4.2；未 pin／未安裝／未 license 核。
4. **SWOF/FHS 未證**：`SWOF_ABI_UNBOUND`、FHS 五 Seam 與七根正交互不映射；無 SWOF/FHS 已實作證據。
5. **ICT 34/35**：35 分母 vs 34 表列；34 Upstream + 1 Owner Pending。
6. **80/83 B 字面**：24 W 表內 83 B 種子 vs 80 B 字面；`CR-B-80-VS-83_OPEN`；B 為動態 bounded 包。
7. **FiveClocks alias**：R3 r4 `event_at/observed_at/available_at/known_at/decision_as_of` vs FSDT DOC-06 canonical 欄位；須顯式 mapping（`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L5739`；`R1_SQS_THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md:L422`）。
8. **R1/R2 角色命名碰撞**：SQS DOC-08 與 ECP DOC-00 對 R09/R13/R16/R18 有兩套語義；必須 namespace 化。
9. **14 檔日期污染**：inventory 自動日期誤判；已人工校正，不覆寫來源。
10. **實作缺口**：`src/kernel/fsdt/__init__.py` 自標 `PRE-SEEDED skeleton`，且以 Python `float` 表示 price/quantity/contract_multiplier，與 FSDT 禁未約束 float 有 implementation gap；不能當金融核心完成證明。
11. **AES loop audit FAIL_CLOSED**：packaged runtime 缺 DOP/RCC/TRC/JIT/EDL/FSOC 工件即 fail closed，保留不造假補件。
12. **verifier 能力上限**：同模型內部 verifier 不是獨立 R16/R18、不是人類審查或 Host 認證。

### 9.3 Verifier 處理

`l4-verifier` 以唯讀方式審查報告、總表、TSV/JSON 同源性、locator、claim ceiling、63 vs 61 對帳、外部工具證據與最小自建邊界；findings 修補後 re-review，詳 `lanes/l4-verifier/verifier-report.md`、`lanes/l4-verifier/rereview.md` 與 `claims.json`。Verifier lane 的建議不升格為 Owner/R16/R18 核准。

---
## 10. 建議與導入波次（recommendation）

### 10.1 總體建議：External-first、thin-authority、HOLD-by-default

1. **先外部商品化，後條件式服務**：先採用 Python/stdlib/Pydantic/JSON Schema、pytest/Hypothesis、SQLite/FTS5、DuckDB/Parquet/Arrow、Git/GitHub Actions/供應鏈工具；有狀態平台（Temporal、Restate、MLflow、Qlib、Kafka/Redis、K8s、Neo4j）先不做，保留 Need/FitGap 觸發與退出路徑。
2. **先凍結 authority boundary，再談整合**：所有外部工具先進 Decision Card；沒有 `owner/version/license/probe/consumer/ProviderOFF/rollback` 不得升 `installed/qualified`；`src/kernel/fsdt`、R09/R00/R13/R16/R18、HGK 不外包。
3. **先薄 adapter，後自建**：能用 projection、schema、fixture、receipt、read-only view 解決的，就不建 service、DB、scheduler、UI framework 或第二 control plane。
4. **先證據，後擴張**：每次導入以 POS/NEG/EDGE/SEC fixture 與 Oracle 標記，ProviderOFF 時回到本地 fallback；研究輸出只可為 Candidate，不得自動 promotion。

### 10.2 建議的 M0–M6 波次（研究提案，未執行）

| 波次 | 目標 | 主要外部工具 | 最小自建／交付 | 退出條件 |
|---|---|---|---|---|
| **M0 邊界凍結** | Owner/Reader 邊界、11 類 protected core、8 個 minimal invariant、三 OFF baseline | AES/CKRS local only | 邊界卡、Decision Card、negative fixture 清單 | 未凍結 scope/owner 即停 |
| **M1 本地研究切片** | SQLite FTS5＋DuckDB/Parquet/Arrow＋Pydantic/JSON Schema＋pytest/Hypothesis 的 BL-01 研究切片 | SQLite、DuckDB、Parquet、Arrow、Pydantic、pytest、Hypothesis | M-01/M-02/M-04 最小 schema/guard/fixture | 缺 rights/PIT/owner/source 即 HOLD |
| **M2 TQAEP／ports 與證據** | 6 logical ports、receipt envelope、EvidenceEnvelope/claim ceiling、ProviderOFF | CKRS、W3C PROV、OTel local | M-04/M-05/M-08；每 port NEG oracle | audit/verify fail 不得宣完成 |
| **M3 真 repo E2E（受限）** | 在真 repo 以 AES WorkOrder/WriteSet/Grant 做唯讀或沙盒 E2E | Native Codex、Git worktree、AES | M-03/M-06/M-07 最小 glue | 無 Grant/WriteSet/回滾即停 |
| **M4 條件式 TRC／TRC 試點** | 只有量測瓶頸與 Owner Need 時單一試點 MLflow/Qlib/Temporal/Restate | 條件式候選 | thin adapter、exit/export/ProviderOFF | 無 license/probe/FitGap 即不開 |
| **M5 Host/XQ/Broker 唯讀 late binding** | Hermes optional UI、XQ/FDA 7 slots、TWSE/TPEx RuleSnapshot、資料供應商唯讀 | Hermes、XQ/XS、FDA、TWSE/TPEx、FinMind/Shioaji（條件） | M-03/M-07；exact build/SKU/lease；broker_live_submit DENY | HOST_PENDING 或 Rights 未證即 HOLD |
| **M6 獨立 release 討論** | 只有 R16/R18/HGK/Owner 具備且 receipts 完整才談 | 原 release/gate stack | 不在本研究授權內 | 無 Owner/Host/R16/R18 即不宣 |

### 10.3 30／60／90 日工程 backlog（建議，未執行）

- **30 日**：完成 Decision Card 模板；建 SQLite FTS5＋DuckDB as-of adapter 與 PIT/Rights NEG fixture；Pydantic/JSON Schema round-trip；pytest/Hypothesis property tests；OpenSpec lossless view round-trip（不寫 canonical）；補齊所有外部候選 license/version/Windows 待證欄。
- **60 日**：落地 6 ports 與 receipt envelope；OTel→EvidenceEnvelope local trace；GitHub Actions/供應鏈 evidence 最小 workflow；XQ/FDA 7 slots 唯讀 adapter 與 `broker_live_submit` DENY negative test；三 OFF baseline 演練。
- **90 日**：在真 repo 以 AES WorkOrder/WriteSet/Grant 完成 M3 E2E；條件式 M4 試點若真瓶頸出現才開；由 Owner/Reader/Checker 決定是否進 M5/M6。任何一步缺 FitGap/rollback 即停在原波次。

---

## 11. 證據與 Claim Ledger（evidence）

### 11.1 證據檔與產物

- **Corpus inventory**：`evidence/corpus-inventory.json`（680 檔、381,159,982 bytes、2,476,689 lines、24,174,972 CJK、unique SHA 635、duplicate SHA groups 41）；`evidence/generation-corrections.md`（14 檔日期污染與世代校正）；`evidence/corpus-map.md`。
- **Locator validation**：`evidence/locator-validation.json`（R1–R5 portable locators 路徑/行號檢查；不作語義 entailment）。
- **CKRS**：`ckrs/brief.json`、`ckrs/jit-state.json`、`ckrs/coverage-outline.md`、`ckrs/searches/*/query-ledger.json`、`ckrs/verification/*`、`ckrs/evidence-ledger.md`、`ckrs/coverage-matrix.csv`、`ckrs/reverse-audit.md`、`ckrs/intent-quotes.md`、`ckrs/source-manifest.json`、`ckrs/report-audit.json`、`ckrs/delivery-manifest.json`。
- **Master tables**：`deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md/.json`、`deliverables/external_candidates.tsv`、`domain_adoption_decisions.tsv`、`technical_zone_adoption.tsv`、`integration_blueprints.tsv`、`minimal_self_build.tsv`、`adoption_summary.json`。
- **SWOF/FHS 取代**：`replacement/sw-of-fhs-to-aes-phase4-matrix.md`。
- **Taxonomy**：`taxonomy/adoption_taxonomy.md`（七模式、四層正交分類、最小化判準、命名空間防衝突）。
- **外部證據**：`tools/external-tool-evidence-phase4.md`、`tools/web-evidence-phase4.json`。
- **Lane 證據**：`lanes/l1-external-adoption/`（72 claims）、`lanes/l2-minimal-core/`（50 claims）、`lanes/l3-source-wheels/`（65 claims）、`lanes/l4-verifier/`（verifier report/claims/rereview）。
- **AES receipts**：`control/receipts/aes-version.json`、`aes-doctor.json`、`ckrs-version.json`、`plan-import.json`、`ckrs-v050-binding.json`、`dispatch-ticket-T01.json`、`execution-grant-T01.json`、`grant-verify-T01.json`、`aes-loop-audit.json`；`control/activation.json`；`control/acceptance-summary.json`；`AES-DELIVERY-MANIFEST.json`。
- **GitHub readback**：`control/receipts/github-readback.json` 與 workspace root `FINAL_REMOTE_READBACK_PHASE4.json`；只證遠端路徑與 SHA-256 一致，不是 release／Host attestation。

### 11.2 Material claim verification 與 challenge

CKRS evidence-verify/challenge 針對 2 個 material claims 做本地來源核證（不是全部 187 claims）：

1. **C-P4-01（R3/R5 作者設計、非 Owner/Host 核准）**：以 R3 r4、R5 L1 PLP r2、R5 SST 11-21 r2 三個不同來源檔驗 provenance/independence/semantic alignment，challenge query 反查 `release: GRANTED` 無支持；claim-level `VERIFIED`（兩獨立來源以上），但整體 `research_status=BLOCKED`（coverage channels 空），不得升格為整份研究已驗證。
2. **C-P4-02（Hermes 目標版本漂移僅設計 pin）**：R3 技術選型 v0.22.5、R3 r4 v0.23.1、R5 SST v0.23.2，皆 `AUTHOR_DESIGN_ONLY`／`HOST_PENDING`；challenge query `HOST_INSTALLED: YES` 無支持；claim-level `VERIFIED`，整體仍 `BLOCKED`。

詳 `ckrs/verification/verification-summary.json` 與 `ckrs/evidence-ledger.md`。

### 11.3 Locator 與來源覆蓋

本報告的 R1–R5 locator 以 `ROOT/path:Lx` 表示；另有 explicit `file:` locator（例：`file:【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md:53`）可由 CKRS report-audit 解析。附錄列出全部 680 檔清單與 SHA 前綴；report-audit 的來源覆蓋是檔名字串 heuristic，不是逐行閱讀證明；實際方法為全量 inventory＋metadata／heading 導覽＋三條 lane 抽讀與 claims 短引驗證，不宣稱逐行語義深讀全部 680 檔。

---

## 12. 限制（limitations）

1. **來源均為作者端設計／研究文件**：R1–R5 不是 Owner 核准、不是 Host 實測、不是 runtime／production／live；所有研究結論僅到 `SOURCE_BASED_DESIGN_ANALYSIS_AND_LOCAL_STRUCTURAL_RECEIPTS`。
2. **未安裝、未採購、未 License Clear**：所有 61 個外部候選均為研究裁決；未執行 Windows 實機 probe、未產生 SBOM/CVE、未驗 license 原文、未驗 consumer ACK、未接真 repo E2E、未執行 ProviderOFF 演練。
3. **Web 覆蓋不對稱**：本輪 fresh web 僅回傳 3 組（OpenSpec、DuckDB/SQLite、pytest/Hypothesis），MLflow、Hermes 未回傳，沿用 Phase2/3 baseline；440 技術身份未逐項 web 查核；web 命中只支持公開存在性，不是 admission。
4. **僅少數 material claims 驗證**：CKRS evidence-verify 只對 2 個 claims 做 claim-level 核證；其餘 185 claims 為文件／推論／GAP，未獨立驗證；整體 `research_status=BLOCKED`。
5. **verifier 非外部獨立**：`l4-verifier` 是同模型內部 lane，不是外部 R16/R18、不是人類審查或 Host 認證；verifier findings 已修補但不構成 Owner 核准。
6. **AES loop audit FAIL_CLOSED**：packaged runtime 本輪缺 DOP/RCC/TRC/JIT/EDL/FSOC 工件時 fail closed；不補造或改寫為 PASS。所有 AES/CKRS local receipts 皆 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。
7. **Implementation gap**：worktree 中 `src/kernel/fsdt/__init__.py` 是 `PRE-SEEDED skeleton` 且使用 Python `float` 表示價格／數量／乘數，與原 FSDT 契約有差額；不能當成金融核心已完成或可用證明。
8. **母數與重複來源**：680 檔中 unique SHA 635、duplicate groups 41；重複 SHA 群不是獨立來源；14 檔日期污染已校正；不同 namespace 分母不可相加；63 U1 觀測 vs 61 A 導入列不是同一分析單位。
9. **多項 HOLD 未解**：MLflow/Qlib Requiredness、Hermes/OpenSpec 版本、SWOF/FHS ABI、ICT 34/35、80/83 B、FiveClocks alias、R1/R2 角色命名碰撞、R4 無 lineage、R5 SST supersession pending 等仍待原 Owner/FitGap/CR；本研究不代為裁決。
10. **無 production/live 權限**：`FIN_ORDER=DENY`；`broker_live_submit` 永久 DENY；Paper/Backtest/GUI ACK/Broker Fill 嚴格分離；任何真交易、真券商、真發行、真 release 均不在本任務授權內。

---

## 13. 交付物導覽與重跑

| 路徑 | 內容 |
|---|---|
| `ckrs/research-report.md` | 本 canonical 報告（13 dimensions＋680 檔附錄索引） |
| `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md/.json` | 61 候選、14 domain、17 zone、10 blueprint、8 minimal 的同源總表 |
| `deliverables/external_candidates.tsv` | 61 列外部／既有候選（決策、native capability、整合模式、thin self-build、protected boundary、source ref） |
| `deliverables/domain_adoption_decisions.tsv` | 14 域 adoption map（含 evidence 錨點） |
| `deliverables/technical_zone_adoption.tsv` | 17 技術區塊 adoption map |
| `deliverables/integration_blueprints.tsv` | 10 實際整合藍圖 |
| `deliverables/minimal_self_build.tsv` | 8 個最薄自建 invariant |
| `deliverables/adoption_summary.json` | 決策統計、63↔61 對帳、not_claimed |
| `deliverables/外部開源整合導入裁決總表_研究報告.md` | 中文檔名報告副本 |
| `deliverables/外部開源整合導入裁決總表.md` | 中文檔名總表副本 |
| `replacement/sw-of-fhs-to-aes-phase4-matrix.md` | SWOF/FHS 未證需求→AES 全棧／外部工具取代矩陣 |
| `taxonomy/adoption_taxonomy.md` | 七模式 adoption taxonomy、四層分類、最小化判準 |
| `tools/external-tool-evidence-phase4.md` / `.json` | 本輪 fresh web 3 組與 baseline 外部工具證據 |
| `lanes/l1-external-adoption/`、`l2-minimal-core/`、`l3-source-wheels/`、`l4-verifier/` | 三研究 lane 與 fresh verifier 證據 |
| `ckrs/` | brief、JIT DAG、searches、verification、evidence ledger、coverage matrix、reverse audit、intent quotes、source/report audit/delivery manifest |
| `control/` | Goal/Plan/lanes/state、AES/CKRS activation/grant/verify、acceptance summary、receipts |
| `scripts/` | inventory、table build、source manifest、append source index、locator validate、evidence verification、acceptance、readback |

重跑原則：先重建 tables（`python -B scripts/build_phase4_tables.py`），再生成 evidence verification、source manifest、append source index、report-audit、delivery manifest、AES receipts 與 GitHub readback；每次重新生成 manifest 後，必須重新驗證 manifest 與 readback，避免文字檔 LF/CRLF 造成 stale hash。

---

## 14. 主要來源 locator 導讀（精選）

- 原工程／產品公式／安全起點：`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70,L75-L81,L185-L187`
- 原非目標／重造與第二真相：`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md:L140`；`R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L166,L544`
- 輕治理、外部能力／不移轉 authority：`R2_DESIGN_INTENT/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md:L75,L286-L290,L335`；`R2_DESIGN_INTENT/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md:L42`
- 用戶重用外部輪子 Prompt：`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L489,L1880,L1882`；`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L503,L506,L1362,L1936`
- 技術取捨優先序與 HARD 衝突：`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L52,L54,L1107,L1109,L1126-L1127,L1541,L1549`
- 五窄腰／安全因果／R00–R19：`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L383,L436-L442,L1252,L1280-L1281`
- R5 SST 三 OFF／Hermes target／版本候選：`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31,L68,L72,L398,L420-L451,L501-L519,L586,L611`
- R4 方法／生存／專業限制：`R4_PRO_TECH_DOC/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md:L53`；`R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md:L38`；`R4_PRO_TECH_DOC/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md:L94`
<!-- ALL_680_SOURCE_INDEX -->

| Root | Relative path | Lines | Bytes | Generation | Effective date | SHA-256 prefix |
|---|---|---:|---:|---|---|---|
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-00_2026-08-04_r2.md` | 3844 | 235308 | G0_INITIAL_ORIGIN | 2026-08-04 | `db2d911f1cad03a4` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md` | 2128 | 175256 | G0_INITIAL_ORIGIN | 2026-08-04 | `cd29f9afe23ff045` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-02_2026-08-04_r2.md` | 5540 | 522926 | G0_INITIAL_ORIGIN | 2026-08-04 | `2df0c1af385a048a` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md` | 8097 | 385383 | G0_INITIAL_ORIGIN | 2026-08-04 | `244853748769d3c9` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md` | 3705 | 320628 | G0_INITIAL_ORIGIN | 2026-08-04 | `a4f736f084118f36` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-05_2026-08-04_r2.md` | 6862 | 2390346 | G0_INITIAL_ORIGIN | 2026-08-04 | `3834a10efbe26def` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-06_2026-08-04_r2.md` | 4189 | 257663 | G0_INITIAL_ORIGIN | 2026-08-04 | `d18930b18aecabb2` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-07_2026-08-04_r2.md` | 6648 | 410261 | G0_INITIAL_ORIGIN | 2026-08-04 | `a01f83c4cbbce1dd` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md` | 8121 | 548799 | G0_INITIAL_ORIGIN | 2026-08-04 | `5200271c7af1c9fe` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-09_2026-08-04_r2.md` | 23577 | 724552 | G0_INITIAL_ORIGIN | 2026-08-04 | `09494ac68030174b` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-10_2026-08-04_r2.md` | 4811 | 440166 | G0_INITIAL_ORIGIN | 2026-08-04 | `4d9eba36c4ef90e6` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-11_2026-08-04_r2.md` | 16959 | 814522 | G0_INITIAL_ORIGIN | 2026-08-04 | `cdeb06eefc2dacac` |
| R1_SQS_THC | `【1】SQS-THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-12_2026-08-04_r2.md` | 11462 | 484541 | G0_INITIAL_ORIGIN | 2026-08-04 | `628042692d83a2b7` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-00_2026-07-31_r2.md` | 6716 | 373457 | G0_INITIAL_ORIGIN | 2026-07-31 | `04e0e3071127ef0b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-01_2026-07-31_r3.md` | 10314 | 1110401 | G0_INITIAL_ORIGIN | 2026-07-31 | `410dab9ad0c18720` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-02_2026-07-31_r3.md` | 6527 | 417544 | G0_INITIAL_ORIGIN | 2026-07-31 | `0ccaad683490348d` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-03_2026-07-31_r2.md` | 13665 | 935926 | G0_INITIAL_ORIGIN | 2026-07-31 | `fa7cb4385785df19` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-04_2026-07-31_r3.md` | 6661 | 505175 | G0_INITIAL_ORIGIN | 2026-07-31 | `9cb79be47f648bca` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-05_2026-07-31_r2.md` | 4312 | 1147080 | G0_INITIAL_ORIGIN | 2026-07-31 | `ae68fa557dd5591f` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-06_2026-07-31_r2.md` | 4172 | 340131 | G0_INITIAL_ORIGIN | 2026-07-31 | `3cd6e70cef7047d8` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-07_2026-07-31_r2.md` | 8465 | 641558 | G0_INITIAL_ORIGIN | 2026-07-31 | `b36f9d2615d30e0b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-08_2026-07-31_r2.md` | 4427 | 273034 | G0_INITIAL_ORIGIN | 2026-07-31 | `daa1dfaa0f356592` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-09_2026-07-31_r2.md` | 8460 | 965499 | G0_INITIAL_ORIGIN | 2026-07-31 | `f4c7340f8eaf812d` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-10_2026-07-31_r2.md` | 5216 | 426071 | G0_INITIAL_ORIGIN | 2026-07-31 | `bcee23ab941d74a7` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-11_2026-07-31_r2.md` | 11463 | 376936 | G0_INITIAL_ORIGIN | 2026-07-31 | `2172b47fbde22310` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-12_2026-07-31_r3.md` | 13169 | 1319393 | G0_INITIAL_ORIGIN | 2026-07-31 | `e763ca0a79271fca` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-13_2026-07-31_r3.md` | 4494 | 387581 | G0_INITIAL_ORIGIN | 2026-07-31 | `b2b7dd12fc18d5f8` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-14_2026-07-31_r3.md` | 9318 | 683315 | G0_INITIAL_ORIGIN | 2026-07-31 | `09b7fcd6c03ad32f` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-15_2026-07-31_r2.md` | 3764 | 244196 | G0_INITIAL_ORIGIN | 2026-07-31 | `adb18bfc49d6e57b` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-16_2026-07-31_r2.md` | 3271 | 202100 | G0_INITIAL_ORIGIN | 2026-07-31 | `2f6876f3fc506863` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-17_2026-07-31_r2.md` | 5057 | 865622 | G0_INITIAL_ORIGIN | 2026-07-31 | `a484543434bea321` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-18_2026-07-31_r2.md` | 12797 | 581060 | G0_INITIAL_ORIGIN | 2026-07-31 | `d502d0fa3e626c12` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-19_2026-07-31_r2.md` | 8902 | 718037 | G0_INITIAL_ORIGIN | 2026-07-31 | `2ceb70d7cc15f1d1` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-20_2026-07-31_r2.md` | 18060 | 1333275 | G0_INITIAL_ORIGIN | 2026-07-31 | `7d96f4862353bb37` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-21_2026-07-31_r2.md` | 10130 | 1314674 | G0_INITIAL_ORIGIN | 2026-07-31 | `b5108601cc830776` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-22_2026-07-31_r2.md` | 10327 | 705715 | G0_INITIAL_ORIGIN | 2026-07-31 | `fab83ab0bff3b464` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-23_2026-07-31_r2.md` | 6172 | 471228 | G0_INITIAL_ORIGIN | 2026-07-31 | `0cb380c69987acfc` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-24_2026-07-31_r2.md` | 9425 | 611323 | G0_INITIAL_ORIGIN | 2026-07-31 | `3ded710847a00220` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-25_2026-07-31_r2.md` | 11928 | 1151452 | G0_INITIAL_ORIGIN | 2026-07-31 | `366a9d57c36cb3cd` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-26_2026-07-31_r2.md` | 7971 | 840878 | G0_INITIAL_ORIGIN | 2026-07-31 | `3a98629b3f5984c0` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-27_2026-07-31_r2.md` | 17587 | 1073437 | G0_INITIAL_ORIGIN | 2026-07-31 | `6d95955e1100ab84` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-28_2026-07-31_r2.md` | 4360 | 259043 | G0_INITIAL_ORIGIN | 2026-07-31 | `1f8737ef5ad1a75e` |
| R1_SQS_THC | `【1】SQS-THC/【2】TW-ICT_FSDT-Stack_專業技術文檔/TW-ICT_FSDT-Stack_專業技術文檔_DOC-29_2026-07-31_r2.md` | 14813 | 1346543 | G0_INITIAL_ORIGIN | 2026-07-31 | `5ce3b383308b718e` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-00_2026-08-26_r2.md` | 3790 | 621943 | G0_INITIAL_ORIGIN | 2026-08-26 | `1eed6ad19df66715` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-01_2026-08-27_r2.md` | 2196 | 273752 | G0_INITIAL_ORIGIN | 2026-08-27 | `90f18b632e66e9a5` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-02_2026-08-27_r2.md` | 8816 | 2035324 | G0_INITIAL_ORIGIN | 2026-08-27 | `950f0dea28a2fc00` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-03_2026-08-27_r2.md` | 2551 | 223534 | G0_INITIAL_ORIGIN | 2026-08-27 | `151a4baa17c84bde` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-04_2026-08-27_r2.md` | 2582 | 362130 | G0_INITIAL_ORIGIN | 2026-08-27 | `4fcfe69eccb803df` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-05_2026-08-27_r1.md` | 3536 | 290068 | G0_INITIAL_ORIGIN | 2026-08-27 | `4cfbf9ca5e783963` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-06_2026-08-27_r2.md` | 2667 | 256001 | G0_INITIAL_ORIGIN | 2026-08-27 | `ef845f7da28c5e30` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-07_2026-08-27_r2.md` | 12991 | 2121631 | G0_INITIAL_ORIGIN | 2026-08-27 | `c16a5d678397eaa3` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-08_2026-08-27_r2.md` | 2110 | 161019 | G0_INITIAL_ORIGIN | 2026-08-27 | `9ac4eed2dedb8364` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-09_2026-08-27_r2.md` | 18277 | 14297132 | G0_INITIAL_ORIGIN | 2026-08-27 | `fcf87f8840689bb0` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-10_2026-08-27_r2.md` | 4036 | 818878 | G0_INITIAL_ORIGIN | 2026-08-27 | `288a54eb7064abfd` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-11_2026-08-27_r2.md` | 6927 | 1653448 | G0_INITIAL_ORIGIN | 2026-08-27 | `77eed7e3227f0908` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-12_2026-08-27_r2.md` | 8449 | 1157659 | G0_INITIAL_ORIGIN | 2026-08-27 | `a100b0dff6b172d1` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-13_2026-08-27_r2.md` | 7908 | 873477 | G0_INITIAL_ORIGIN | 2026-08-27 | `4237a5d9c82533f7` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-14_2026-08-27_r2.md` | 2458 | 318666 | G0_INITIAL_ORIGIN | 2026-08-27 | `006b697ae60c456f` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-15_2026-08-27_r2.md` | 2245 | 241339 | G0_INITIAL_ORIGIN | 2026-08-27 | `1db94a94b7453d52` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-16_2026-08-27_r2.md` | 3056 | 229258 | G0_INITIAL_ORIGIN | 2026-08-27 | `fbc6d5f9505b6395` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-17_2026-08-27_r2.md` | 4734 | 3259704 | G0_INITIAL_ORIGIN | 2026-08-27 | `6cbaa826a2eb87f6` |
| R1_SQS_THC | `【1】SQS-THC/【3】SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP/SQS-THC_TW-ICT_FSDT-Stack_台股當沖ECP_DOC-18_2026-08-27_r2.md` | 1643 | 303147 | G0_INITIAL_ORIGIN | 2026-08-27 | `8de395e9682253df` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-01.md` | 10833 | 1608622 | G0_INITIAL_ORIGIN | 2026-07-29 | `e426733818ee9fed` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-02.md` | 25392 | 1548737 | G0_INITIAL_ORIGIN | 2026-07-29 | `f552bc31de6ff5f0` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-03.md` | 17604 | 1632903 | G0_INITIAL_ORIGIN | 2026-07-29 | `54d0a6c6a51cf700` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-04.md` | 12523 | 1238628 | G0_INITIAL_ORIGIN | 2026-07-26 | `8643a3bcfcf7077b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-05.md` | 8097 | 2358473 | G0_INITIAL_ORIGIN | 2026-07-26 | `ac01eee18d1aedd7` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-06.md` | 18750 | 2453666 | G0_INITIAL_ORIGIN | 2026-07-26 | `50240bbbd644ee3f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-07.md` | 9288 | 2252028 | G0_INITIAL_ORIGIN | 2026-07-26 | `018caac4d8771fea` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-08.md` | 8129 | 1596818 | G0_INITIAL_ORIGIN | 2026-07-26 | `ccfd646354beac2c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-09.md` | 8575 | 1744419 | G0_INITIAL_ORIGIN | 2026-07-26 | `a89dd1de8c2469fb` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-10.md` | 7640 | 1485521 | G0_INITIAL_ORIGIN | 2026-07-26 | `836088d27bc5e5f1` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-11.md` | 8318 | 2993440 | G0_INITIAL_ORIGIN | 2026-07-27 | `3dbf55f634213c89` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-12.md` | 6414 | 1008006 | G0_INITIAL_ORIGIN | 2026-07-25 | `597c26f3943c0a5f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-13.md` | 6842 | 1517860 | G0_INITIAL_ORIGIN | 2026-07-25 | `bdbb56b8ac62bb58` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-14.md` | 6819 | 1001585 | G0_INITIAL_ORIGIN | 2026-07-25 | `b7410c19b7748ddd` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-15.md` | 7288 | 1601695 | G0_INITIAL_ORIGIN | 2026-07-25 | `7c69cfcf94de13ac` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-16.md` | 8563 | 1672195 | G0_INITIAL_ORIGIN | 2026-07-25 | `c1fc00918ceaaf93` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-17.md` | 12583 | 1986020 | G0_INITIAL_ORIGIN | 2026-07-25 | `fe1eb6c65134b70d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-18.md` | 3804 | 2237807 | G0_INITIAL_ORIGIN | 2026-07-25 | `fb162bca9d42e347` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-19.md` | 10482 | 2094817 | G0_INITIAL_ORIGIN | 2026-07-25 | `bc70602a52e482fa` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-20.md` | 9449 | 1719079 | G0_INITIAL_ORIGIN | 2026-07-27 | `9ca8a633dc85d803` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-21.md` | 8888 | 2495182 | G0_INITIAL_ORIGIN | 2026-07-27 | `da5470e6b2bf0d8e` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-22.md` | 7235 | 1824079 | G0_INITIAL_ORIGIN | 2026-07-27 | `00e1a2ef2b72042d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-23.md` | 9028 | 1541617 | G0_INITIAL_ORIGIN | 2026-07-27 | `d2b650e789d13e6c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-24.md` | 13380 | 1150514 | G0_INITIAL_ORIGIN | 2026-07-27 | `f36aa02b4844383c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-25.md` | 5340 | 1974103 | G0_INITIAL_ORIGIN | 2026-07-27 | `ea6abd0a12bbb6ad` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-26.md` | 7985 | 1827160 | G0_INITIAL_ORIGIN | 2026-07-27 | `3955892a430e2a09` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-27.md` | 30827 | 2643563 | G0_INITIAL_ORIGIN | 2026-07-27 | `a5239bc362ea6c3d` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-28.md` | 7038 | 1692352 | G0_INITIAL_ORIGIN | 2026-07-25 | `dd9dd3e5dbff83c7` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-29.md` | 5485 | 2045901 | G0_INITIAL_ORIGIN | 2026-07-25 | `a365882dabcf087c` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-30.md` | 6055 | 1404090 | G0_INITIAL_ORIGIN | 2026-07-25 | `ec76614acc3846d8` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-31.md` | 9917 | 1242597 | G0_INITIAL_ORIGIN | 2026-07-25 | `7f19ee004dab6544` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-32.md` | 4990 | 1385010 | G0_INITIAL_ORIGIN | 2026-07-25 | `a3de1f6ea5815efd` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-33.md` | 4616 | 1524629 | G0_INITIAL_ORIGIN | 2026-07-25 | `d30aee2deafa848b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-34.md` | 18323 | 2014589 | G0_INITIAL_ORIGIN | 2026-07-25 | `0b2db43359f56d9b` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-35.md` | 5042 | 1256311 | G0_INITIAL_ORIGIN | 2026-07-25 | `6500853e1273c15a` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-36.md` | 4554 | 1669976 | G0_INITIAL_ORIGIN | 2026-07-25 | `ca696bba0b3e91a8` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-37.md` | 7328 | 959431 | G0_INITIAL_ORIGIN | 2026-07-25 | `30f669626a902f8f` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-38.md` | 4703 | 1520273 | G0_INITIAL_ORIGIN | 2026-07-25 | `9d1379139d8725de` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-39.md` | 5390 | 1571716 | G0_INITIAL_ORIGIN | 2026-07-25 | `3c57167813aee005` |
| R1_SQS_THC | `【1】SQS-THC/【4】TW-ICT專業技術文檔包/TW-ICT專業技術文檔包_vol-40.md` | 2949 | 1267084 | G0_INITIAL_ORIGIN | 2026-07-25 | `943b7ca9a7a4ad40` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/SQS-THC_藍圖_2026-08-01_r2.md` | 1838 | 143767 | G0_INITIAL_ORIGIN | 2026-08-01 | `52ca153d113673a2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-1_HC-Spartoi-AgentOS 環繞 TW-ICT FSDT-Stack Kernel 之重構、升級與延伸工程鑑定報告.md` | 679 | 23642 | G0_INITIAL_ORIGIN | 2026-06-07 | `076fcbf4e856f798` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-2_TW-ICT FSDT-Stack＋Spartoi：多智能體約束與循環工程金融 SPEC 擴充棧鑑定報告.md` | 717 | 21502 | G0_INITIAL_ORIGIN | 2026-07-01 | `629c2e6c8e7102ef` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-3_可攜式金融智能體工程擴充棧.md` | 539 | 12878 | G0_INITIAL_ORIGIN | 2026-08-01 | `c223934bd0023094` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-4_Spartoi 產品架構與命名重新鑑定報告.md` | 696 | 20177 | G0_INITIAL_ORIGIN | 2026-07-15 | `1439c6073dce4c61` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【1】SQS-THC/討論&設計原意/SQS-THC_討論-5_內部簡稱：SQS-THC.md` | 237 | 5717 | G0_INITIAL_ORIGIN | 2026-08-01 | `03b6a8977cdbd232` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/AI_AGENT_SPEC_HG-KSEOS_SDLC_PRW_HLPE_to_SQS-THC_整合收斂方案_2026-08-02_r2.md` | 3356 | 202796 | G0_INITIAL_ORIGIN | 2026-08-02 | `a5c345a500bf9e17` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/AI_AGENT_SPEC → SQS-THC Agent Engineering Stack 快速落地方案.md` | 653 | 22853 | G0_INITIAL_ORIGIN | 2026-08-01 | `39b96807f15b2cfa` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/HG-KSEOS／SDLC_PRW_HLPE → SQS-THC 導入工程鑑定.md` | 684 | 22988 | G0_INITIAL_ORIGIN | 2026-08-01 | `e07ba215ac506f76` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AI_AGENT_SPEC／HG-KSEOS／SDLC_PRW_HLPE → SQS-THC/整合原意&方案討論/SQS-THC Agent Engineering 三方案整合收斂鑑定.md` | 609 | 25745 | G0_INITIAL_ORIGIN | 2026-07-15 | `d76fb8c73476b721` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/AQT_v3.0_XQXS_Taleb_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 1747 | 140844 | G0_INITIAL_ORIGIN | 2026-08-02 | `fded431a7fc8602d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes_AGENT_SPEC_HG-KSEOS_SDLC_PRW_HLPE_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 2287 | 219021 | G0_INITIAL_ORIGIN | 2026-08-02 | `17ad0c6ec9fcf1e0` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/SQS-THC_x_Hermes_x_Spartoi_v2_x_SP-TS_整合收斂方案_2026-08-02_r2.md` | 4752 | 242515 | G0_INITIAL_ORIGIN | 2026-08-02 | `bd8a844e6d9a28f2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/Hermes Agent OS → SQS-THC 分析、抽取與整合實作方案.md` | 727 | 32278 | G0_INITIAL_ORIGIN | 2026-08-01 | `29cf8d32ed2cef91` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/SP-TS-00～SP-TS-10 → SQS-THC 導入鑑定與實作方案.md` | 818 | 25746 | G0_INITIAL_ORIGIN | 2026-07-15 | `a72b6ef63ec1e363` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/SQS-THC 三方案整合收斂與 Hermes 優先策略鑑定報告.md` | 755 | 27441 | G0_INITIAL_ORIGIN | 2026-07-15 | `b96405c7c5c60b77` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Hermes／Spartoi v2.0／總系統級_SP-TS→ SQS-THC/整合原意&方案討論/Spartoi v2.0 → SQS-THC 分析、抽取與整合實作方案.md` | 1064 | 36690 | G0_INITIAL_ORIGIN | 2026-08-01 | `020eae83404ac3d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/SQS-THC_最終整合收斂藍圖_2026-08-02_r2.md` | 2836 | 190332 | G0_INITIAL_ORIGIN | 2026-08-02 | `81188c292959d8c4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/Spartoi_to_SQS-THC_整合收斂藍圖_2026-08-02_r2.md` | 3116 | 434501 | G0_INITIAL_ORIGIN | 2026-08-02 | `9826d36308c9e6a9` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/SQS-THC_XQXS_AQT_Taleb_整合收斂方案_2026-08-02_r2.md` | 1686 | 94166 | G0_INITIAL_ORIGIN | 2026-08-02 | `ed25c04fe3d5572a` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × AQT v3.0 功能抽取與開發整合方案.md` | 31 | 2460 | G0_INITIAL_ORIGIN | 2026-08-01 | `f051b15424a93300` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × XQ／XS × AQT 收斂工程鑑定.md` | 610 | 20846 | G0_INITIAL_ORIGIN | 2026-07-15 | `f5c96c6f9f497dad` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × XQ／XS 整合施工方案.md` | 533 | 22657 | G0_INITIAL_ORIGIN | 2026-08-01 | `458f482893bb3bd4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/XQXS／AQT／Taleb→ SQS-THC/整合原意&方案討論/SQS-THC × 塔勒布思想二次整合方案.md` | 601 | 20429 | G0_INITIAL_ORIGIN | 2026-08-01 | `94def01cf029e5bd` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合收斂方案交叉工程鑑定報告.md` | 591 | 25615 | G0_INITIAL_ORIGIN | 2026-08-02 | `b9157d1cafa393d1` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 三組整合方案輕治理與低磨合收斂工程鑑定報告.md` | 548 | 20810 | G0_INITIAL_ORIGIN | 2026-08-02 | `cb123dfadb4edf6d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【2】SQS-THC整合收斂/最終整合/SQS-THC 外部工具最大化復用與薄契約收斂工程鑑定報告.md` | 775 | 27373 | G0_INITIAL_ORIGIN | 2026-07-15 | `36deb3702a937860` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/HC-Spartoi-AgentOS_藍圖_r2.md` | 2459 | 131922 | G0_INITIAL_ORIGIN | 2026-07-30 | `5d3570798f736b9b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-1_《TW-ICT_FSDT-Stack vs Spartoi》金融工程架構交叉鑑定報告.md` | 1023 | 29290 | G0_INITIAL_ORIGIN | 2026-07-29 | `bdbf5185a907e329` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-2_《TW-ICT_FSDT-Stack 優先、Spartoi 後置整合》最佳開發順序鑑定報告.md` | 825 | 22294 | G0_INITIAL_ORIGIN | 2026-07-30 | `a90a460aa89872e8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-3_《HG-Spartoi AgentOS》架構與工具鏈工程鑑定報告.md` | 914 | 29279 | G0_INITIAL_ORIGIN | 2026-07-15 | `260e7a8aaf8b8c96` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-4_修正後的 HG-Spartoi 定義.md` | 280 | 7696 | G0_INITIAL_ORIGIN | 2026-07-30 | `d1ffbc21b443df22` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-5_《HG-Spartoi 是否等同金融工程版 Cursor》工程鑑定報告.md` | 864 | 22803 | G0_INITIAL_ORIGIN | 2026-07-01 | `43b40f97bcfab8dd` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【3】(舊版)HC-Spartoi/討論&設計原意/HC-Spartoi_討論-6_《Hermes Desktop＋Codex Worker＋XQ／XS 金融終端》工程鑑定報告.md` | 793 | 21209 | G0_INITIAL_ORIGIN | 2026-07-01 | `587136a2b494480d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md` | 2136 | 70590 | G0_INITIAL_ORIGIN | 2026-06-07 | `bf289c4c1897b86c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-11_AgentOS 架構基底.md` | 257 | 13017 | G0_INITIAL_ORIGIN | 2026-06-04 | `eb0527df9473e01f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-1_連動XQ全球贏家.md` | 518 | 24197 | G0_INITIAL_ORIGIN | 2026-06-02 | `baafeb0bef7ad051` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-2_AgentOS Kernel Lite.md` | 474 | 19215 | G0_INITIAL_ORIGIN | 2026-06-03 | `e120fcccbf2a6b50` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-3_現成 runtime.md` | 493 | 22271 | G0_INITIAL_ORIGIN | 2026-06-03 | `b4e7ba7a4b59b440` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-4_導入外部熱門且新的 AI 量化交易工具  agentic quant runtimes.md` | 511 | 24731 | G0_INITIAL_ORIGIN | 2026-06-03 | `6704d879599fb868` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-5_外部工具策略.md` | 409 | 19025 | G0_INITIAL_ORIGIN | 2026-06-04 | `75913108ba03b29c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-6_External Quant Data  Factor  Database Tool Tier.md` | 438 | 20306 | G0_INITIAL_ORIGIN | 2026-06-04 | `4d362c6633cdc021` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-7_台股當沖 AI 量化工具.md` | 429 | 16919 | G0_INITIAL_ORIGIN | 2026-06-04 | `eb51dc9db696ec07` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-8_TW Day-Trading ICT Cold-Start Kernel.md` | 482 | 14798 | G0_INITIAL_ORIGIN | 2026-06-04 | `51af9cf7d6e349b2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS _升級討論-9_Spartoi TW Day-Trading AgentOS Kernel.md` | 466 | 15595 | G0_INITIAL_ORIGIN | 2026-06-04 | `f939cfaebc388ac3` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【1】Spartoi-AgentOS _升級/Spartoi-AgentOS_升級討論-10_外部 AI Quant OS.md` | 290 | 14011 | G0_INITIAL_ORIGIN | 2026-06-04 | `8d9fcf1aef29cbe7` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | 60029 | G0_INITIAL_ORIGIN | 2026-03-17 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/Spartoi_SEM8_vNext_重構升級藍圖_r2.md` | 1146 | 59386 | G0_INITIAL_ORIGIN | 2026-06-02 | `b43231c48764d33f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-1.md` | 330 | 31496 | G0_INITIAL_ORIGIN | 2026-06-02 | `38c2062e5a4a8154` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-2.md` | 516 | 32707 | G0_INITIAL_ORIGIN | 2026-06-02 | `c45aba8d878be41f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-3.md` | 377 | 28989 | G0_INITIAL_ORIGIN | 2026-06-02 | `93179146a753678c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-4.md` | 334 | 23136 | G0_INITIAL_ORIGIN | 2026-06-02 | `42414f0693c2879d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-5.md` | 392 | 26660 | G0_INITIAL_ORIGIN | 2026-06-02 | `8cb267f56b5b44e4` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-6.md` | 317 | 22902 | G0_INITIAL_ORIGIN | 2026-06-02 | `faaba3563d0c26db` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【1】Spartoi-AgentOS_藍圖/開發討論/【2】TISAQ_Spartoi_升級/TISAQ_Spartoi重構升級_討論/TISAQ_Spartoi重構升級_討論-7.md` | 359 | 29660 | G0_INITIAL_ORIGIN | 2026-06-02 | `d3770d0cb607e5ac` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級&7-child-PRW_總藍圖.md` | 2121 | 115421 | G0_INITIAL_ORIGIN | 2026-06-20 | `a1664f15544708ef` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-00.md` | 1759 | 218591 | G0_INITIAL_ORIGIN | 2026-06-20 | `cf7c393ea9fb739d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-01.md` | 3087 | 436046 | G0_INITIAL_ORIGIN | 2026-06-20 | `f9c1620afea5dcb8` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-02.md` | 1483 | 174393 | G0_INITIAL_ORIGIN | 2026-06-20 | `ff15257269c9fffa` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-03.md` | 1462 | 148587 | G0_INITIAL_ORIGIN | 2026-06-20 | `3b93e448a2a6f62c` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-04.md` | 1421 | 390240 | G0_INITIAL_ORIGIN | 2026-06-20 | `fd9d9874abbd637b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-05.md` | 1470 | 196924 | G0_INITIAL_ORIGIN | 2026-06-20 | `b095b64b49b82176` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-06.md` | 1223 | 227516 | G0_INITIAL_ORIGIN | 2026-06-20 | `84d44b7ac2e9cbd2` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-07.md` | 1202 | 160369 | G0_INITIAL_ORIGIN | 2026-06-20 | `87592cae2e78909b` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-08.md` | 1427 | 312616 | G0_INITIAL_ORIGIN | 2026-06-21 | `48683ba8332d9e2f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-09.md` | 1248 | 95785 | G0_INITIAL_ORIGIN | 2026-06-20 | `47c532dca4186233` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/Spartoi_總系統級_SP-TS/Spartoi_總系統級_SP-TS-10.md` | 1205 | 381741 | G0_INITIAL_ORIGIN | 2026-06-20 | `0ad7ea12816abbb5` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_External_Agent_AgentOS_Agentic_Software_Adapter_Catalog.md` | 594 | 45014 | G0_INITIAL_ORIGIN | 2026-06-20 | `493df794e0adc94f` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_SRU_OROCHI_7ChildPRW_補強方案.md` | 2007 | 63273 | G0_INITIAL_ORIGIN | 2026-06-20 | `3b4c3c5e2d4e2a9d` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-1.md` | 355 | 24109 | G0_INITIAL_ORIGIN | 2026-06-20 | `28ebdecf4ddd5083` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-2.md` | 425 | 18456 | G0_INITIAL_ORIGIN | 2026-06-20 | `d5435b656e1114e5` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-3.md` | 248 | 16070 | G0_INITIAL_ORIGIN | 2026-06-20 | `cf60dbacb9e777b0` |
| R2_DESIGN_INTENT | `【2】設計原意/SQS-THC設計開發/【4】(舊版)Spartoi-AgentOS/【2】Spartoi-AgentOS _總系統級&7-child-PRW/討論&設計原意/Spartoi_總系統級&7-child-PRW_討論-4.md` | 320 | 18124 | G0_INITIAL_ORIGIN | 2026-06-20 | `2ce7d3c37da3c829` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/AUDIT_SQS-THC_P0-CIP-PACK_草案_v2026.08.06-draft-r1_實質草案級骨架全量審查報告_v2026.08.06-r1.md` | 588 | 61821 | G0_INITIAL_ORIGIN | 2026-08-06 | `60d9ef463d55ebba` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/AUDIT_TW-ICT_FSDT-Stack_P0-CIP-PACK_草案_v2026.08.06-draft-r1_實質草案級骨架全量審查報告_v2026.08.06-r1.md` | 860 | 45111 | G0_INITIAL_ORIGIN | 2026-08-06 | `906fe84b1fd16b08` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` | 15779 | 1417610 | G0_INITIAL_ORIGIN | 2026-08-06 | `0d7c38267632a23f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.06-r1.md` | 1205 | 111811 | G0_INITIAL_ORIGIN | 2026-08-06 | `48c46611a55f6715` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_全冊藍圖_v2026.08.06-r2.md` | 5650 | 783613 | G0_INITIAL_ORIGIN | 2026-08-06 | `3fe44302c317c872` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_專家角色職位與專精領域總表_v2026.08.06-r1.md` | 904 | 126014 | G0_INITIAL_ORIGIN | 2026-08-06 | `04a730b0aeb0961c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.06-r1.md` | 813 | 82287 | G0_INITIAL_ORIGIN | 2026-08-06 | `578464c5cee62354` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_指定整合_當基座_導入_壓製_使用的內外部工具_開源項目_方法論_工作流_架構_PROMPT_SKILLS_角色設計_v2026.08.06-r1.md` | 1186 | 162621 | G0_INITIAL_ORIGIN | 2026-08-06 | `ed4427921f36ca7d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_v2026.08.06-r1.md` | 1426 | 202131 | G0_INITIAL_ORIGIN | 2026-08-06 | `db524f8166e6a1bf` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md` | 2117 | 313032 | G0_INITIAL_ORIGIN | 2026-08-06 | `e8798008e5d12968` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md` | 842 | 73331 | G0_INITIAL_ORIGIN | 2026-08-06 | `84b8b7446a25c249` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_v2026.08.06-r1.md` | 905 | 85324 | G0_INITIAL_ORIGIN | 2026-08-06 | `a7a38badaeed8c77` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md` | 7975 | 1498614 | G0_INITIAL_ORIGIN | 2026-08-06 | `8a90e9299e34b1e7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/SQS-THC_P0-CIP-PACK_草案_v2026.08.06-draft-r2.md` | 14139 | 1134030 | G0_INITIAL_ORIGIN | 2026-08-06 | `b7d1211f9020d3c9` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.06-r1.md` | 1014 | 77990 | G0_INITIAL_ORIGIN | 2026-08-06 | `e3fa06871dcff698` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_全冊藍圖_v2026.08.06-r2.md` | 11344 | 1299355 | G0_INITIAL_ORIGIN | 2026-08-06 | `a0c261ebec82479b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_專家角色職位與專精領域總表_v2026.08.06-r1.md` | 690 | 83609 | G0_INITIAL_ORIGIN | 2026-08-06 | `0a965122bf0ba477` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_必須涵蓋的設計規劃_設計原意_用戶需求_痛點目標功能目的定位_v2026.08.06-r1.md` | 724 | 86288 | G0_INITIAL_ORIGIN | 2026-08-06 | `7997366df6d8bdf2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_指定整合_基座_導入_壓製_工具開源方法工作流架構PromptSkills角色設計_v2026.08.06-r1.md` | 630 | 90504 | G0_INITIAL_ORIGIN | 2026-08-06 | `85f0bdba421536b9` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_v2026.08.06-r1.md` | 1768 | 150337 | G0_INITIAL_ORIGIN | 2026-08-06 | `07d8207d0aa187dc` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_整合校正10問_回答_v2026.08.06-r1.md` | 2450 | 248789 | G0_INITIAL_ORIGIN | 2026-08-06 | `f35064e90c818060` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_本次設計原意的主軸_主要整合出發角度_v2026.08.06-r1.md` | 775 | 50876 | G0_INITIAL_ORIGIN | 2026-08-06 | `b90c173d5a0a6cb6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_v2026.08.06-r1.md` | 1763 | 116685 | G0_INITIAL_ORIGIN | 2026-08-06 | `5a9d8d92ffb2bf31` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_總藍圖_v2026.08.06-r2.md` | 8653 | 1035818 | G0_INITIAL_ORIGIN | 2026-08-06 | `dc95237e57a4b2c3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/P0/TW-ICT_FSDT-Stack_P0-CIP-PACK_草案_v2026.08.06-draft-r2.md` | 17377 | 1529669 | G0_INITIAL_ORIGIN | 2026-08-06 | `1dc31f1417661ab2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/SQS-THC_P0-CIP-PACK_v2026.08.06-r2.md` | 15779 | 1417610 | G0_INITIAL_ORIGIN | 2026-08-06 | `0d7c38267632a23f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/P0-CIP/TW-ICT_FSDT-Stack_P0-CIP-PACK_v2026.08.06-rFINAL-r2.md` | 12987 | 1115929 | G0_INITIAL_ORIGIN | 2026-08-06 | `cd1b90d70fc2a161` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/SQS-THC_藍圖_2026-08-01_r2.md` | 1838 | 143767 | G0_INITIAL_ORIGIN | 2026-08-01 | `52ca153d113673a2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md` | 3768 | 181368 | G0_INITIAL_ORIGIN | 2026-07-29 | `8f42c2a37919a110` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | 1137135 | G0_INITIAL_ORIGIN | 2026-07-30 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_草案_v2026.08.09-draft-r1_實質草案級骨架全量審查報告_2026-08-09_r1.md` | 969 | 74445 | G0_INITIAL_ORIGIN | 2026-08-09 | `d604af8d336e8ce4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_全冊藍圖_2026-08-09_r2.md` | 13583 | 3963795 | G0_INITIAL_ORIGIN | 2026-08-09 | `cac03502a57678e4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_實作RBWI_WP_控制工件_方案_2026-08-09_r1.md` | 1154 | 71473 | G0_INITIAL_ORIGIN | 2026-08-09 | `ef719b20756ac6bb` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_專家角色職位與專精領域總表_2026-08-09_r2.md` | 532 | 93000 | G0_INITIAL_ORIGIN | 2026-08-09 | `4fafe16dfdc5a906` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_必須實作驗收交付總規格_2026-08-09_r2.md` | 1421 | 305186 | G0_INITIAL_ORIGIN | 2026-08-09 | `9a43790eb5138fa2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_目標功能_SPEC_開源工具SKILLS安裝測試_驗收檢測交付_2026-08-09_r3.md` | 1930 | 347028 | G0_INITIAL_ORIGIN | 2026-08-09 | `d16b5f32a1715c69` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_總藍圖_2026-08-09_r2.md` | 13501 | 3595937 | G0_INITIAL_ORIGIN | 2026-08-09 | `487a183c653f467e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/P0/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_草案_v2026.08.09-draft-r2.md` | 14642 | 4622434 | G0_INITIAL_ORIGIN | 2026-08-09 | `9346bd015713304c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/AUTHORITY_LEDGER.md` | 23 | 2185 | G0_INITIAL_ORIGIN | 2026-08-09 | `7fac390ea61e1201` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/DOC_GROUP_MAP.md` | 11 | 1178 | G0_INITIAL_ORIGIN | 2026-08-08 | `c6ba1a0f8bc1f1a7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/MASTER_INDEX.md` | 57 | 4094 | G0_INITIAL_ORIGIN | 2026-08-08 | `1380b19fd01db0ca` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/README.md` | 57 | 3998 | G0_INITIAL_ORIGIN | 2026-08-09 | `a2411110ad4b39ae` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/REQUIREMENT_TRACE_MATRIX.md` | 79 | 19052 | G0_INITIAL_ORIGIN | 2026-08-08 | `a6e803433281ff9c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/SOURCE_MANIFEST.md` | 255 | 22421 | G0_INITIAL_ORIGIN | 2026-08-04 | `fc3e87a1b24364a4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/agents/AGENTS_ARCHITECTURE.md` | 33 | 2148 | G0_INITIAL_ORIGIN | 2026-08-08 | `8e2a4c0c890890bd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/ANTI_HOMOGENIZATION_REPORT.md` | 48 | 1910 | G0_INITIAL_ORIGIN | 2026-08-08 | `64eb123f0b8ca309` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/AUDIT_REAUDIT_REPORT.md` | 52 | 2894 | G0_INITIAL_ORIGIN | 2026-08-09 | `dbec1f61283f6843` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/EVIDENCE_READBACK.md` | 47 | 1821 | G0_INITIAL_ORIGIN | 2026-08-08 | `e053c411967e400e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/PATCH_R2_REACCEPTANCE_REPORT.md` | 52 | 2894 | G0_INITIAL_ORIGIN | 2026-08-09 | `dbec1f61283f6843` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/R2_VALIDATION.json` | 64 | 1379 | G0_INITIAL_ORIGIN | 2026-08-09 | `439b8fde800a3c3e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/SOURCE_LOCATOR_VALIDATION.md` | 158 | 4210 | G0_INITIAL_ORIGIN | 2026-08-08 | `9be3d368bff9a375` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/assurance/TT_CR_RISK_REGISTER.md` | 19 | 2559 | G0_INITIAL_ORIGIN | 2026-08-08 | `5cccf66e1f7f7239` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/cases/WALKING_SKELETON.md` | 20 | 2328 | G0_INITIAL_ORIGIN | 2026-08-08 | `d56fb08f7433a92a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/cases/WORKED_CASES.md` | 955 | 420745 | G0_INITIAL_ORIGIN | 2026-08-08 | `1fcfd04f6eb6cb60` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/CROSS_REFERENCE_INDEX.md` | 8 | 530 | G0_INITIAL_ORIGIN | 2026-08-08 | `7e34586b70253c29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_CHECKSUMS.sha256` | 0 | 718 | G0_INITIAL_ORIGIN | 2026-08-08 | `8fb3f7938b95b0cc` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_MANIFEST.md` | 7 | 431 | G0_INITIAL_ORIGIN | 2026-08-08 | `b872eda219df41fd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01/GROUP_README.md` | 7 | 245 | G0_INITIAL_ORIGIN | 2026-08-08 | `8fd829e691c6cf3c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G01_Authority_Product_Financial_Core.md` | 1224 | 323307 | G0_INITIAL_ORIGIN | 2026-08-09 | `a4dfee34bdae2c53` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/CROSS_REFERENCE_INDEX.md` | 8 | 533 | G0_INITIAL_ORIGIN | 2026-08-08 | `ee66209055621594` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_CHECKSUMS.sha256` | 0 | 933 | G0_INITIAL_ORIGIN | 2026-08-08 | `9af27006be8e1b81` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_MANIFEST.md` | 9 | 630 | G0_INITIAL_ORIGIN | 2026-08-08 | `1e6ea8cc8b4c384d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02/GROUP_README.md` | 7 | 245 | G0_INITIAL_ORIGIN | 2026-08-08 | `41be123efbc0994c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G02_Taiwan_Data_Research_ICT_Risk.md` | 1871 | 472916 | G0_INITIAL_ORIGIN | 2026-08-09 | `db948e7c69f10bb7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/CROSS_REFERENCE_INDEX.md` | 8 | 528 | G0_INITIAL_ORIGIN | 2026-08-08 | `7bc0959cd2e5dede` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_CHECKSUMS.sha256` | 0 | 704 | G0_INITIAL_ORIGIN | 2026-08-08 | `441b43f266aa4808` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_MANIFEST.md` | 7 | 409 | G0_INITIAL_ORIGIN | 2026-08-08 | `6c870de76badca30` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03/GROUP_README.md` | 7 | 239 | G0_INITIAL_ORIGIN | 2026-08-08 | `b58f339ad60761aa` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G03_RBWI_Execution_Agent_Harness.md` | 1252 | 336699 | G0_INITIAL_ORIGIN | 2026-08-09 | `7b9efaf9207cbfcd` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/CROSS_REFERENCE_INDEX.md` | 8 | 525 | G0_INITIAL_ORIGIN | 2026-08-08 | `9408e92e344468a0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_CHECKSUMS.sha256` | 0 | 584 | G0_INITIAL_ORIGIN | 2026-08-08 | `192267f1f0452b98` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_MANIFEST.md` | 6 | 294 | G0_INITIAL_ORIGIN | 2026-08-08 | `1273b1c925861a01` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04/GROUP_README.md` | 7 | 235 | G0_INITIAL_ORIGIN | 2026-08-08 | `df6786de362f3574` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G04_Quant_Validation_Model_Risk.md` | 440 | 88455 | G0_INITIAL_ORIGIN | 2026-08-09 | `1d9d256451e64f34` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/CROSS_REFERENCE_INDEX.md` | 8 | 526 | G0_INITIAL_ORIGIN | 2026-08-08 | `7adfe5fe4ab11d91` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_CHECKSUMS.sha256` | 0 | 581 | G0_INITIAL_ORIGIN | 2026-08-08 | `73867c32c6556ee6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_MANIFEST.md` | 6 | 292 | G0_INITIAL_ORIGIN | 2026-08-08 | `8c3b1193967a0ef7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05/GROUP_README.md` | 7 | 237 | G0_INITIAL_ORIGIN | 2026-08-08 | `1e1abb8af4948db0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G05_Assurance_Knowledge_Recovery.md` | 435 | 85029 | G0_INITIAL_ORIGIN | 2026-08-09 | `a1e01f19ccb6de9a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/CROSS_REFERENCE_INDEX.md` | 8 | 523 | G0_INITIAL_ORIGIN | 2026-08-08 | `5171b5f9e4421512` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_CHECKSUMS.sha256` | 0 | 589 | G0_INITIAL_ORIGIN | 2026-08-08 | `497a097609053d29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_MANIFEST.md` | 6 | 297 | G0_INITIAL_ORIGIN | 2026-08-08 | `ccca29caebc4dea2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06/GROUP_README.md` | 7 | 231 | G0_INITIAL_ORIGIN | 2026-08-08 | `fa888413a92c70a0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G06_Learning_Evidence_Release.md` | 464 | 105014 | G0_INITIAL_ORIGIN | 2026-08-09 | `46172deee832b42a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/CROSS_REFERENCE_INDEX.md` | 8 | 525 | G0_INITIAL_ORIGIN | 2026-08-08 | `889ee567f92e6db5` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_CHECKSUMS.sha256` | 0 | 479 | G0_INITIAL_ORIGIN | 2026-08-08 | `0b04e97aca252d24` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_MANIFEST.md` | 5 | 196 | G0_INITIAL_ORIGIN | 2026-08-08 | `2be88131501cb073` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07/GROUP_README.md` | 7 | 233 | G0_INITIAL_ORIGIN | 2026-08-08 | `81502d7bc2d9835d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/delivery_groups/G07_Tool_Provider_PRW_Windows.md` | 402 | 103866 | G0_INITIAL_ORIGIN | 2026-08-09 | `111a5a03ea9dc89f` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-00_PRODUCT_CONSTITUTION.md` | 440 | 116189 | G0_INITIAL_ORIGIN | 2026-08-09 | `b35ad18968099f3b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-01_INTENT_REQUIREMENT_FINANCIAL_CHANGE.md` | 209 | 46937 | G0_INITIAL_ORIGIN | 2026-08-09 | `fbe83a57e06af164` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-02_TW_RULES_RIGHTS_SECURITY.md` | 323 | 81337 | G0_INITIAL_ORIGIN | 2026-08-09 | `c59614e7921eb325` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-03_FINANCIAL_KERNEL_TYPED_INTERFACES.md` | 546 | 159276 | G0_INITIAL_ORIGIN | 2026-08-09 | `bb2dfc71ab89182a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-04_PIT_FIVE_CLOCKS_DATA.md` | 432 | 115116 | G0_INITIAL_ORIGIN | 2026-08-09 | `401a7f21e518b063` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-05_RESEARCH_REGIME_UNIVERSE_SCENARIO.md` | 546 | 147968 | G0_INITIAL_ORIGIN | 2026-08-09 | `d8699914a67b3eba` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-06_ICT_SMC_SETUP_DECISION_COMPILER.md` | 323 | 82935 | G0_INITIAL_ORIGIN | 2026-08-09 | `73e6e1fd77d2fcec` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-07_RISK_AUTH_SURVIVAL_TCA.md` | 204 | 44270 | G0_INITIAL_ORIGIN | 2026-08-09 | `ca1eef93d1d158c3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-08_RBWI_FAST_LOOP_HUMAN_GATE.md` | 207 | 43078 | G0_INITIAL_ORIGIN | 2026-08-09 | `7e9c53bb986f7cda` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-09_XQ_OMS_EMS_RECONCILIATION.md` | 437 | 124511 | G0_INITIAL_ORIGIN | 2026-08-09 | `6f571157516dec14` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-10_AGENTOS_HERMES_CODEX_HARNESS.md` | 578 | 168236 | G0_INITIAL_ORIGIN | 2026-08-09 | `91bde276b9e495b1` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-11_QUANT_RESEARCH_ML.md` | 209 | 43810 | G0_INITIAL_ORIGIN | 2026-08-09 | `99135739a48cad67` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-12_BACKTEST_VALIDATION_MODEL_RISK.md` | 209 | 43996 | G0_INITIAL_ORIGIN | 2026-08-09 | `25bdad0b7d090dc8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-13_SRE_INCIDENT_RECOVERY.md` | 204 | 43122 | G0_INITIAL_ORIGIN | 2026-08-09 | `c863340ddbee0650` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-14_RAG_SOURCECAPSULE_AIKD.md` | 209 | 41269 | G0_INITIAL_ORIGIN | 2026-08-09 | `7087f556810f5711` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-15_LEARNING_PROMOTION_ROLLBACK.md` | 204 | 45763 | G0_INITIAL_ORIGIN | 2026-08-09 | `3589c5195b429922` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-16_EVIDENCE_NRTV_RELEASE_CLAIM.md` | 237 | 58582 | G0_INITIAL_ORIGIN | 2026-08-09 | `13ead39b23005a4a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/docs/DOC-17_TOOL_PROVIDER_CFSES_PRW_DELIVERY.md` | 387 | 103390 | G0_INITIAL_ORIGIN | 2026-08-09 | `67129fb3c15a18ff` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HARNESS_LOOP_MULTI_AGENT.md` | 70 | 6482 | G0_INITIAL_ORIGIN | 2026-08-08 | `a1d50589ba15a169` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/harness/HITL_ACTION_TIER_MATRIX.md` | 33 | 3522 | G0_INITIAL_ORIGIN | 2026-08-09 | `c1cf3b04c8e40a29` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/CURRENT_VERSION_DRIFT_REGISTER.md` | 43 | 6627 | G0_INITIAL_ORIGIN | 2026-03-04 | `f55f6847c5548e99` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/INSTALLATION_MATRIX.md` | 159 | 9806 | G0_INITIAL_ORIGIN | 2026-08-08 | `6dc98882b74abe84` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/install/WINDOWS_EXECUTABLE_RECIPES.md` | 1 | 6893 | G0_INITIAL_ORIGIN | 2026-08-08 | `ef2d33279eb2ac42` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/provenance/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_FINAL_PACK_DOC00-DOC17_實質完整定案版正文全量審查報告_2026-08-09_r1.md` | 730 | 45423 | G0_INITIAL_ORIGIN | 2026-08-09 | `5dba3fa61f33ed79` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/rbwi/RBWI_PHASES_WAVES.md` | 51 | 8421 | G0_INITIAL_ORIGIN | 2026-08-08 | `db4b0e2a83c9ad95` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ACCEPTANCE_CARDS.md` | 48 | 11262 | G0_INITIAL_ORIGIN | 2026-08-08 | `36fb8459cf701226` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ARCH_WF_PS_REGISTRY.md` | 850 | 60448 | G0_INITIAL_ORIGIN | 2026-08-08 | `04598aa98b5ba29a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/BROWNFIELD_MIGRATION_LEDGER.md` | 17 | 3490 | G0_INITIAL_ORIGIN | 2026-08-08 | `8be95939753802d6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/CONTROL_ARTIFACT_REGISTRY.md` | 266 | 21302 | G0_INITIAL_ORIGIN | 2026-08-08 | `3cd79f34c966a1b1` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/CONTROL_REGISTRY_INDEX.md` | 19 | 3853 | G0_INITIAL_ORIGIN | 2026-08-08 | `6e600ac0bf2308d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/DELIVERABLE_LEDGER.md` | 274 | 24528 | G0_INITIAL_ORIGIN | 2026-08-08 | `41ac4bb9767a9389` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/FINANCIALIZED_CARRIER_MATRIX.md` | 25 | 4966 | G0_INITIAL_ORIGIN | 2026-08-08 | `73d04007377e95d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/LEDGER_REGISTRY.md` | 402 | 47511 | G0_INITIAL_ORIGIN | 2026-08-08 | `fc55c3ca561fecb7` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/NAMED_DONOR_PROJECTION.md` | 18 | 1268 | G0_INITIAL_ORIGIN | 2026-08-08 | `fcf1272830c5dce4` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/ROLE_REGISTRY.md` | 216 | 112748 | G0_INITIAL_ORIGIN | 2026-08-08 | `126aa7112f535b2e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/SKILL_REGISTRY.md` | 278 | 21168 | G0_INITIAL_ORIGIN | 2026-08-08 | `cee8ca3ec7842a9a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/SPEC_REGISTRY.md` | 442 | 54475 | G0_INITIAL_ORIGIN | 2026-08-08 | `0f9a48e16c16a1d8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TEST_REGISTRY.md` | 252 | 25283 | G0_INITIAL_ORIGIN | 2026-08-08 | `5dc69b39fe1ab59d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TOOL_REGISTRY.md` | 546 | 212028 | G0_INITIAL_ORIGIN | 2026-07-28 | `b852246fe2bf7f1d` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/TW_V3_REGISTRY.md` | 381 | 428717 | G0_INITIAL_ORIGIN | 2026-08-08 | `beb0f08d5dcfba83` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/WP_REGISTRY.md` | 630 | 64713 | G0_INITIAL_ORIGIN | 2026-08-08 | `074ddcd51c8793ce` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/registries/XQ_DENOMINATOR_REGISTER.md` | 3417 | 1676809 | G0_INITIAL_ORIGIN | 2026-08-08 | `4d1bdb5505610929` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/CHECKSUMS.sha256` | 0 | 9918 | G0_INITIAL_ORIGIN | 2026-08-08 | `88e0a251a543024e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/PACKAGE_MANIFEST.json` | 594 | 19762 | G0_INITIAL_ORIGIN | 2026-08-09 | `7f83c947d3b3fe7b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/PACKAGE_READBACK.md` | 16 | 1388 | G0_INITIAL_ORIGIN | 2026-08-09 | `49ffc39d3407f9f2` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_RBWI_WP_CONTROL_PACK_FINAL_r2_2026-08-09/release/RELEASE_MANIFEST.md` | 24 | 1685 | G0_INITIAL_ORIGIN | 2026-08-09 | `e64abe0340a36937` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/AUDIT_SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_草案_v2026.08.08-r1_實質草案級骨架全量審查報告_2026-08-09_r1.md` | 599 | 37420 | G0_INITIAL_ORIGIN | 2026-08-08 | `34ea67f1a710c271` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_不可降級不可壓平成小節或附錄的一級章節_r2_2026-08-08.md` | 2807 | 227915 | G0_INITIAL_ORIGIN | 2026-08-08 | `ca379dc86f219487` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_主體主軸核心角度_r2_2026-08-08.md` | 1924 | 85179 | G0_INITIAL_ORIGIN | 2026-08-08 | `5069a36a8f7c4b4e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_全冊藍圖_v2026.08.08-r2.md` | 4564 | 1012298 | G0_INITIAL_ORIGIN | 2026-08-08 | `18c5bdea50334c40` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_專家角色職位與專精領域總表_2026-08-08.md` | 605 | 98756 | G0_INITIAL_ORIGIN | 2026-08-08 | `3c6be28c85d20f5b` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_必須涵蓋的設計規劃設計原意用戶需求預期解決痛點預期目標功能表現目的定位_r2_2026-08-08.md` | 1752 | 124203 | G0_INITIAL_ORIGIN | 2026-08-08 | `d718b4fd7bcfbb05` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_指定整合當基座導入壓製使用的內外部工具開源項目方法論工作流架構PROMPT_SKILLS角色設計_r2_2026-08-08.md` | 1580 | 146686 | G0_INITIAL_ORIGIN | 2026-08-08 | `0230eaac37ca99f3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_整合校正10問_2026-08-08.md` | 1066 | 88513 | G0_INITIAL_ORIGIN | 2026-08-08 | `6fce887517eafe84` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_整合校正10問_回答_2026-08-08.md` | 1445 | 115554 | G0_INITIAL_ORIGIN | 2026-08-08 | `664af06ced15b2a3` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2_2026-08-08.md` | 1809 | 136910 | G0_INITIAL_ORIGIN | 2026-08-08 | `b7382622f67cbb75` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_總藍圖_v2026.08.08-r2.md` | 4986 | 544086 | G0_INITIAL_ORIGIN | 2026-08-08 | `9d5d11f6b2f000c0` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_草案_v2026.08.09-r2.md` | 8785 | 1257094 | G0_INITIAL_ORIGIN | 2026-08-09 | `734c4d429007cc5e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/P0/TW-ICT FSDT Stack：OpenSpec／GStack／Matt Pocock Skills「Coding SPEC → Financial SPEC」承接完整性鑑定報告.md` | 1239 | 33495 | G0_INITIAL_ORIGIN | 2026-07-29 | `cdd76bdea42c5b32` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G01_產品金融核心與執行正文.md` | 5030 | 1126406 | G0_INITIAL_ORIGIN | 2026-08-09 | `322161904817f21e` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G02_工程契約工具技術供體與施工登錄.md` | 7060 | 2231142 | G0_INITIAL_ORIGIN | 2026-08-09 | `67acf69a05830b00` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_TW-ICT_FSDT-Stack_實作前開發文檔包_v2026.08.09-r2_G03_追溯驗收移交與Readback.md` | 374 | 112525 | G0_INITIAL_ORIGIN | 2026-08-09 | `3f1d00cf5f150728` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_不可降級_不可壓平成小節或附錄的一級章節_v2026.08.08-r1.md` | 1745 | 117786 | G0_INITIAL_ORIGIN | 2026-08-08 | `6e57a07a25fde4e6` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_主體_主軸_核心_角度_v2026.08.07-r1.md` | 1281 | 46931 | G0_INITIAL_ORIGIN | 2026-08-07 | `cafa063eee4b08a8` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_專家角色職位與專精領域總表_v2026.08.07-r1.md` | 1012 | 157620 | G0_INITIAL_ORIGIN | 2026-08-07 | `b3430cd5967f1670` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_必須涵蓋的設計規劃_設計原意_用戶需求_預期解決痛點_預期目標_功能表現_目的_定位_v2026.08.07-r1.md` | 1214 | 102863 | G0_INITIAL_ORIGIN | 2026-08-07 | `4c9e93891026a71c` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_指定整合_當基座_導入_壓製_使用的內外部工具_開源項目_方法論_工作流_架構_PROMPT_SKILLS_角色設計_v2026.08.07-r1.md` | 1029 | 102030 | G0_INITIAL_ORIGIN | 2026-08-07 | `c4fdb6a8c70f0976` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/SQS-THC_實作前開發文檔包_相關要求_驗收_標準_檢測_交付_SPEC_LEDGER_DELIVER_v2026.08.07-r1.md` | 890 | 102218 | G0_INITIAL_ORIGIN | 2026-08-07 | `46591b26fbbe63db` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/HG-KSEOS_實作前開發文檔包_v2026.08.06-r2.md` | 10395 | 2311551 | G0_INITIAL_ORIGIN | 2026-08-06 | `7e287444c9911297` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/Spartoi_總系統級_SP-TS - 捷徑.lnk` | 0 | 2216 | G0_INITIAL_ORIGIN | 2026-08-07 | `9f136c8832438942` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/SQS-THC_實作前開發文檔/實作前開發資料/XQ／XS_專業技術文檔 - 捷徑.lnk` | 0 | 1498 | G0_INITIAL_ORIGIN | 2026-08-07 | `64f18372a518f34a` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/TW-ICT_FSDT-Stack實作前開發文檔 - 捷徑.lnk` | 0 | 1298 | G0_INITIAL_ORIGIN | 2026-08-08 | `17d2b9cbc3407362` |
| R2_DESIGN_INTENT | `【2】設計原意/SSOT/實作前開發文檔/實作RBWI/SQS-THC_TW-ICT_FSDT-Stack_實作RBWI_WP_控制工件_PACK_專家角色職位與專精領域總表_2026-08-09_r2.md` | 532 | 93000 | G0_INITIAL_ORIGIN | 2026-08-09 | `4fafe16dfdc5a906` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-1_ICT & SMC 台股當沖 Agent System.md` | 1939 | 42942 | G0_INITIAL_ORIGIN | 2026-08-24 | `ed64044861cccc35` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-2_Authority、RBWI Replacement 與 OpenSpec／Spec Kit／gstack／Superpowers／mattpocock-skills.md` | 1410 | 31055 | G0_INITIAL_ORIGIN | 2026-07-30 | `d4b552052087cca5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-3_TW-ICT v3.0 上位知識架構、RBWI r2 Legacy 覆蓋度與外部新技術生命週期鑑定報告.md` | 1204 | 25826 | G0_INITIAL_ORIGIN | 2026-08-24 | `05820c6b1ec9810f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-4_分析鏈全程 AI-to-AI.md` | 555 | 10032 | G0_INITIAL_ORIGIN | 2026-08-24 | `05c779f594c03a88` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_SQS-THC_TW-ICT_FSDT-Stack_ECP.md` | 1619 | 34340 | G0_INITIAL_ORIGIN | 2026-08-10 | `f32f46d746454664` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-5_五套 Fullbook 融合為 ICT-First 台股當沖執行體系暨 TW-ICT RBWI vNext 重構鑑定報告.md` | 2100 | 39628 | G0_INITIAL_ORIGIN | 2026-08-24 | `83b7d4a255554732` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_ECP_討論&原意/TW-ICT_ECP_討論-6_TW-ICT RBWI 重構升級為ECP.md` | 1259 | 24604 | G0_INITIAL_ORIGIN | 2026-08-24 | `426052081640e032` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_FSDT-Stack_藍圖_r2_2026-07-29.md` | 3768 | 181368 | G0_INITIAL_ORIGIN | 2026-07-29 | `8f42c2a37919a110` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | 1137135 | G0_INITIAL_ORIGIN | 2026-07-30 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-1_TW-ICT Financial-Spec-Driven Trading Stack 整合鑑定與落地方案.md` | 603 | 23125 | G0_INITIAL_ORIGIN | 2026-07-15 | `800622b2aed75fce` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-2_新增 P0 架構規則.md` | 463 | 12960 | G0_INITIAL_ORIGIN | 2026-07-29 | `2ec97a2b32281fd6` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-3_《TW-ICT Financial-Spec-Driven Trading Stack》全量整合鑑定報告.md` | 726 | 23835 | G0_INITIAL_ORIGIN | 2026-07-29 | `c143393d4bf8ff23` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-4_《Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0》對齊 TW-ICT v3.0 全量鑑定與升級報告.md` | 1042 | 31907 | G0_INITIAL_ORIGIN | 2026-07-15 | `7107c75c59f39832` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-5_《TW-ICT Financial-Spec-Driven Trading Stack》產品級定位、同級性與架構規模鑑定報告.md` | 861 | 24463 | G0_INITIAL_ORIGIN | 2026-07-15 | `b2e86d56cb8bea65` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-6_《TW-ICT Financial-Spec-Driven Trading Stack》工具級工程現實、核心載體與底層整合鑑定報告.md` | 974 | 28339 | G0_INITIAL_ORIGIN | 2026-07-29 | `10ecaeb9cdaa54e3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-7_薄契約主幹＋功能原子化模組＋現成工具 Adapter.md` | 401 | 12985 | G0_INITIAL_ORIGIN | 2026-07-29 | `52b5b8cefa0bca14` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【1】TW-ICT_FSDT-Stack/開發討論&設計原意/TW-ICT_FSDT-Stack_討論-8_《TW-ICT Financial-Spec-Driven Trading Stack》導入塔勒布思想與 AQT v3.0 的時機、深度及邊界鑑定報告.md` | 676 | 20171 | G0_INITIAL_ORIGIN | 2026-07-15 | `659b32f648243aa3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/Spartoi_Financial-Spec-Driven_Trading_Stack_藍圖_r2.md` | 2681 | 189097 | G0_INITIAL_ORIGIN | 2026-07-29 | `2b926b1ca92b5c75` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-10_Spartoi 最佳金融工程方案重構與 2026 量化工具選型報告.md` | 1125 | 26607 | G0_INITIAL_ORIGIN | 2026-07-15 | `2318a47a841bc95d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-11_Spartoi Trading SPEC Stack 回補與金融工程整合修正版.md` | 878 | 24548 | G0_INITIAL_ORIGIN | 2026-07-15 | `68299bdc2d22795f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-1_「Spartoi SPEC STACK」主線.md` | 743 | 24489 | G0_INITIAL_ORIGIN | 2026-07-01 | `7036f3030eab908a` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-2_Spartoi AQT Quant Assurance Pack.md` | 504 | 14109 | G0_INITIAL_ORIGIN | 2026-07-29 | `12dafa2841544a42` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-3_Spartoi STACK 前置整合必要性與最佳開發路徑評估報告.md` | 880 | 24771 | G0_INITIAL_ORIGIN | 2026-07-01 | `ee1ebeddede6f1ef` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-4_Spartoi 多層內外架構整合鑑定與修正版總體設計.md` | 932 | 28952 | G0_INITIAL_ORIGIN | 2026-07-01 | `7ee4421e4224bdf4` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-5_Spartoi-MARCA 與 Spartoi-AgentOS／7-child-PRW 架構重疊、衝突及互補性鑑定報告.md` | 938 | 23679 | G0_INITIAL_ORIGIN | 2026-06-07 | `16ed2bc979899b35` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-6_OpenSpec／GStack、Harness Engineering 與「每日微型交易軟體」模型再鑑定.md` | 1021 | 26969 | G0_INITIAL_ORIGIN | 2026-07-15 | `db39fe54f45d635b` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-7_OpenSpec／GStack 與 Qlib／RD-Agent 路徑再評估暨 Spartoi 最佳金融工程方案.md` | 925 | 22056 | G0_INITIAL_ORIGIN | 2026-07-15 | `b614b6d90ce61e0d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-8_Spartoi STACK 命名、OpenSpec／GStack 交易化移植與產業採用分析報告.md` | 878 | 24530 | G0_INITIAL_ORIGIN | 2026-07-15 | `20bdf442494bd712` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【2】(舊版)Spartoi_FSDT-Stack/開發討論&設計原意/STSS_討論-9_Spartoi 每日 RUNBOOK／WI 與 Playbook 定位修正報告.md` | 867 | 18792 | G0_INITIAL_ORIGIN | 2026-07-01 | `b1da2fdf1c2eaeb9` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | 60029 | G0_INITIAL_ORIGIN | 2026-03-17 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/SEM8／SEM³ 對 TW-ICT FSDT Stack r2／RBWI v3 r2 的再鑑定報告.md` | 750 | 19693 | G0_INITIAL_ORIGIN | 2026-07-29 | `5f71fc13107647f5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/ΣHybrid — SEM³ Gate & Fidelity Upgrade Blueprint · v1.0.0.txt` | 516 | 25139 | G0_INITIAL_ORIGIN | 2025-10-31 | `695bc3ef687bd429` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/CA-CORPUS_MC4 r4 _ WP r4_SEM8修補_重構升級藍圖筆記-5.md` | 315 | 14815 | G0_INITIAL_ORIGIN | 2026-03-21 | `8bf6363a7edbf5b2` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/DOC-0001_SEM8-ICT-TW_升級patch規格藍圖_v2026.03.18-r2.md` | 695 | 45732 | G0_INITIAL_ORIGIN | 2026-03-18 | `7b0b068d2a62229d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖.md` | 783 | 41578 | G0_INITIAL_ORIGIN | 2026-03-16 | `5f91e518eb535cb5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.1.0-r2.md` | 719 | 40720 | G0_INITIAL_ORIGIN | 2026-03-16 | `61dfccd21be36852` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.2.0-r1.md` | 847 | 58381 | G0_INITIAL_ORIGIN | 2026-03-17 | `2b3adfe3ec2d2290` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM8_藍圖.md` | 822 | 38434 | G0_INITIAL_ORIGIN | 2026-03-16 | `22cf529bb1dcee1d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM³/TriRAG_SEG 升級藍圖_v1.1.1.txt` | 385 | 18251 | G0_INITIAL_ORIGIN | 2025-10-31 | `457d2b2d3efd9d52` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/SEM³/TriRAG_語意還原度（Semantic Faithfulness）升級方案.txt` | 352 | 20654 | G0_INITIAL_ORIGIN | 2025-10-31 | `0304a49593e0b6c1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md` | 263 | 14079 | G0_INITIAL_ORIGIN | 2026-03-16 | `a8500d954ef8edfd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-2.md` | 134 | 12638 | G0_INITIAL_ORIGIN | 2026-03-16 | `dbf78a6906e2530f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-3.md` | 309 | 17564 | G0_INITIAL_ORIGIN | 2026-03-16 | `3f09fdf504b887e5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-4.md` | 240 | 12939 | G0_INITIAL_ORIGIN | 2026-03-16 | `88fc307f6c04bc03` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-5.md` | 200 | 15405 | G0_INITIAL_ORIGIN | 2026-03-16 | `8221a5d6e8232731` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-6.md` | 221 | 11896 | G0_INITIAL_ORIGIN | 2018-06-14 | `ed8ad064bf57ac0e` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-7.md` | 192 | 13709 | G0_INITIAL_ORIGIN | 2026-03-16 | `097cfbaf09849b25` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-8.md` | 151 | 18024 | G0_INITIAL_ORIGIN | 2026-03-16 | `37e7a2561b4caa4c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【1】TW-ICT_FSDT-Stack/【3】SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-9.md` | 227 | 13571 | G0_INITIAL_ORIGIN | 2026-03-16 | `a3cbb49be8788cdd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8-ICT-TW_重構升級藍圖_v1.2.1-r1.md` | 944 | 60029 | G0_INITIAL_ORIGIN | 2026-03-17 | `a374d33b8c01a46f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/SEM8／SEM³ 對 TW-ICT FSDT Stack r2／RBWI v3 r2 的再鑑定報告.md` | 750 | 19693 | G0_INITIAL_ORIGIN | 2026-07-29 | `5f71fc13107647f5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/ΣHybrid — SEM³ Gate & Fidelity Upgrade Blueprint · v1.0.0.txt` | 516 | 25139 | G0_INITIAL_ORIGIN | 2025-10-31 | `695bc3ef687bd429` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/CA-CORPUS_MC4 r4 _ WP r4_SEM8修補_重構升級藍圖筆記-5.md` | 315 | 14815 | G0_INITIAL_ORIGIN | 2026-03-21 | `8bf6363a7edbf5b2` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/DOC-0001_SEM8-ICT-TW_升級patch規格藍圖_v2026.03.18-r2.md` | 695 | 45732 | G0_INITIAL_ORIGIN | 2026-03-18 | `7b0b068d2a62229d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖.md` | 783 | 41578 | G0_INITIAL_ORIGIN | 2026-03-16 | `5f91e518eb535cb5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.1.0-r2.md` | 719 | 40720 | G0_INITIAL_ORIGIN | 2026-03-16 | `61dfccd21be36852` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8-ICT-TW_重構升級藍圖_v1.2.0-r1.md` | 847 | 58381 | G0_INITIAL_ORIGIN | 2026-03-17 | `2b3adfe3ec2d2290` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM8_藍圖.md` | 822 | 38434 | G0_INITIAL_ORIGIN | 2026-03-16 | `22cf529bb1dcee1d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM³/TriRAG_SEG 升級藍圖_v1.1.1.txt` | 385 | 18251 | G0_INITIAL_ORIGIN | 2025-10-31 | `457d2b2d3efd9d52` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/SEM³/TriRAG_語意還原度（Semantic Faithfulness）升級方案.txt` | 352 | 20654 | G0_INITIAL_ORIGIN | 2025-10-31 | `0304a49593e0b6c1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-1.md` | 263 | 14079 | G0_INITIAL_ORIGIN | 2026-03-16 | `a8500d954ef8edfd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-2.md` | 134 | 12638 | G0_INITIAL_ORIGIN | 2026-03-16 | `dbf78a6906e2530f` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-3.md` | 309 | 17564 | G0_INITIAL_ORIGIN | 2026-03-16 | `3f09fdf504b887e5` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-4.md` | 240 | 12939 | G0_INITIAL_ORIGIN | 2026-03-16 | `88fc307f6c04bc03` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-5.md` | 200 | 15405 | G0_INITIAL_ORIGIN | 2026-03-16 | `8221a5d6e8232731` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-6.md` | 221 | 11896 | G0_INITIAL_ORIGIN | 2018-06-14 | `ed8ad064bf57ac0e` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-7.md` | 192 | 13709 | G0_INITIAL_ORIGIN | 2026-03-16 | `097cfbaf09849b25` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-8.md` | 151 | 18024 | G0_INITIAL_ORIGIN | 2026-03-16 | `37e7a2561b4caa4c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/SEM8／SEM³/開發資料&原意/藍圖筆記/SEM8_藍圖筆記-9.md` | 227 | 13571 | G0_INITIAL_ORIGIN | 2026-03-16 | `a3cbb49be8788cdd` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi-AgentOS_藍圖_v2026-06-07-r2.md` | 2136 | 70590 | G0_INITIAL_ORIGIN | 2026-06-07 | `bf289c4c1897b86c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT_FSDT-Stack設計開發/【2】Spartoi/Spartoi_總系統級&7-child-PRW_總藍圖.md` | 2121 | 115421 | G0_INITIAL_ORIGIN | 2026-06-20 | `a1664f15544708ef` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/ICT台股當沖流程_0執行手冊_v1.7.0+.md` | 588 | 53597 | G0_INITIAL_ORIGIN | 2025-10-22 | `d0685fb8dec5e4e1` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/ICT股票分析總表_v1.2.1.md` | 406 | 24254 | G0_INITIAL_ORIGIN | 2025-10-16 | `6f7885357ded07d8` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/Spartoi｜P1_台股當沖隔日沖流程_執行手冊_v2.1.0.md` | 2495 | 97907 | G0_INITIAL_ORIGIN | 2025-12-28 | `81bf79e7069337c3` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/Spartoi｜台股當沖隔日沖_RUNBOOK&WI_v2.0.0.md` | 4436 | 140070 | G0_INITIAL_ORIGIN | 2026-01-12 | `c97a73686df8f10c` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/TW-ICT_RBWI_v3.0.0_r2_2026-07-30.md` | 10269 | 1137135 | G0_INITIAL_ORIGIN | 2026-07-30 | `a94b2ec00cf4ae9d` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/TW-ICT_RUNBOOK&WI_v3.0.0_重構升級藍圖_r2.md` | 3109 | 183714 | G0_INITIAL_ORIGIN | 2026-07-30 | `7409282b595ddc47` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/討論&原意/《Spartoi RUNBOOK／WI v2.0.0》週日工作流、劇本、股池與偏見對齊 TW-ICT v3.0 第二次深度鑑定報告.md` | 1179 | 31263 | G0_INITIAL_ORIGIN | 2026-07-15 | `b7ce5f1f02f94259` |
| R2_DESIGN_INTENT | `【2】設計原意/TW-ICT台股當沖隔日沖流程/藍圖&設計原意/討論&原意/《Spartoi｜台股當沖隔日沖_RUNBOOK&WI v2.0.0》對齊 TW-ICT v3.0 全量鑑定與升級報告.md` | 1042 | 31907 | G0_INITIAL_ORIGIN | 2026-07-15 | `7107c75c59f39832` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` | 3339 | 173323 | G1_MID_UPGRADE | 2026-10-07 | `9c10d92ff94c6f11` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【10】Taleb&外部整合/Taleb&外部整合_總討論.md` | 3574 | 112451 | G1_MID_UPGRADE | 2026-09-18 | `0f334bd1546ac58c` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖.md` | 2427 | 191937 | G1_MID_UPGRADE | 2026-10-07 | `e32a4dff4cc65b2d` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/MS-CEP_藍圖.md` | 1629 | 192125 | G1_MID_UPGRADE | 2026-10-10 | `2826897405546aad` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-SCOPED ENGINEERING CONVERGENCE_藍圖.md` | 1979 | 234719 | G1_MID_UPGRADE | 2026-09-18 | `38c08e4268b815bd` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` | 1726 | 676814 | G1_MID_UPGRADE | 2026-10-05 | `1feea7cbe689ffa0` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SQS-TW-GOTD_藍圖.md` | 3142 | 833591 | G1_MID_UPGRADE | 2026-10-11 | `a2c17ee7034d7ee1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWN-AQTDT × MS-CEP × SWOF_藍圖.md` | 10209 | 1359985 | G1_MID_UPGRADE | 2026-10-10 | `8b0a42a08e6cf7e1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWN-AQTDT_藍圖.md` | 2253 | 369258 | G1_MID_UPGRADE | 2026-10-08 | `0015c72839002115` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF-F_SQS-THC_升級藍圖.md` | 2589 | 217079 | G1_MID_UPGRADE | 2026-09-18 | `b5087abaa1b986fc` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS-THC_Graduated_Autonomy_MARCA_Three-Lane_Composition_藍圖.md` | 1849 | 183427 | G1_MID_UPGRADE | 2026-10-10 | `8077e72e229a80a7` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS-THC_升級整合工程藍圖.md` | 9701 | 1504290 | G0_INITIAL_ORIGIN | 2026-08-07 | `aab3802d3efd478e` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF_SQS_FDA_XQXS_外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 1420 | 129620 | G1_MID_UPGRADE | 2026-10-07 | `238fb8ce9bf18331` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【11】全項藍圖彙整/SWOF×SQS×Taleb×外部輪子_抽取整合升級藍圖_2026-10-07_r2_HIGH_RETENTION_AUDIT_PATCH.md` | 3339 | 173323 | G1_MID_UPGRADE | 2026-10-07 | `9c10d92ff94c6f11` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md` | 9701 | 1504290 | G0_INITIAL_ORIGIN | 2026-08-07 | `aab3802d3efd478e` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SQS-THC 跨藍圖整合_討論.md` | 1741 | 117849 | G1_MID_UPGRADE | 2026-09-18 | `e8b1bcf5f6544f91` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/討論/SWOF_SQS-THC_跨藍圖整合工程方案.md` | 1112 | 111568 | G1_MID_UPGRADE | 2026-10-13 | `c61130f19f18cd2c` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP/MS-CEP_總討論.md` | 5892 | 325426 | G1_MID_UPGRADE | 2026-09-18 | `c5418975f7fe65bb` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP/MS-CEP_藍圖.md` | 1629 | 192125 | G1_MID_UPGRADE | 2026-10-10 | `2826897405546aad` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/MS-CEP_藍圖.md` | 1629 | 192125 | G1_MID_UPGRADE | 2026-10-10 | `2826897405546aad` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP × SWOF_藍圖_2026-10-10_r2_FULL_REPAIR_FAIL-CLOSED.md` | 10209 | 1359985 | G1_MID_UPGRADE | 2026-10-10 | `8b0a42a08e6cf7e1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT × MS-CEP_升級總討論.md` | 2763 | 165306 | G1_MID_UPGRADE | 2026-10-10 | `0e2e3100556aa6b7` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_總討論-1.md` | 6842 | 420443 | G1_MID_UPGRADE | 2026-09-18 | `bd9d569af107c5a3` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_總討論-2.md` | 1672 | 91058 | G1_MID_UPGRADE | 2026-10-09 | `8459b16a47241e46` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT/SWN-AQTDT_藍圖.md` | 2253 | 369258 | G1_MID_UPGRADE | 2026-10-08 | `0015c72839002115` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【2】SWN-AQTDT × MS-CEP_升級/SWN-AQTDT_藍圖.md` | 2253 | 369258 | G1_MID_UPGRADE | 2026-10-08 | `0015c72839002115` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【3】SQS-TW-GOTD/SQS-TW-GOTD_總討論.md` | 3058 | 186404 | G1_MID_UPGRADE | 2026-10-10 | `e7bd60d8ce400e47` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【3】SQS-TW-GOTD/SQS-TW-GOTD_藍圖.md` | 3142 | 833591 | G1_MID_UPGRADE | 2026-10-11 | `a2c17ee7034d7ee1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition/SWOF_SQS-THC_Graduated_Autonomy_MARCA_Three-Lane_Composition_藍圖.md` | 1849 | 183427 | G1_MID_UPGRADE | 2026-10-10 | `8077e72e229a80a7` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【4】Graduated Autonomy × MARCA-Governed Three-Lane Composition/Three-Lane Composition_總討論.md` | 2051 | 121295 | G1_MID_UPGRADE | 2026-10-10 | `240b9f11a7f3fb7b` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE/SQS-SCOPED ENGINEERING CONVERGENCE_總討論.md` | 1997 | 125289 | G1_MID_UPGRADE | 2026-10-10 | `fb2e196e2716b3d9` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【5】SQS-SCOPED ENGINEERING CONVERGENCE/SQS-SCOPED ENGINEERING CONVERGENCE_藍圖.md` | 1979 | 234719 | G1_MID_UPGRADE | 2026-09-18 | `38c08e4268b815bd` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級總討論.md` | 26541 | 651257 | G0_INITIAL_ORIGIN | 2026-08-07 | `80b07ef2b5381282` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/SWOF-F_SQS-THC_升級藍圖_2026-09-18_r2.md` | 2589 | 217079 | G1_MID_UPGRADE | 2026-09-18 | `b5087abaa1b986fc` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-10_SQS × SWNDF AI量化 Data Brain／Knowledge／Memory Fabric.md` | 2235 | 51075 | G0_INITIAL_ORIGIN | 2026-08-01 | `17b6b4546f04efc2` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-11_SWNDF 作為 AI Trading Agent Federated State Fabric.md` | 2092 | 46364 | G0_INITIAL_ORIGIN | 2026-08-01 | `ca2a57fe7d9d3f83` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-12_ECP 驅動的 NEED、Capability 與 Provider 必要性.md` | 1684 | 34185 | G1_MID_UPGRADE | 2026-09-18 | `0eff790ee950bbb2` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-13_SQS-THC ECP W0–W8 × SWOF-F  SWOF GENIE 深度整合與受控演化規劃.md` | 1882 | 40842 | G1_MID_UPGRADE | 2026-09-18 | `24c536daf185ea72` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-14_SQS-THC ECP TradingDay D0–D8 × SWOF-F  SWOF GENIE 深度整合、閉環與 Controlled RSI 工程規劃.md` | 2150 | 47697 | G1_MID_UPGRADE | 2026-09-18 | `c4dd9a907915b193` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-15_SQS-THC ECP DOC-00～DOC-18 × SWOF-F  SWOF GENIE 全域深度整合與閉環演化工程規劃.md` | 2770 | 54431 | G1_MID_UPGRADE | 2026-09-18 | `da950ef535ccafcd` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-1_SQS-THC × SWOF-F 深度整合與 FAR 應用.md` | 768 | 29956 | G1_MID_UPGRADE | 2026-09-17 | `5c6bedbcf6eebddf` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-2_SQS-THC ECP 偏見、劇本、MTF、回測、績效與 Controlled RSI.md` | 2002 | 50053 | G1_MID_UPGRADE | 2026-09-18 | `3c8615be370f920a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-3_SQS-THC Trading Intelligence Domain OS 升級後實質能力、用戶體感與工程表現.md` | 953 | 27768 | G1_MID_UPGRADE | 2026-09-17 | `3c5265c146c810ff` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-4_SQS-THC Trading Intelligence Domain OS × SWOF-F 七大基礎能力深度整合補充.md` | 1647 | 38530 | G1_MID_UPGRADE | 2026-09-17 | `196f4707e9154a4b` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-5_SQS 專屬 UI  GENIE Manager SQS WorkSurface.md` | 1896 | 43573 | G0_INITIAL_ORIGIN | 2026-08-01 | `6befdbd5e1390361` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-6_SWOF-F  SWOF GENIE 內部基礎設施、Profile、OS、Stack、Factory、Domain 全量總表.md` | 1632 | 55676 | G1_MID_UPGRADE | 2026-09-06 | `8c1554fd460bc91a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-7_SQS-THC TW-ICT_FSDT-Stack 台股當沖 ECP 每週→每日完整工作流程與 SWOF 整合.md` | 1495 | 50606 | G1_MID_UPGRADE | 2026-09-18 | `e2711523c3622a66` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-8_SQS-THC ECP Schema、SPEC 編譯棧與週／日 ICT 交易方法重新鑑定.md` | 1703 | 43838 | G1_MID_UPGRADE | 2026-09-18 | `beb818fd737b5db2` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【6】SWOF-F_SQS-THC/討論&原意/討論-9_SQS 跨市場分析、Five-Book 知識整合、Method Registry 與 TQAEP.md` | 2124 | 51463 | G1_MID_UPGRADE | 2026-09-18 | `ca4d5e1bbccfc676` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_7_Primary_Kinds_總討論.md` | 1768 | 60332 | G1_MID_UPGRADE | 2026-09-18 | `1e71f0f4bafbf28a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【7】SQS-THC_7_Primary_Kinds/SQS-THC_Domain_Projection_of_SWOF_7_Primary_Kinds.md` | 1726 | 676814 | G1_MID_UPGRADE | 2026-10-05 | `1feea7cbe689ffa0` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【8】XQXS &外部整合/SWOF_SQS_FDA_XQXS_外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 1420 | 129620 | G1_MID_UPGRADE | 2026-10-07 | `238fb8ce9bf18331` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【8】XQXS &外部整合/XQXS&外部整合_總討論.md` | 3646 | 106941 | G1_MID_UPGRADE | 2026-09-18 | `0a9f988cd9dd6d02` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT&外部整合_總討論.md` | 2497 | 93280 | G1_MID_UPGRADE | 2026-09-18 | `2c9a767f12e2f96c` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【1】SQS-THC→SWOF_升級/【9】AQT&外部整合/AQT×SWOF×SQS×外部輪子_抽取整合升級藍圖_2026-10-07_r2_FULL_REPAIR.md` | 2427 | 191937 | G1_MID_UPGRADE | 2026-10-07 | `e32a4dff4cc65b2d` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_4階段版本_全域整合工程藍圖.md` | 2128 | 905355 | G2_CURRENT_LATEST | 2026-11-05 | `632ff4ec2cf6395b` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PIPD-LS-PKG_微重構升級_藍圖.md` | 2356 | 635158 | G2_CURRENT_LATEST | 2026-11-05 | `f264565f04460079` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md` | 6858 | 2625280 | G2_CURRENT_LATEST | 2026-11-15 | `d4f6fadf075e0cb5` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md` | 3086 | 1833637 | G2_CURRENT_LATEST | 2026-11-05 | `a084eb9e658f08e9` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md` | 1108 | 103060 | G2_CURRENT_LATEST | 2026-11-15 | `82507f096e1bed53` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md` | 1342 | 166704 | G2_CURRENT_LATEST | 2026-11-05 | `4f1c3c10b9a70f1f` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md` | 5558 | 367546 | G2_CURRENT_LATEST | 2026-11-05 | `ceaca79c6070b0c9` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md` | 2679 | 185562 | G2_CURRENT_LATEST | 2026-11-05 | `66e6d30228c0765a` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF-SQS-THC_微重構升級_討論.md` | 3466 | 202891 | G2_CURRENT_LATEST | 2026-11-04 | `c492599c288b30e1` |
| R3_UPGRADE_PLAN | `【3】升級規劃/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md` | 3292 | 187085 | G2_CURRENT_LATEST | 2026-11-15 | `36e478a61bd84f61` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-00_2026-07-24_r1.md` | 3905 | 224372 | G0_INITIAL_ORIGIN | 2026-07-24 | `31ec4d6f20bbab52` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-01_2026-07-24_r1.md` | 4815 | 954559 | G0_INITIAL_ORIGIN | 2026-07-24 | `556715b3736a3311` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-02_2026-07-24_r1.md` | 4556 | 788285 | G0_INITIAL_ORIGIN | 2026-07-24 | `047ad6eecc50e9c5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-03_2026-07-24_r1.md` | 4044 | 886061 | G0_INITIAL_ORIGIN | 2026-07-24 | `8539e9526f767383` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-04_2026-07-24_r1.md` | 3142 | 1011681 | G0_INITIAL_ORIGIN | 2026-07-24 | `6e48e28f59b99695` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-05_2026-07-24_r1.md` | 4027 | 467290 | G0_INITIAL_ORIGIN | 2026-07-24 | `eb1ee6e2e8b05da0` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-06_2026-07-24_r1.md` | 3317 | 792656 | G0_INITIAL_ORIGIN | 2026-07-24 | `5f8c34e2ede88a3f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-07_2026-07-24_r1.md` | 3280 | 1001112 | G0_INITIAL_ORIGIN | 2026-07-24 | `02d5b96b9694b289` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-08_2026-07-24_r1.md` | 5808 | 734069 | G0_INITIAL_ORIGIN | 2026-07-24 | `c97d5b50c1751f43` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-09_2026-07-24_r1.md` | 5403 | 1236230 | G0_INITIAL_ORIGIN | 2026-07-24 | `a2e06e40e0eab849` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-10_2026-07-24_r1.md` | 5120 | 929630 | G0_INITIAL_ORIGIN | 2026-07-24 | `358ba8dbddbe1367` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-11_2026-07-24_r1.md` | 4914 | 1218910 | G0_INITIAL_ORIGIN | 2026-07-24 | `dba89a3747a6f63a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-12_2026-07-24_r1.md` | 6646 | 888424 | G0_INITIAL_ORIGIN | 2026-07-24 | `b30de3325b55a978` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-13_2026-07-24_r1.md` | 3655 | 1268060 | G0_INITIAL_ORIGIN | 2026-07-24 | `85731b0e11b97442` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-14_2026-07-24_r1.md` | 3548 | 862479 | G0_INITIAL_ORIGIN | 2026-07-24 | `7b5e9facb0580289` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-15_2026-07-24_r1.md` | 4879 | 725615 | G0_INITIAL_ORIGIN | 2026-07-24 | `f4b08b8a3cebc3a5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-16_2026-07-24_r1.md` | 6610 | 1258499 | G0_INITIAL_ORIGIN | 2026-07-24 | `4b5c4fff92ef1fb5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-17_2026-07-24_r1.md` | 4230 | 875539 | G0_INITIAL_ORIGIN | 2026-07-24 | `fefdeb7e9bc1314d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-18_2026-07-24_r1.md` | 6032 | 1211400 | G0_INITIAL_ORIGIN | 2026-07-24 | `90ba801d7b994a16` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-19_2026-07-24_r1.md` | 5762 | 1050408 | G0_INITIAL_ORIGIN | 2026-07-24 | `bca17d8055c21cfc` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-20_2026-07-24_r1.md` | 4566 | 1099323 | G0_INITIAL_ORIGIN | 2026-07-24 | `2cad34823f508768` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-21_2026-07-24_r1.md` | 4227 | 2134658 | G0_INITIAL_ORIGIN | 2026-07-24 | `f85206dcbe34d51b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-00_r2_2026-07-29.md` | 8657 | 1439671 | G0_INITIAL_ORIGIN | 2026-07-29 | `47ba4ff4c4aacb1e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-01_r2.md` | 2130 | 167318 | G0_INITIAL_ORIGIN | 2026-07-29 | `082816dcab0a70db` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-02_2026-07-29_r2.md` | 6529 | 447907 | G0_INITIAL_ORIGIN | 2026-07-29 | `c57fb7de0cc204e3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-03_2026-07-29_r2.md` | 6641 | 320954 | G0_INITIAL_ORIGIN | 2026-07-29 | `c8734c66a6ac9e51` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-04_2026-07-29_r2.md` | 4101 | 306997 | G0_INITIAL_ORIGIN | 2026-07-29 | `75936e46be1300ac` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-05_2026-07-29_r2.md` | 8040 | 469932 | G0_INITIAL_ORIGIN | 2026-07-29 | `605bb30eefbff6d8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-06_2026-07-29_r2.md` | 3370 | 351576 | G0_INITIAL_ORIGIN | 2026-07-29 | `baf882b7eec67eb8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-07_2026-07-29_r2.md` | 3401 | 182485 | G0_INITIAL_ORIGIN | 2026-07-29 | `47f4255a32fcd5ac` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-08_2026-07-29_r2.md` | 3612 | 229624 | G0_INITIAL_ORIGIN | 2026-07-29 | `9eeee54b9e0cce20` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-09_r2_2026-07-29.md` | 7141 | 866271 | G0_INITIAL_ORIGIN | 2026-07-29 | `a17f676958619ef3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-10_2026-07-29_r2.md` | 2100 | 177946 | G0_INITIAL_ORIGIN | 2026-07-29 | `117d97254d8f4af3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-11_r2_2026-07-29.md` | 5564 | 300340 | G0_INITIAL_ORIGIN | 2026-07-29 | `b50bc1b331c16302` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-00_2026-07-26_r1.md` | 4795 | 758056 | G0_INITIAL_ORIGIN | 2026-07-26 | `36937e90335a3222` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-01_r2.md` | 5502 | 2137061 | G0_INITIAL_ORIGIN | 2026-07-26 | `a60d1033806a4192` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-02_r2.md` | 2548 | 219852 | G0_INITIAL_ORIGIN | 2026-07-26 | `1aa3b211a3635caa` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-03_r2.md` | 14001 | 2184447 | G0_INITIAL_ORIGIN | 2026-07-26 | `6ced246b91df552e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-04_r2.md` | 4702 | 267659 | G0_INITIAL_ORIGIN | 2026-07-26 | `df98f16fe488bfb3` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-05_r2.md` | 9258 | 2251056 | G0_INITIAL_ORIGIN | 2026-07-26 | `1fee92072a276099` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-06_r2.md` | 4400 | 1239244 | G0_INITIAL_ORIGIN | 2026-07-26 | `1812af1e33396547` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-07_2026-07-26_r2.md` | 3682 | 355981 | G0_INITIAL_ORIGIN | 2026-07-26 | `774dd2b09626252a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-08_r2.md` | 2108 | 124160 | G0_INITIAL_ORIGIN | 2026-07-26 | `8ecae3cdb1e58dcd` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-09_2026-07-26_r2.md` | 6420 | 1618666 | G0_INITIAL_ORIGIN | 2026-07-26 | `2b1bce01e06334cf` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-10_r2.md` | 7610 | 1484548 | G0_INITIAL_ORIGIN | 2026-07-26 | `9f086922d080071f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【3】ICT&SMC_專業技術文檔/ICT&SMC_專業技術文檔_DOC-11_2026-07-27_r1.md` | 8288 | 2992434 | G0_INITIAL_ORIGIN | 2026-07-27 | `4674186bd5ced939` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-00_r2.md` | 1421 | 90561 | G0_INITIAL_ORIGIN | 2026-07-25 | `86662c9b8fbb248d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-01_2026-07-25_r1.md` | 4946 | 915843 | G0_INITIAL_ORIGIN | 2026-07-25 | `1a1cd390d1e74460` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-02_2026-07-25_r1.md` | 6812 | 1516849 | G0_INITIAL_ORIGIN | 2026-07-25 | `8cbac40e5cb87d36` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-03_2026-07-25_r1.md` | 3298 | 529814 | G0_INITIAL_ORIGIN | 2026-07-25 | `1e447b4be051b143` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-04_2026-07-25_r1.md` | 3474 | 470135 | G0_INITIAL_ORIGIN | 2026-07-25 | `8cb93e303e49e56f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-05_2026-07-25_r1.md` | 4328 | 1209227 | G0_INITIAL_ORIGIN | 2026-07-25 | `bc6dac1242adddae` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-06_2026-07-25_r1.md` | 2913 | 390831 | G0_INITIAL_ORIGIN | 2026-07-25 | `e14031ba7975cfee` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-07_2026-07-25_r1.md` | 4547 | 607169 | G0_INITIAL_ORIGIN | 2026-07-25 | `d3c0170d8c0100f8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-08_2026-07-25_r1.md` | 3969 | 1063389 | G0_INITIAL_ORIGIN | 2026-07-25 | `6e85f1813add0ba6` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-09_2026-07-25_r1.md` | 5184 | 1130000 | G0_INITIAL_ORIGIN | 2026-07-25 | `5036cbf3ddaad97c` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-10_2026-07-25_r1.md` | 7352 | 854383 | G0_INITIAL_ORIGIN | 2026-07-25 | `8d02996479c46044` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-11_2026-07-25_r1.md` | 3774 | 2236796 | G0_INITIAL_ORIGIN | 2026-07-25 | `defcb51a39203c5f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-12_2026-07-25_r1.md` | 4132 | 590484 | G0_INITIAL_ORIGIN | 2026-07-25 | `11dd3f6e7fc1ac87` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【4】ICT_專業技術文檔_v6.0/ICT_專業技術文檔_v6.0_DOC-13_2026-07-25_r1.md` | 2316 | 226225 | G0_INITIAL_ORIGIN | 2026-07-25 | `55aa7795e184469e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-00_2026-07-27_r1.md` | 3970 | 1275800 | G0_INITIAL_ORIGIN | 2026-07-27 | `6f69241cfb21b218` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-01_2026-07-27_r1.md` | 6841 | 911332 | G0_INITIAL_ORIGIN | 2026-07-27 | `59a2fdb8415e6710` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-02_2026-07-27_r1.md` | 2561 | 806021 | G0_INITIAL_ORIGIN | 2026-07-27 | `280792eb012b46ab` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-03_2026-07-27_r1.md` | 5149 | 1718619 | G0_INITIAL_ORIGIN | 2026-07-27 | `b8005faabfcd6e8a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-04_2026-07-27_r1.md` | 3692 | 774836 | G0_INITIAL_ORIGIN | 2026-07-27 | `faff1bbf0ec81b86` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-05_2026-07-27_r1.md` | 7205 | 1823023 | G0_INITIAL_ORIGIN | 2026-07-27 | `c5d3106922b8714d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-06_2026-07-27_r1.md` | 6153 | 963206 | G0_INITIAL_ORIGIN | 2026-07-27 | `cfb81b37b08dfa38` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-07_2026-07-27_r1.md` | 2828 | 576685 | G0_INITIAL_ORIGIN | 2026-07-27 | `5801fcd0fc662710` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-08_2026-07-27_r1.md` | 10444 | 425520 | G0_INITIAL_ORIGIN | 2026-07-27 | `2a3dd6dae9ff1f09` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-09_2026-07-27_r1.md` | 2889 | 723268 | G0_INITIAL_ORIGIN | 2026-07-27 | `518da66326b67194` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-10_2026-07-27_r1.md` | 5310 | 1973047 | G0_INITIAL_ORIGIN | 2026-07-27 | `53434e3235a948bc` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-11_2026-07-27_r1.md` | 4773 | 1270060 | G0_INITIAL_ORIGIN | 2026-07-27 | `4f1b6da8af1625cf` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-12_2026-07-27_r1.md` | 3165 | 555373 | G0_INITIAL_ORIGIN | 2026-07-27 | `b481e579b7399782` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【5】台股當沖_專業技術文檔_v3.0/台股當沖_專業技術文檔_v3.0_DOC-13_2026-07-27_r1.md` | 30797 | 2642507 | G0_INITIAL_ORIGIN | 2026-07-27 | `98c4bb775c9dab43` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-00_2026-07-25_r1.md` | 3993 | 962697 | G0_INITIAL_ORIGIN | 2026-07-25 | `d116c6c8a062a4f2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-01_2026-07-25_r1.md` | 2998 | 727835 | G0_INITIAL_ORIGIN | 2026-07-25 | `a6d10b83beb4d2a7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-02_2026-07-25_r1.md` | 5455 | 2044798 | G0_INITIAL_ORIGIN | 2026-07-25 | `6cd0ee18e6209289` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-03_2026-07-25_r1.md` | 6025 | 1402987 | G0_INITIAL_ORIGIN | 2026-07-25 | `9c27096a7ea964ff` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-04_2026-07-25_r1.md` | 6271 | 694932 | G0_INITIAL_ORIGIN | 2026-07-25 | `7acc821a0180ecd2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-05_2026-07-25_r1.md` | 3599 | 545845 | G0_INITIAL_ORIGIN | 2026-07-25 | `c49e1af98d6835af` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-06_2026-07-25_r1.md` | 4960 | 1383907 | G0_INITIAL_ORIGIN | 2026-07-25 | `810a010c817b0c10` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-07_2026-07-25_r1.md` | 4586 | 1523526 | G0_INITIAL_ORIGIN | 2026-07-25 | `5add27336d62c7c7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-08_2026-07-25_r1.md` | 12242 | 1160022 | G0_INITIAL_ORIGIN | 2026-07-25 | `a311803443bcbce0` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-09_2026-07-25_r1.md` | 6034 | 852746 | G0_INITIAL_ORIGIN | 2026-07-25 | `ad68e380fd66ce95` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-10_2026-07-25_r1.md` | 5012 | 1255208 | G0_INITIAL_ORIGIN | 2026-07-25 | `5a0a03eb22b9cd5f` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-11_2026-07-25_r1.md` | 4524 | 1668873 | G0_INITIAL_ORIGIN | 2026-07-25 | `f6a89b9b17ca692b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-12_2026-07-25_r1.md` | 7298 | 958329 | G0_INITIAL_ORIGIN | 2026-07-25 | `b83d1c1fedfde192` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-13_2026-07-25_r1.md` | 4673 | 1519170 | G0_INITIAL_ORIGIN | 2026-07-25 | `8b5c71f71ce6f27b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-14_2026-07-25_r1.md` | 5360 | 1570613 | G0_INITIAL_ORIGIN | 2026-07-25 | `877f75648e53cf4d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/TW-ICT專業技術文檔/【6】市場資訊&台股趨勢_專業技術文檔_v2.0/台股市場&趨勢_專業技術文檔_v2.0_DOC-15_2026-07-25_r1.md` | 2919 | 1265981 | G0_INITIAL_ORIGIN | 2026-07-25 | `c218984c22f4ad7c` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-00_2026-07-27_r1.md` | 3841 | 358916 | G0_INITIAL_ORIGIN | 2026-07-27 | `375e261b44ef8593` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-01_2026-07-27_r1.md` | 2986 | 298846 | G0_INITIAL_ORIGIN | 2026-07-27 | `ab8b3682db8d53cc` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-02_2026-07-27_r1.md` | 1772 | 385806 | G0_INITIAL_ORIGIN | 2026-07-27 | `2f3a41dd4f717244` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-03_2026-07-27_r1.md` | 1446 | 159725 | G0_INITIAL_ORIGIN | 2026-07-27 | `68ea2b124bc51e96` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-04_2026-07-27_r1.md` | 5253 | 1459697 | G0_INITIAL_ORIGIN | 2026-07-27 | `5a0d8a9f90746ca5` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-05_2026-07-27_r1.md` | 3324 | 1198892 | G0_INITIAL_ORIGIN | 2026-07-27 | `29f3e60a18aa9b69` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-06_2026-07-27_r1.md` | 5101 | 580340 | G0_INITIAL_ORIGIN | 2026-07-27 | `4d0b664aa9b1960e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-07_2026-07-27_r1.md` | 2735 | 369290 | G0_INITIAL_ORIGIN | 2026-07-27 | `fc8848a21b97eeb2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-08_2026-07-27_r1.md` | 3289 | 413704 | G0_INITIAL_ORIGIN | 2026-07-27 | `14a6cd973c08770d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-09_2026-07-27_r1.md` | 2272 | 207579 | G0_INITIAL_ORIGIN | 2026-07-27 | `50aac0d1337e21e9` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-10_2026-07-27_r1.md` | 2463 | 212951 | G0_INITIAL_ORIGIN | 2026-07-27 | `8cb16399c91fed58` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-11_2026-07-27_r1.md` | 1921 | 250973 | G0_INITIAL_ORIGIN | 2026-07-27 | `e3e05bd1edb311b6` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-12_2026-07-27_r2.md` | 2226 | 382795 | G0_INITIAL_ORIGIN | 2026-07-27 | `94d7dfeee0caa464` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-13_2026-07-27_r1.md` | 6214 | 1572751 | G0_INITIAL_ORIGIN | 2026-07-27 | `c31009dd362b2668` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-00_2026-07-28_r2.md` | 2038 | 168300 | G0_INITIAL_ORIGIN | 2026-07-28 | `d5dff5402650ad22` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-01_2026-07-28_r2.md` | 2221 | 129884 | G0_INITIAL_ORIGIN | 2026-07-28 | `65d739d26c4bf6d1` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-02_2026-07-28_r2.md` | 2469 | 136405 | G0_INITIAL_ORIGIN | 2026-07-28 | `2b990f729a8e9a64` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-03_r2.md` | 9671 | 280477 | G0_INITIAL_ORIGIN | 2026-07-28 | `ce7cbf34672150f7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-04_2026-07-28_r2.md` | 3643 | 202426 | G0_INITIAL_ORIGIN | 2026-07-28 | `73cdb100f00c5a9d` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-05_2026-07-28_r2.md` | 1612 | 93332 | G0_INITIAL_ORIGIN | 2026-07-28 | `89224e1c978db76a` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-06_r2.md` | 1983 | 144844 | G0_INITIAL_ORIGIN | 2026-07-28 | `bd7f6fd73ced8de2` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-07_r2.md` | 2295 | 118528 | G0_INITIAL_ORIGIN | 2026-07-28 | `41c0b900ccbaa55b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-08_2026-07-28_r2.md` | 1898 | 133161 | G0_INITIAL_ORIGIN | 2026-07-28 | `c40d824245c86bc8` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-09_2026-07-28_r2.md` | 3804 | 161416 | G0_INITIAL_ORIGIN | 2026-07-28 | `275b94f0d31f969e` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-10_2026-07-28_r2.md` | 4395 | 177680 | G0_INITIAL_ORIGIN | 2026-07-28 | `ce946b96f4e28dd7` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-11_r2.md` | 3333 | 175630 | G0_INITIAL_ORIGIN | 2026-07-28 | `f7ffdb03ae2fee3b` |
| R4_PRO_TECH_DOC | `【4】專業技術文檔/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-12_2026-07-28_r2.md` | 9476 | 310350 | G0_INITIAL_ORIGIN | 2026-07-28 | `d6e30a08de779c4e` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00.md` | 5408 | 999090 | G1_MID_UPGRADE | 2026-10-21 | `40dbad69f95116b3` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01.md` | 15017 | 3932632 | G1_MID_UPGRADE | 2026-10-18 | `8b24552df8c06194` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02.md` | 13910 | 6071444 | G1_MID_UPGRADE | 2026-10-17 | `cf53c7ba47f23936` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03.md` | 6575 | 314073 | G1_MID_UPGRADE | 2026-10-18 | `1ce5ce5c75625e8b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-04.md` | 8728 | 1731833 | G1_MID_UPGRADE | 2026-10-13 | `043e11077b75ba24` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-05.md` | 4084 | 1366016 | G1_MID_UPGRADE | 2026-10-13 | `3b27ba6d5b59070b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-06.md` | 2795 | 417243 | G1_MID_UPGRADE | 2026-10-18 | `d63a97aba34762b9` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-07.md` | 7502 | 684005 | G1_MID_UPGRADE | 2026-10-13 | `eb1af9c2a925060b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-08.md` | 4053 | 673494 | G1_MID_UPGRADE | 2026-10-13 | `8e4c91b7e9169d9a` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-09.md` | 1648 | 551721 | G1_MID_UPGRADE | 2026-10-20 | `91bd81f55530b5d8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-10.md` | 9660 | 650687 | G1_MID_UPGRADE | 2026-10-20 | `32337c346b189478` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-11.md` | 6155 | 455558 | G1_MID_UPGRADE | 2026-10-20 | `e4861e939703f899` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-12.md` | 5015 | 1158205 | G1_MID_UPGRADE | 2026-10-20 | `c5ee1727df69a173` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-13.md` | 5863 | 1021919 | G1_MID_UPGRADE | 2026-10-13 | `5c865243809c3641` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14.md` | 4489 | 353895 | G1_MID_UPGRADE | 2026-10-19 | `8d23830e3341b8c1` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-15.md` | 5121 | 1967852 | G1_MID_UPGRADE | 2026-10-18 | `f0aa7eda95db1512` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16.md` | 13217 | 897682 | G1_MID_UPGRADE | 2026-10-19 | `1ee6352c8e03bdc4` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17.md` | 7354 | 2406990 | G0_INITIAL_ORIGIN | 2026-08-07 | `08800e556dd0e90a` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-18.md` | 2668 | 392632 | G1_MID_UPGRADE | 2026-10-18 | `b81327e5a1880b88` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-19.md` | 5564 | 925608 | G1_MID_UPGRADE | 2026-10-19 | `868dfbd5bdc18656` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20.md` | 48894 | 3356359 | G1_MID_UPGRADE | 2026-10-18 | `dbff497779fce751` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21.md` | 9856 | 2130404 | G1_MID_UPGRADE | 2026-10-13 | `75dd56317ead881b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22.md` | 8350 | 582197 | G1_MID_UPGRADE | 2026-10-20 | `10ab984e6f3f436b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23.md` | 4652 | 674467 | G1_MID_UPGRADE | 2026-10-20 | `5be9540226605ec6` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24.md` | 7790 | 1072620 | G1_MID_UPGRADE | 2026-10-20 | `b39177ce5e9177f3` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25.md` | 2690 | 639799 | G1_MID_UPGRADE | 2026-10-20 | `ce4629fcd012240e` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26.md` | 3857 | 706024 | G1_MID_UPGRADE | 2026-10-19 | `53409f14b426bacc` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27.md` | 2759 | 479013 | G1_MID_UPGRADE | 2026-10-20 | `d8972bcd6affdebe` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28.md` | 5688 | 954583 | G1_MID_UPGRADE | 2026-10-20 | `03c0d432a7459d24` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/DOC/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29.md` | 12393 | 1121976 | G1_MID_UPGRADE | 2026-10-07 | `58da77b9eb59cc1d` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_不可降級不可壓平成小節或附錄的一級章節_r2.md` | 4633 | 1078834 | G1_MID_UPGRADE | 2026-10-13 | `a5accbca7c713e54` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_主體主軸核心角度_完整融合整合規劃.md` | 1186 | 138822 | G1_MID_UPGRADE | 2026-10-13 | `52cbd267bf3437ea` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_專家角色職位與專精領域總表.md` | 803 | 118145 | G0_INITIAL_ORIGIN | 2026-08-07 | `bf41063fb3acbf38` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_必須涵蓋的設計規劃設計原意用戶需求痛點目標功能定位與Primary_Kinds完整分類.md` | 2428 | 810686 | G1_MID_UPGRADE | 2026-10-13 | `bfbd461115253d55` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_整合校正10問_回答.md` | 4636 | 647953 | G1_MID_UPGRADE | 2026-10-13 | `8032d76d6ce36e99` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG_相關要求驗收標準檢測交付_SPEC_LEDGER_DELIVER_r2.md` | 5216 | 2805083 | G1_MID_UPGRADE | 2026-10-13 | `f81ed77726783835` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/P0/SWOF_SQS-THC_PIPD-LS-PKG｜整合校正十問.md` | 832 | 135475 | G1_MID_UPGRADE | 2026-10-13 | `01a3f2c933fe72a8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 2166 | 340710 | G2_CURRENT_LATEST | 2026-11-21 | `db3fe55e6336a9c5` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_證據型附錄_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md` | 1908 | 595408 | G2_CURRENT_LATEST | 2026-11-21 | `eae610cee1c79cae` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SWOF_SQS-THC PIPD-LS-PKG_總藍圖.md` | 7182 | 1579164 | G1_MID_UPGRADE | 2026-10-16 | `f0eb41ae4593be8c` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SWOF_SQS-THC_PIPD-LS-PKG_全DOC藍圖.md` | 6273 | 756608 | G0_INITIAL_ORIGIN | 2026-08-07 | `3ddb214e9bc11525` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-00_藍圖+skeleton.md` | 2658 | 496349 | G0_INITIAL_ORIGIN | 2026-08-07 | `98b920063bca40ac` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-01_藍圖+skeleton.md` | 8097 | 1883651 | G1_MID_UPGRADE | 2026-10-17 | `359ac397bd15bf12` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-02_藍圖+skeleton.md` | 10162 | 3582819 | G1_MID_UPGRADE | 2026-10-13 | `13571cd43a846d45` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-03_藍圖+skeleton.md` | 5051 | 456306 | G1_MID_UPGRADE | 2026-10-17 | `77708a5e90525e19` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-04_藍圖+skeleton.md` | 4032 | 1252240 | G1_MID_UPGRADE | 2026-10-17 | `1024a0d3b8c391fc` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-05_藍圖+skeleton.md` | 2709 | 616112 | G1_MID_UPGRADE | 2026-10-13 | `bc00ee320a48a6d7` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-06_藍圖+skeleton.md` | 4430 | 1496538 | G1_MID_UPGRADE | 2026-10-17 | `7031e8402e1048da` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-07_藍圖+skeleton.md` | 3196 | 502758 | G0_INITIAL_ORIGIN | 2026-08-07 | `d9fc56ea4bcfb538` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-08_藍圖+skeleton.md` | 2515 | 439290 | G1_MID_UPGRADE | 2026-10-17 | `dc8f041dd769098b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-09_藍圖+skeleton.md` | 3607 | 625622 | G1_MID_UPGRADE | 2026-10-17 | `5009326b41c86d3c` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-10_藍圖+skeleton.md` | 3746 | 827955 | G1_MID_UPGRADE | 2026-10-17 | `73a1071ce068b28d` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-11_藍圖+skeleton.md` | 4103 | 980379 | G1_MID_UPGRADE | 2026-10-17 | `fdd91c87c1142395` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-12_藍圖+skeleton.md` | 3287 | 790304 | G1_MID_UPGRADE | 2026-10-17 | `6cab7c68395aead7` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-13_藍圖+skeleton.md` | 3560 | 422099 | G1_MID_UPGRADE | 2026-10-17 | `b3a8eee811f261ea` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-14_藍圖+skeleton.md` | 3844 | 452312 | G1_MID_UPGRADE | 2026-10-17 | `d7d9c3b8069251ca` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-15_藍圖+skeleton.md` | 2261 | 675805 | G0_INITIAL_ORIGIN | 2026-08-07 | `e1b741a0eb31961f` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-16_藍圖+skeleton.md` | 3859 | 440222 | G1_MID_UPGRADE | 2026-10-18 | `443972dfd077e067` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-17_藍圖+skeleton.md` | 3488 | 1628819 | G0_INITIAL_ORIGIN | 2026-08-07 | `e859efadd69a9fa9` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-18_藍圖+skeleton.md` | 3597 | 320707 | G0_INITIAL_ORIGIN | 2026-08-07 | `5c68037b286ec6b8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-19_藍圖+skeleton.md` | 2820 | 256051 | G1_MID_UPGRADE | 2026-10-13 | `f268c9e5ee415d2f` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-20_藍圖+skeleton.md` | 3723 | 599943 | G1_MID_UPGRADE | 2026-10-18 | `22b0292980e698cc` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-21_藍圖+skeleton.md` | 2520 | 493920 | G1_MID_UPGRADE | 2026-10-17 | `fca742f5d605c97f` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-22_藍圖+skeleton.md` | 1681 | 333924 | G1_MID_UPGRADE | 2026-10-17 | `95e4b7dcb98f6da8` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-23_藍圖+skeleton.md` | 1842 | 394595 | G1_MID_UPGRADE | 2026-10-18 | `89ccdebc0373726d` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-24_藍圖+skeleton.md` | 3671 | 636191 | G1_MID_UPGRADE | 2026-10-17 | `d7b50924a0e9e305` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-25_藍圖+skeleton.md` | 1656 | 347419 | G1_MID_UPGRADE | 2026-10-18 | `a810c5790d9cd2ed` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-26_藍圖+skeleton.md` | 2067 | 340996 | G1_MID_UPGRADE | 2026-10-18 | `153fd51dff7551fd` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-27_藍圖+skeleton.md` | 1089 | 190288 | G1_MID_UPGRADE | 2026-10-18 | `e6a569a18f0ad777` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-28_藍圖+skeleton.md` | 2060 | 553783 | G1_MID_UPGRADE | 2026-10-13 | `e11daf70126248d6` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/各DOC藍圖/SWOF_SQS-THC_PIPD-LS-PKG_DOC-29_藍圖+skeleton.md` | 10714 | 785380 | G1_MID_UPGRADE | 2026-10-18 | `c3bb68684b4d9851` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_SPEC檢測驗收.md` | 316 | 45960 | G2_CURRENT_LATEST | 2026-11-16 | `5eef3c1f7f0ba86b` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_不可降級壓平一級章節.md` | 869 | 107668 | G2_CURRENT_LATEST | 2026-11-17 | `197d9b3491f32094` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_主體_主軸_核心_角度.md` | 554 | 67481 | G2_CURRENT_LATEST | 2026-11-16 | `d9e4c20bbc7b4e39` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_專業角色總表.md` | 676 | 113279 | G2_CURRENT_LATEST | 2026-11-15 | `a01291af1c215329` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_技術選型基座.md` | 311 | 38495 | G2_CURRENT_LATEST | 2026-11-16 | `1a19ffb496a95df9` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_校正回答.md` | 958 | 99650 | G2_CURRENT_LATEST | 2026-11-16 | `9d200ed368630c34` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_校正提問.md` | 912 | 123008 | G2_CURRENT_LATEST | 2026-11-13 | `c7ebc287ec5f1935` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md` | 440 | 55568 | G2_CURRENT_LATEST | 2026-11-16 | `0a9eda25f3dd4926` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_全階段藍圖_r2.md` | 1513 | 731397 | G2_CURRENT_LATEST | 2026-11-17 | `b1d1325101b80d71` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md` | 4645 | 2068053 | G2_CURRENT_LATEST | 2026-11-17 | `afae9f500d95611a` |
| R5_LEGACY_ARCHIVE | `【5】舊版封存/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_總藍圖_r2.md` | 663 | 99212 | G2_CURRENT_LATEST | 2026-11-17 | `2901328286c2d3c0` |

<!-- /ALL_680_SOURCE_INDEX -->
