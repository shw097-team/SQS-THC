# External Tool / Integration Evidence — Phase 4（2026-12-26）

> 只作外部技術能力/版本/公開文件補充（TECH_SUPPORT / CANDIDATE），不是 license、
> SBOM/CVE、Windows compatibility、installation、runtime、Host 或 Owner qualification。
> 任何工具/方案仍須 AES TRC/SBB Fit/Gap、pin、license、probe、consumer、ProviderOFF、rollback。
> 未經這一步不得寫入我方生產/可用清單。全部 local receipts `TEST_ENV_ONLY`。

## 1. 本輪 fresh `web_search` 實際回傳

查詢（5 條）：
1. `OpenSpec official releases v2.4 GitHub Fission-AI documentation`
2. `DuckDB Parquet official documentation SQLite FTS5 WAL official`
3. `pytest Hypothesis official documentation property based testing`
4. `MLflow official tracking model registry documentation`
5. `Hermes agent v0.23.2 official release documentation NousResearch`

平台實際回傳 **3 組摘要**（5 條查詢中第 4/5 組因額度未回傳）：
- **W4-01 OpenSpec**：AI-native spec-driven framework；platform summary 提及 **v2.4.0（2026-12-11）**
  與 **latest v2.4.2（2026-12-21）** release/changelog，以及 `.agents/skills`、支援多種 coding tool 的官方 docs。
  可支持：OpenSpec 有公開官方 release 與規格增量/工具整合能力（只作 spec authoring/Delta view 候選）。
  不可支持：installed、pinned、license-cleared、Windows tested、SBL/PIPD canonical writer。
- **W4-02 DuckDB / SQLite**：DuckDB 官方 Parquet docs 支持 read/write Parquet；SQLite 官方 FTS5 docs
  支持 FTS5 full-text indexes/bm25/auxiliary functions；官方 WAL 頁說明 WAL locking/single-writer/
  checkpoint/VFS caveats。可支持：local analytics store/search 候選；不可支持 production/financial
  truth、format upgrade、Windows 實測、Rights/PIT。
- **W4-03 pytest / Hypothesis**：pytest 官方 docs（docs.pytest.org / 8.x latest / 9.x dev）支持
  fixtures、parametrisation、plugins、fixture scope/autouse、monkeypatch、tmpdir、durations、
  `pytest.raises`、warning capture；Hypothesis 官方 docs 最新頁標示 **6.179.2**，quickstart
  範例為 6.179.0，支持 property-based testing、typed strategies、`from hypothesis import given`。
  Hypothesis 的 design 未列 pytest 原生插件，但可整合。可作 test/property fixture 候選；
  **不是** independent R16/Oracle/Owner approval。

**未回傳本輪**：MLflow、Hermes v0.23.2（平台達額度）；沿用 Phase2/Phase3 baseline：
- Phase2 fresh 2026-12-25：OpenSpec / Temporal / MLflow 3 主題。
- Phase3 fresh 2026-12-26：OpenSpec v2.4.2 / DuckDB+SQLite / pytest+Hypothesis 3 主題。
- Phase2/3 R3/R5 文件紀錄之 official URL（非 fresh web）：其餘 440 registry 觸及工具/平台。

## 2. Phase 4 採用原則（與外部整合方案對應）

1. **Native-first / Reuse-before-build**：先查已有 `src`、SQS Kernel、Fabric FDA、SBL/HGK/Hermes、
   Phase3 已掃 440 registry、Python stdlib、Git/GitHub 等既有輪子；沒有 Need/FitGap 不自造。
2. **External first, self-build minimum**：能由外部 native capability 承接的（DB/search/analytics、
   schema validation、test/property、experiment tracking、CI/SBOM、OTel、spec view、Host/Agent）
   一律 `DIRECT_ADOPT_NATIVE` 或 `ADOPT_THIN_ADAPTER`；禁止另造 package manager/DB/scheduler/
   second compiler/RAG/Graph 平台。
3. **Protected core self-keep**：FSDT 金融契約/精確 schema、PIT/Rights/Rule/ClosedBar 因果、R09/R00/
   R13/R16/R18、Owner/SoD、BoR/reconcile、evidence/TQAEP/claim ceiling、HGK governance、thin
   anti-corruption ports；這些不得外包，亦不得被外部工具/AI/研究輸出覆寫。
4. **Conditional/Hold**：MLflow/Qlib ECP HARD vs DOC17 RESEARCH_ONLY (`HARD_SOURCE_FITGAP_HOLD`)；
   Temporal/Restate/Kafka/Redis/K8s/Neo4j/GraphRAG 不作單機預設，只在 measured bottleneck 與
   Owner/Need 下單獨 pilot；Hermes v0.23.1/v0.23.2 是 design pin `HOST_PENDING`；XQ/XS/FDA
   7 slots 按 exact build/sku/lease 逐槽，Live submit DENY。
5. **Evidence/claim ceiling**：source-doc listed ≠ fresh web verification ≠ installed/qualified；
   Phase4 表格必須區分 `fresh_web` / `source_doc` / `phase_baseline` / `unverified`。

## 3. 官方/主要來源清單（本輪或 Phase2/3 baseline）

- OpenSpec：https://github.com/Fission-AI/OpenSpec 、https://github.com/Fission-AI/OpenSpec/releases 、
  https://openspec.dev/changelog/ （fresh 回傳公開 release/changelog；Phase2/3亦有）
- DuckDB：https://duckdb.org/docs/stable/data/parquet/overview 、
  https://duckdb.org/docs/stable/data/parquet/tips ；SQLite：https://sqlite.org/fts5.html 、
  https://sqlite.org/wal.html
- pytest：https://docs.pytest.org/en/stable/ ；Hypothesis：https://hypothesis.readthedocs.io/en/latest/
- Phase2/3 baseline URLs：`R0_PHASE2_BASELINE/tools/external-tool-evidence.md`、
  `R0_PHASE3_BASELINE/tools/external-tool-evidence-phase3.md`（含 Temporal、MLflow、OpenSpec、
  DuckDB、SQLite、pytest、Hypothesis、GitHub Actions、XQ/XS、skfolio/MAPIE 等記載）

## 4. 不可由本檔推出

- 任何工具未被本輪安裝、未做 license/OS/Windows/CVE/SBOM/probe；不可稱 available/qualified；
- 平台搜尋結果是公開摘要，不取代官方 Repo/Release/許可原文；
- 「R3/R5 文件有列」不等於「已准入」；「我方建議採用」不等於 Owner/HGK 批准。
- **重放限制**：本檔所載 W4-01..03 為本 run session 寫入之平台搜尋摘要紀錄；在壓縮後重放環境無法再次取得原始逐次 tool payload／raw replay，因此只用於公開文件存在性補充，不作獨立第三方 audit 或再現實驗證明。
