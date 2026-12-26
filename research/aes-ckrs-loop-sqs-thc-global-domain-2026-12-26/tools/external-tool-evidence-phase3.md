# External Technology Evidence — Phase 3（fresh web search + R0 baseline）

> Search date: 2026-12-26（Asia/Taipei）。只作外部技術選型/現況補充（TECH_SUPPORT），
> 不是 runtime、license clearance、SBOM/CVE、Windows compatibility、Host qualification
> 或 Owner 採納決策。所有本地 receipts 仍為 `TEST_ENV_ONLY`、
> `host_authenticity_verified=false`。

## 1. 本次 Phase-3 `web_search` 實際結果

本次以五個查詢主題執行平台 `web_search`；平台只回傳前三個主題群組的摘要，後兩個查詢
（MLflow、Temporal）本輪未回傳內容，不列為 fresh：

| # |查詢主題|本輪平台回傳|可支持|不可支持|
|---|---|---|---|---|
| W3-01|OpenSpec AI spec-driven development official GitHub releases documentation|`WEB_SEARCH_PUBLIC_SUPPORT`：OpenSpec **v2.4.2** released **2026-12-21**（Fission-AI/OpenSpec repo/Releases）；summary 指出新增功能/bug fixes/changelog|OpenSpec 遠端最新版本與公開 release 時間|不是已安裝/已 pin/已 license 檢查；不是 SBL/PIPD canonical writer；2.4.2 較 R3/R5 引用的 v2.0/v2.4 更晚，需另案 pin 與 Fit/Gap|
| W3-02|DuckDB Parquet SQLite WAL FTS5 official documentation|`WEB_SEARCH_PUBLIC_SUPPORT`：DuckDB 官方 Parquet overview/tips、SQLite 官方 WAL、SQLite FTS5 官方文件|DuckDB/Parquet 官方文件存在、SQLite WAL/FTS5 官方能力文件|不代表本機已裝、資料格式可擅自升級、Rights/PIT 可繞過；非 canonical financial truth|
| W3-03|pytest Hypothesis property-based testing official documentation|`WEB_SEARCH_PUBLIC_SUPPORT`：pytest 官方文件、Hypothesis 官方文件|pytest/Hypothesis 官方測試框架/property-based testing 文件存在|測試綠燈不是獨立 R16/Oracle；不是 Owner approval 或 domain oracle|
| W3-04|MLflow tracking model registry official documentation|`NOT_RETURNED_THIS_RUN`（平台額度只回前3群組）|沿用 Phase2 baseline `R0_PHASE2_BASELINE/tools/external-tool-evidence.md`（Phase2 2026-12-25 fresh MLflow hit）|不可當本輪 fresh；不因 MLflow 是 R3 ECP HARD 自動安裝|
| W3-05|Temporal durable execution workflows official docs|`NOT_RETURNED_THIS_RUN`|沿用 Phase2 baseline（Temporal fresh hit）|不可當預設 scheduler/queue；單機 Windows 無 Need 不建|

查詢字串（本次）：OpenSpec AI spec-driven development official GitHub releases documentation；
DuckDB Parquet SQLite WAL FTS5 official documentation；pytest Hypothesis property-based testing
official documentation；MLflow tracking model registry official documentation；Temporal durable
execution workflows official docs。

## 2. Phase-2 baseline 證據（R0_PHASE2_BASELINE；不是本輪 fresh）

- `research/aes-ckrs-loop-sqs-thc-upgrade-2026-12-25/tools/external-tool-evidence.md`
- `.../lanes/l2-tech-selection/web-evidence.json`：
  - fresh 3 主題：OpenSpec、Temporal、MLflow（2026-12-25）
  - R3-secondary official URL：DuckDB、SQLite WAL/FTS5、Hypothesis、GitHub Actions lockfiles、
    XQ/XScript、skfolio/MAPIE；`GAP-WEB-01` 保留（R3 440 技術身份未逐項 web 查核）。

## 3. R3/R5 文件記載的外部技術/輪子（selected，非全部）

R3 440 具名技術身份（ECP_TECH43 + NOBJ24 + DCCF62 + GLOBAL_TECH257 + TOOL_R2_TECH54）
已被本 run `deliverables/external_technology_registry_440.tsv` 逐列抽取；R5 §12 17 技術區塊
與 R3 §17–21 原始表可互相對照。代表類別：

- Agent Host / Coding：Hermes v0.23.1（R5 target；v0.22.5 為較早藍圖）、Codex CLI/SDK、MCP、
  Agent Skills、OpenAI Plugin、Superpowers v7.0.2、gstack v1.99.5.0、OpenSpec v2.0/v2.4、
  GitHub Spec Kit/specify-cli、StateM。
- Schema/Test：Python、Pydantic、JSON Schema 2020-12、pytest、Hypothesis、Ruff、uv。
- Local/Data/Analytics：SQLite WAL/FTS5、DuckDB、Parquet、Apache Arrow、Polars、pandas、
  PyArrow、NumPy/SciPy、PostgreSQL、TimescaleDB、Pandera、Great Expectations。
- Experiment/Quant/Finance：MLflow、Qlib、NautilusTrader、FAR/AMSE/TrialRegistry、
  DVC/vectorbt/Skfolio/MAPIE（R3/R5 候選/條件）。
- Knowledge/RAG：SWNDF、FTS5/BM25、QMD optional、pgvector、Qdrant、Neo4j/GraphRAG、
  WeKnora、Zotero、W3C PROV（多為 OPTIONAL/EVAL/RESEARCH）。
- Workflow/Runtime：Temporal、Restate、Kafka、Redis、Docker/OCI、Kubernetes（單機非預設，
  只在有量測 Need 時互斥試點）。
- Supply/CI/SRE：GitHub Actions、CODEOWNERS、SBOM、Artifact Attestations、SLSA、Sigstore/Cosign、
  OpenSSF、OpenTelemetry、Langfuse、Arize Phoenix、Velero、gh-aw（多為 HARD source obligation
  或 OPTIONAL/EVAL，未安裝）。
- Desktop/XQ/XS：XQ/XS、Fabric FDA Router/Lease/7 slots、FHS S1–S5（未證、未實作基座）、
  SWOF Shared SW-01..08（作者候選、未證 ABI）。
- Verification tools：Cua/pywinauto/UFO²（只在 Fabric FDA 邊界內研究/BACKEND，不作新桌面主權）。

## 4. 使用裁決

1. **AES 1.0.0 全棧/全內鏈**為本研究/工程控制與證據平面；不是金融真相、不是 HGK、不是 R16/R18。
2. **外部工具只作 adapter/evidence**：任何工具仍須 AES TRC/SBB Fit/Gap、pin、license、probe、
   consumer、ProviderOFF、rollback；本文件不是接受 receipt。
3. **fresh 與 secondary 分開**：本輪 fresh 只有 W3-01..03；W3-04..05 為 Phase2 baseline；
   其他 R3/R5 來源 URL/表格為設計記錄，非本輪 web 抓取。
4. **SWOF/FHS**：不得以「外部工具」「舊 archive」「作者設計」當作已實作基座；SWOF/FHS 需求
   逐項由 AES 全棧/全內鏈或上述已查核外部工具承接（見 `replacement/sw-of-fhs-to-aes-phase3-matrix.md`）。
