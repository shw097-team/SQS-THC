# Adoption Taxonomy — Phase 4（外部能力最大化與最小自建）

## 1. 七種決策模式（互斥主標籤；次要條件另記）

| Mode | 定義 | 典型例 |
|---|---|---|
| `REUSE_EXISTING_NATIVE` | 先重用原 SQS/Fabric/SBL/HGK/Hermes/Codex/Windows 既有資產與原 Writer | 原 FSDT、Fabric FDA Router/Lease、原 R13/R16/R18、GitHub repo |
| `DIRECT_ADOPT_NATIVE` | 外部成熟 OSS/標準可直接採用 native 能力，配合 pin/license/probe/consumer | Python/Pydantic/JSON Schema、SQLite FTS5/WAL、Parquet/Arrow、pytest/Hypothesis、GitHub Actions |
| `ADOPT_THIN_ADAPTER` | 外部能力成熟但須以最薄 typed adapter/port 接我方 contract | AES/CKRS、Native Codex、OpenSpec view、DuckDB as-of adapter、OTel→EvidenceEnvelope、MCP allowlist |
| `CONDITIONAL_PILOT` | 只在具名 Need/量測瓶頸/原 Owner 核准後隔離試點；不預設安裝/不成 critical path | Hermes、MLflow/Qlib(HARD hold)、Temporal/Restate、QMD、Prometheus/Grafana、XQ/XS provider slot |
| `REFERENCE_ONLY` | 只作方法/設計/benchmark 參考，不作 requirement/admission | Superpowers/gstack/GSD、skfolio/MAPIE/PyOD/pyextremes、vectorbt/NautilusTrader、Jupyter、Langfuse |
| `DO_NOT_BUILD` | 不自建，亦不預設導入；沒有 Need 不碰 | 第二 DB/Queue/Scheduler/AgentOS/GraphDB、Kafka/Redis/K8s/Neo4j/Postgres default |
| `MUST_SELF_KEEP` | 不可外包的金融/風控/治理/證據/核心契約；只自建最小 invariant 與端口 | `src/kernel/fsdt`、R09/R00/R13/R16/R18、PIT/Rights、HGK、BoR/reconcile、ClaimCeiling |

> 一個 domain 可同時有多個模式的子元件（例 D-02：MUST_SELF_KEEP core + ADOPT_THIN_ADAPTER
> validation adapter）；不允許把「外部 library 可做 validation」偷換成「外部可當 FSDT Writer」。

## 2. 四層正交分類

1. **需求/意圖層**：Phase1–3 原始意圖/設計原意/需求/痛點/定位/目標（不可被工具清單取代）。
2. **域層**：Phase3 14 core domains D-01..D-14；17 技術區塊 Z-01..Z-17；7 PrimaryKinds 199 分母。
3. **外部方案層**：61 candidate rows A-01..A-61，含 official/source evidence 等級、native capability、
   actual integration pattern、thin self-build、boundary。
4. **自建層**：8 個 thin self-build invariants M-01..M-08（Must-Self-Keep 對應）。

## 3. 最小化判準（避免「省了自建，買回複雜」）

- **Need→NoFit→最小新件**：外部方案先證 native 能力/版本/授權/Windows/probe/consumer；
  未有原 Need 與 FitGap 不新增 service/平台/DB。
- **一域一 writer**：外部庫可計算、可視化、可追蹤，但金融 Truth/Validation/Release 權威不可移轉。
- **薄 adapter 上限**：adapter 只做 schema/normalize/permission/ProviderOFF/receipt；不得藏第二
  policy engine、第二 scheduler/queue、第二 ontology、自動 promotion。
- **刪除自建原則**：若外部 native 元件（SQLite/DuckDB/Parquet/Pydantic/JSON Schema/pytest/
  Hypothesis/GitHub Actions/AES/CKRS/OTel）已可滿足同一 invariant，禁止另造同類輪子。
- **最小不等於偷減**：PIT/Rights/R09/R00/R13/R16/R18/HITL/claim ceiling/Rollback 永不刪；
  不因「MVP 最小」降級硬不變量。

## 4. 命名空間防衝突（沿用 Phase3）

- `199/231/101/42/440/513/54/378/18/34/20/21/12/24` 不可相加。
- SW/FHS/Shared/Legacy/AgentOS 等舊名詞不因外部 adoption 重命名為新 canonical。
- `AES/CKRS` 不在 R3/R5 literal；Phase1–4 推論需 Owner CR 正式化。
- 任何外部 candidate 的「version/pin/installed/qualified」均非同一階；未經 probe/license/
  consumer/ProviderOFF 不得寫入可用清單。
