#!/usr/bin/env python3
"""Build Phase-4 external adoption decisions, minimal self-build surface and integration blueprints."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
OUT = RUN / "deliverables"
OUT.mkdir(parents=True, exist_ok=True)

DECISIONS = [
    ("REUSE_EXISTING_NATIVE", "優先重用已存在之原 SQS/Fabric/SBL/HGK/Hermes/Codex/Windows 資產與原 Writer；不新增第二控制/真相"),
    ("DIRECT_ADOPT_NATIVE", "成熟外部 OSS/標準/工具可直接採用其 native 能力，配合 pin/license/probe/consumer 後可節省自建"),
    ("ADOPT_THIN_ADAPTER", "外部能力成熟但必須以薄 adapter/typed port 接我方 domain contract；不得把外部模型當我方 canonical"),
    ("CONDITIONAL_PILOT", "只在具名 Need/量測瓶頸/原 Owner 核准後隔離試點；不預設安裝、不可成 critical path"),
    ("REFERENCE_ONLY", "只作方法/設計/規格/benchmark 參考，不可直接運行或作為 requirement/admission"),
    ("DO_NOT_BUILD", "不建議自建，也不預設導入（多為第二 DB/Queue/Scheduler/AgentOS/平台）；無 Need 不碰"),
    ("MUST_SELF_KEEP", "不可外包之金融/風控/治理/證據/核心契約；只能自建最小 invariant 與端口"),
]

# domain (D-01..D-14) adoption summary
DOMAINS = [
    ("D-01", "Product/Identity/Authority/Control Plane", "AES 1.0.0 Goal/Plan/Lane/Grant；Git/GitHub；原 SQS OwnerMap；OpenSpec 只在 view", "REUSE_EXISTING_NATIVE + ADOPT_THIN_ADAPTER", "不重造控制平面；不建第二 ProductRoot/AgentOS", "薄 OwnerMap/Parent+Delta/ClaimCeiling 對應 + CR ledger", "產品身份/權威/單一 Owner/HGK 治理不可外包"),
    ("D-02", "FSDT Financial Contract Kernel", "Pydantic/JSON Schema 2020-12 只作 schema validation；Python 3.11/stdlib；無外部可替代 FSDT", "MUST_SELF_KEEP + ADOPT_THIN_ADAPTER", "不以外部 library/框架當第二 Financial Kernel/Writer", "最小 FSDT contract objects/schema/Delta/ID bridge；外部 validation adapter", "src/kernel/fsdt 唯一金融 Writer、units/currency/clock/error/risk semantics"),
    ("D-03", "Time/PIT/FiveClocks/Market/Rights", "SQLite WAL/FTS5、DuckDB/Parquet/Arrow、TWSE/TPEx RuleSnapshot；Pandas/Polars conditional", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不自寫 storage engine/DB/big-data lakehouse；不未證升格式", "FiveClocks/PIT/RightsEpoch/ClosedBar thin adapter + RuleSnapshot/right-loading adapter + PIT fixture", "PIT/Rights/time causal order、lookahead/RIGHTS_DENY 不可外包"),
    ("D-04", "Context/Evidence/Universe/Candidate/ICT-SMC/Scenario", "ICT/SMC 來源語料 (R4) 作 method reference；TW-ICT/AQT/Taleb 参考；無直接 OSS 可取代 domain semantics", "REFERENCE_ONLY + MUST_SELF_KEEP", "不自造通用 charting/ICT 平台；不自稱 method library 為 Truth", "最小 ICT/SMC term/MethodVariant/Case/Scenario/Invalidation schema、101/42 fixture/oracle", "ICT canonical/SMC auxiliary、方法 oracle、情境/失效與 34/35 CR"),
    ("D-05", "RBWI/Finance Workflow/HITL/PhaseGraph", "AES Plan/Grant/Lease/Effect、Temporal/Restate 只條件試點；原 Journal/Incident", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不建第二 scheduler/queue/durable；不自寫 BPM engine", "最薄 WorkOrder/Phase/Stop/Resume/HITL token map；WF-01..06/18 phase fixture", "HumanApproval/R09/R00/terminal stops 與 effect admission 不可外包"),
    ("D-06", "Independent Validation/Portfolio Risk/Survival", "pytest/Hypothesis 只作 tests；Taleb/AQT 只作 method reference；R09 原判決", "MUST_SELF_KEEP + REFERENCE_ONLY", "不自造第二 Risk Governor/Validator；不用 LLM majority/平均分取代 veto", "最小 RiskAuthorization/Veto/Survival/VetoReceipt schema + NEG/fixture adapter", "Risk/ruin/unknown/irreversibility veto、R16 independent validation 不可外包"),
    ("D-07", "Decision/Execution/BoR/Reconcile", "Fabric FDA Router/Lease/7 slots、XQ/XS、原 R13/BoR；不引入外部 order router", "REUSE_EXISTING_NATIVE + CONDITIONAL_PILOT", "不自建第二券商/交易/router/GUI controller；Live 永不預設", "最薄 OrderIntent/EffectAttempt/UNKNOWN reconcile/Receipt adapter；BrokerFact fixture", "R09/R00/R13、BoR、Fill/ACK 分型、UNKNOWN reconcile 不可外包"),
    ("D-08", "Research/Backtest/Experiment/Validation/Paper-Shadow", "pytest/Hypothesis、NumPy/SciPy、MLflow/Qlib (條件 HOLD)、DVC/vectorbt/NautilusTrader/skfolio/MAPIE/PyOD/pyextremes (參考/試點)", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT + REFERENCE_ONLY", "不自寫 experiment platform/MLOps/回測引擎/模型 registry；不自造第二 Trial SSOT", "最薄 Trial/Experiment/Evaluation/OOS/TCA 接口與 canonical object adapter；研究 fixture", "OOS/cost/capacity/paper/shadow/推廣資格與獨立 validation 不可外包；MLflow/Qlib HARD 衝突保留"),
    ("D-09", "Knowledge/RAG/Memory/Replay/AIKD/NRTV", "SQLite FTS5/BM25、DuckDB/Parquet、QMD optional；pgvector/Qdrant/Neo4j/GraphRAG 僅 Need 試點；W3C PROV", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不自建第二 RAG/Graph DB/知識平台；不用 embedding/LLM 取代 truth", "最薄 SourceCapsule/provenance/anchor/Replay/NRTV adapter；CKRS exact-lexical ledger", "approved prose/Kernel/rights/revocation、citation/abstention、NRTV 不可外包"),
    ("D-10", "AgentOS/Harness/Roles/Skills/Prompts", "AES 1.0.0、Native Codex、Hermes optional UI、MCP typed SDK、SKILL/AGENTS.md views、OpenSpec view", "REUSE_EXISTING_NATIVE + ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不建第二 AgentOS/Host/Queue/Swarm 平台；不自造 Agent framework", "最薄 Role/Skill/Prompt binding + delegated WorkOrder + model/tool allowlist + failure/receipt adapter", "R00/R09/R16/R18 分權、Plan/Grant、Maker/Checker 分離不可外包"),
    ("D-11", "CFSES/Tools/Providers/Repo Delivery/Supply", "Git/GitHub/Actions、Python/Pydantic/JSON Schema/uv、pytest/Hypothesis、SBOM/SLSA/Sigstore、Dependabot", "DIRECT_ADOPT_NATIVE + ADOPT_THIN_ADAPTER", "不自造 VCS/CI/package manager/artifact registry/供應鏈平台", "最薄 CapabilityManifest/ProviderBinding/Qualification/FitGap/Exit + SBOM provenance adapter", "工具/授權/版本/Exit/consumer ACK/ProviderOFF/rollback 與 HARD requiredness 保留"),
    ("D-12", "Reporting/Operator Surface/UI", "Hermes Desktop optional、Streamlit/Lightweight Charts/Plotly conditional、XQ/XS(view)、原 12 WorkSurface/12 UX V01–V12", "CONDITIONAL_PILOT + ADOPT_THIN_ADAPTER", "不自造完整 trading terminal/Chart/華麗 dashboard/瀏覽器或桌面自動化框架", "最薄 read-only projection/cockpit/report/export adapter + 簡單 operator view", "UI/log/dashboard 只是 projection，不是金融真相或券商成交；FDA 7 slots 不可外包"),
    ("D-13", "Governance/Evidence/Claim Ceiling/Owner Checker", "AES/CKRS receipts、OpenTelemetry (HARD/conditional)、GitHub provenance、W3C PROV；原 HGK/R16/R18", "MUST_SELF_KEEP + ADOPT_THIN_ADAPTER", "不自建第二治理/發行/Claim/驗證平台；不以外部監控/CI 取代 checker", "最薄 EvidenceEnvelope/claim ceiling/CR/TT/Decision/acceptance receipt 映射", "Owner/Issuer/Checker/Publisher、HG-KSEOS、ClaimCeiling、release/RTO 決策不可外包"),
    ("D-14", "External Integration/Method Ecosystem/AES-CKRS", "AES 1.0.0/CKRS 0.7.0 control/evidence、OpenSpec/SpecKit view、MCP typed adapter、R4 methods reference、Phase3 registry", "ADOPT_THIN_ADAPTER + REFERENCE_ONLY", "不直接導入 SWOF/FHS/未證 Shared Fabric；不造第二 Blueprint Compiler/Issue/Verify平台", "最薄 AES↔FSDT/HGK/R16 適配層與採納登錄表；外部工具 TRC/FitGap/exit ledger", "金融 Writer/R09/R00/R13/R16/R18/HGK 不被 AES/CKRS/外部工具取代"),
]

# Evidence anchors per D-domain (backend columns; MD table omits evidence for width).
EVID_D = {
    "D-01": "R0_PHASE3/deliverables/capability_domains_14.tsv D-01; R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L39-L49",
    "D-02": "R0_PHASE3/deliverables/capability_domains_14.tsv D-02; R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L436-L442",
    "D-03": "R0_PHASE3/deliverables/capability_domains_14.tsv D-03; R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-03_2026-08-04_r2.md:L99-L156",
    "D-04": "R0_PHASE3/deliverables/capability_domains_14.tsv D-04; R4_PRO_TECH_DOC/TW-ICT專業技術文檔/【2】TW-ICT_v3.0_專業技術文檔/TW-ICT_專業技術文檔_v3.0_DOC-05_2026-07-29_r2.md:L55",
    "D-05": "R0_PHASE3/deliverables/capability_domains_14.tsv D-05; R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L1853-L1937",
    "D-06": "R0_PHASE3/deliverables/capability_domains_14.tsv D-06; R4_PRO_TECH_DOC/塔勒布思想_專業技術文檔/塔勒布思想_專業技術文檔_DOC-01_2026-07-28_r2.md:L94",
    "D-07": "R0_PHASE3/deliverables/capability_domains_14.tsv D-07; R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L297-L316",
    "D-08": "R0_PHASE3/deliverables/capability_domains_14.tsv D-08; R4_PRO_TECH_DOC/AQT_v3.0_專業技術文檔/AQT_v3.0_專業技術文檔_DOC-12_2026-07-24_r1.md:L549",
    "D-09": "R0_PHASE3/deliverables/capability_domains_14.tsv D-09; R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-04_2026-08-04_r2.md:L78",
    "D-10": "R0_PHASE3/deliverables/capability_domains_14.tsv D-10; R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31",
    "D-11": "R0_PHASE3/deliverables/capability_domains_14.tsv D-11; R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119",
    "D-12": "R0_PHASE3/deliverables/capability_domains_14.tsv D-12; R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L249-L271",
    "D-13": "R0_PHASE3/deliverables/capability_domains_14.tsv D-13; R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31",
    "D-14": "R0_PHASE3/deliverables/capability_domains_14.tsv D-14; replacement/sw-of-fhs-to-aes-phase3-matrix.md; tools/web-evidence-phase4.json",
}
DOMAINS = [r + (EVID_D[r[0]],) for r in DOMAINS]

# Z-01..Z-17 technical zones alignment
ZONES = [
    ("Z-01", "Native Agent Host", "AES 1.0.0 + Native Codex; Hermes v0.23.2 optional UI", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不自建 AgentOS/Profiles/Kanban/Swarm；不把 Hermes tag 當 installed"),
    ("Z-02", "Coding Executor", "Codex CLI/SDK bounded; Git worktree", "REUSE_EXISTING_NATIVE + ADOPT_THIN_ADAPTER", "不自建 code model/IDE/agent runner；無 Grant/WriteSet 不寫 repo"),
    ("Z-03", "Spec / PIPD / Blueprint", "OpenSpec v2.4.2 view (fresh); GitHub Spec Kit v1.4.3 conditional; 原 SBL/PIPD Writer 保留", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不自建第二 spec compiler/PIPD writer；view 不可 canonical"),
    ("Z-04", "Test / TDD / Skills", "pytest; Hypothesis 6.179.2 docs latest (6.179.0 quickstart); Python unittest; Ruff; Superpowers/gstack/GSD reference", "DIRECT_ADOPT_NATIVE + REFERENCE_ONLY", "不自建 test runner/property engine；Maker test ≠ R16/Oracle"),
    ("Z-05", "Language / Schema / Deps", "Python 3.11, Pydantic, JSON Schema 2020-12, uv/lockfile", "DIRECT_ADOPT_NATIVE", "不自建 schema validator/dependency resolver/package manager"),
    ("Z-06", "Local State / Search", "SQLite WAL/FTS5/BM25; filesystem; AES state.db; Hermes Kanban DB", "DIRECT_ADOPT_NATIVE + REUSE_EXISTING_NATIVE", "不自建 DB/queue/搜索引擎；不當金融真相；不建第二 canonical queue"),
    ("Z-07", "PIT Analytics / Columnar", "DuckDB, Parquet, Apache Arrow/PyArrow; Polars/pandas conditional", "ADOPT_THIN_ADAPTER + DIRECT_ADOPT_NATIVE", "不自建 SQL/OLAP/columnar engine；PIT/Rights 外層保留；不默升格式"),
    ("Z-08", "Numeric / ETL", "NumPy, SciPy, pandas, Polars, scikit-learn, TA-Lib (conditional)", "DIRECT_ADOPT_NATIVE + CONDITIONAL_PILOT", "不自建 numeric/ML libs; 輸出須符合 MethodVariant/Oracle/units"),
    ("Z-09", "Quant / Experiment / Research", "pytest/Hypothesis + MLflow/Qlib HOLD; DVC/vectorbt/NautilusTrader/skfolio/MAPIE/PyOD/pyextremes reference", "CONDITIONAL_PILOT + REFERENCE_ONLY", "不自建第二 experiment/trial platform/MLOps；不自造回測引擎；MLflow/Qlib HARD 衝突保留"),
    ("Z-10", "Knowledge / RAG / Graph / Memory", "SQLite FTS5/BM25; QMD optional; pgvector/Qdrant/Neo4j/GraphRAG deferred; W3C PROV", "ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不自建 RAG/VectorDB/GraphDB 平台；不預設 graph db；retrieval 不升 truth"),
    ("Z-11", "UX / Chart / WorkSurface", "Hermes optional UI; Streamlit/Lightweight Charts/Plotly conditional; XQ/XS view; 原 12 WorkSurface", "CONDITIONAL_PILOT + ADOPT_THIN_ADAPTER", "不自建 complete terminal/chart framework；UI 是 projection；可先 Markdown/TSV/JSON"),
    ("Z-12", "Repo / CI", "GitHub, Actions, CODEOWNERS, lockfiles, Dependabot, SBOM/Syft, Cosign/Sigstore, SLSA/OpenSSF", "DIRECT_ADOPT_NATIVE + ADOPT_THIN_ADAPTER", "不自建 CI/SCM/artifact registry；CI green≠R16/R18"),
    ("Z-13", "Agentic CI", "gh-aw read-only triage/review (reference)", "REFERENCE_ONLY", "不讓 agent merge/grant/release；不成 critical path"),
    ("Z-14", "XQ/XS Desktop / FDA", "Fabric FDA Router/Lease/Capability Matrix; XQ/XScript; pywinauto/UIA conditional; Microsoft AutoGenesis reference", "REUSE_EXISTING_NATIVE + CONDITIONAL_PILOT", "不自建第二 FDA/桌面控制器；7 slots 逐 Build/SKU/Lease；Live submit DENY"),
    ("Z-15", "Finance / Risk Core", "src/kernel/fsdt, temporal, R00/R02/R09/R13/R16/R18; TWSE/TPEx official; AQT/Taleb/ICT&SMC method refs", "MUST_SELF_KEEP + REFERENCE_ONLY", "不可外包金融 Writer/Veto/BoR/Val; 外部方法不得升 RiskAuthorization"),
    ("Z-16", "SRE / Telemetry", "原 Journal/Incident/LastGood; OpenTelemetry; Prometheus/Grafana//Langfuse/Arize Phoenix conditional", "REUSE_EXISTING_NATIVE + ADOPT_THIN_ADAPTER + CONDITIONAL_PILOT", "不自建第二 SRE/trace platform；OTel/log 不取代 Evidence/Checker；UNKNOWN 先 reconcile"),
    ("Z-17", "Supply / Scale", "SBOM/SLSA/Sigstore/OpenSSF; Docker/OCI ref; K8s/Kafka/Redis/Postgres/Temporal/Restate/Velero deferred", "DO_NOT_BUILD + CONDITIONAL_PILOT", "單機 Windows 不預設分散式平台；需量測瓶頸+Owner 才 pilot；有 fallback/exit"),
]

# Candidate external components / integration solutions
# id, domain, candidate, type, evidence_kind, decision, borrowed_native_capability_evidence_architecture,
# integration_pattern, thin_self_build_remaining, protected_boundary_negatives, source_ref
C = []
def add(*row): C.append(row)
add("A-01","D-01,D-10,D-13,D-14","AES 1.0.0 (AMBP 2026.12.23-r14)","EXISTING_CANDIDATE_CONTROL_STACK","phase_baseline+local_receipts","ADOPT_THIN_ADAPTER",
    "GoalCard/PlanRevision/LaneMatrix/HostReceipt/ExecutionGrant/Lease/EffectAttempt/TRC/acceptance/DeliveryManifest",
    "Main Native Goal -> AES GoalBinding/PlanRevision -> LaneMatrix/worktrees -> ticket/grant/verify -> acceptance/manifest; CKRS per research run",
    "最薄 AES↔FSDT/HGK/R16/R18 mapping；把 AES local receipts 保持 TEST_ENV_ONLY；把 AES 目標不變量映射到金融不變量",
    "不取代金融 Writer/R09/R00/R13/R16/R18/HGK；不把 local receipts 当 Host attestation/Owner 核准",
    "control/receipts/aes-doctor.json; R0_PHASE3/ckrs/research-report.md")
add("A-02","D-09,D-13,D-14","CKRS 0.7.0","RESEARCH_EVIDENCE_TOOLKIT","phase_baseline+local_receipts","ADOPT_THIN_ADAPTER",
    "brief/OutcomeContract/O0-O8 dynamic DAG/exact-lexical searches/evidence-verify/challenge/report-audit/manifest",
    "research run brief -> jit-init -> searches -> evidence ledger -> verification/challenge -> report-audit -> delivery manifest",
    "把 CKRS artifacts 接到 SQS 來源清冊/claim ceiling/CR；external claim 仍需 owner CR；不自稱語義真理",
    "不是金融真相/獨立 R16/R18；report coverage 不是閱讀證明；local receipts TEST_ENV_ONLY",
    "R0_PHASE3/ckrs/brief.json; R0_PHASE3/ckrs/jit-state.json")
add("A-03","D-10","Native Codex CLI/SDK","CODING_EXECUTOR","phase_baseline+source_doc","ADOPT_THIN_ADAPTER",
    "bounded plan/code/edit/test/repair in Git worktree; compact model tool use",
    "HGK/AES WorkOrder -> bounded WriteSet -> worktree -> Codex -> diff/test/raw readback -> independent checker",
    "最薄 RepoContext/WriteSet/TaskSpec/receipt adapter；AES LaneMatrix/Grant fencing",
    "模型 Provider≠executor；無授權不寫 repo；Codex 無金融/Risk/Human approval 權",
    "R0_PHASE3/deliverables/external_technology_integration.tsv#X-02")
add("A-04","D-11","Git / worktree / GitHub","VCS_COLLAB","phase_baseline+source_doc","REUSE_EXISTING_NATIVE",
    "content-addressed versioning, branching, diff, worktree isolation, PR review",
    "Git repo + worktrees + branches -> commit/push -> readback SHA-256; review via PR/CODEOWNERS",
    "最薄 policy mapping：WriteSet/HEAD/PolicyEpoch/rollback 與原金融/工程邊界",
    "Git HEAD 不是 runtime/production proof；不可自動 merge/grant/release；無權利不推外部 repo",
    "tools/external-tool-evidence-phase3.md; A-04")
add("A-05","D-11","GitHub Actions + lockfiles","CI_AUTOMATION","phase_baseline+source_doc","DIRECT_ADOPT_NATIVE",
    "workflow runner, dependency pinning, reproducible CI, artifact/SBOM supply",
    "repo workflow -> lint/test/audit -> artifacts -> independent review/checker; pin full SHA/commit",
    "最薄 CI→Evidence mapping 與 least-privilege token policy；不回寫金融真相",
    "CI green≠R16/R18/Release；不可讓 CI bot 自動 approve/merge/live",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L368-L390")
add("A-06","D-10,D-12","Hermes v0.23.2 target (v0.23.1 source lineage)","AGENT_HOST_UI","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "Desktop/Chat/Profiles/Direct/Kanban/Delegation/Swarm (native host capabilities)",
    "optional UI/manager adapter around AES/Native Codex; only after Windows Host real probe of binary/SHA/profile/first-API/stop",
    "最薄 profile/role prompt binding, host capability/ProviderOFF adapter; else fallback direct READ/DRAFT",
    "HOST_PENDING/NOT_PROBED；tag≠installed；不建第二 queue/AgentOS；不讓 Hermes 取得金融/Risk/Issuer 權",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31,L420-L451")
add("A-07","D-03,D-09,D-11","OpenSpec v2.4.2 (fresh 2026-12-26; source v2.0/v2.1.1)","SPEC_VIEW_TOOL","fresh_web_2026-12-26","ADOPT_THIN_ADAPTER",
    "AI-native spec-delta/spec authoring and tooling; `.agents/skills`; changelog/release",
    "author-side feature/spec delta authoring view -> round-trip OriginalNamespace::ID/SHA/Owner/NEG -> SBL/PIPD canonical review",
    "lossless view importer/exporter + source span/ID/Owner mapping; never second PI/PD SSOT",
    "SBL integrations/pipd 為 canonical；OpenSpec view 不可寫回 canonical；installed/license/probe 未證；v2.4.2≠R5 v2.1.1 pin",
    "tools/web-evidence-phase4.json#W4-01; tools/external-tool-evidence-phase4.md")
add("A-08","D-11","GitHub Spec Kit v1.4.3","SPEC_TOOL","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "greenfield spec templates/plan/tasks scaffolding; lightweight workflow reference",
    "small scaffolding import; only if original PIPD need/spec view gap; never canonical writer",
    "small template/section adapter + ID remap; no second requirements DB",
    "OPTIONAL_EVAL, no install; duplicate source writer forbidden; cannot replace PIPD",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-09","D-10","Superpowers v7.0.2","SKILLS_PLUGIN","source_doc+phase_baseline","REFERENCE_ONLY",
    "TDD/review workflow methods and skill implementations",
    "borrow checklist/method as CLI/skill reference; implement only SQS-appropriate subset",
    "none beyond optional skill wrappers; no runtime integration",
    "not a verifier; cannot be requirement authority; Maker test≠R16; version candidate not installed",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-10","D-10","gstack v1.102.1.0","SKILLS_PLUGIN","source_doc+phase_baseline","REFERENCE_ONLY",
    "engineering/QA reviewer checklist methods",
    "study checklists; do not embed agent runtime or default team",
    "optional reviewer checklist mapping only",
    "RESEARCH_ONLY; 23 permanent roles not adopted; no second AgentOS",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-11","D-10","GSD Core v1.22.0","TOOL_METHOD","source_doc+phase_baseline","REFERENCE_ONLY",
    "atomic task decomposition/stop/recovery workflow concepts",
    "reference only; not scheduler/queue integration",
    "none; keep native Codex/AES task control",
    "RESEARCH_ONLY; no second scheduler; no installed claim",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-12","D-10","MCP official SDK / protocol","TOOL_PROTOCOL","source_doc+phase_baseline","ADOPT_THIN_ADAPTER",
    "typed tool/resource discovery and invocation protocol; allowlisted connectors",
    "MCP server/client adapter behind AES/Authority scope -> allowlist/schema/timeouts/audit receipt",
    "最薄 allowlist/schema/timeout/receipt/permission wrapper; no broad discovery",
    "official MCP not grant; no unbounded discovery; no secrets external; ProviderOFF required; not in default hard dependency",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-13","D-10,D-14","A2A protocol","PROTOCOL","source_doc+phase_baseline","DO_NOT_BUILD",
    "cross-agent interop protocol for bounded external agent/service",
    "research only; local typed port preferred; adopt only after cross-org need/protocol security review",
    "none now",
    "DEFER_NOFIT; cloud agent cannot carry financial token/issuer authority",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-14","D-10","AGENTS.md / SKILL.md / Agent Skills format","AGENT_DOC_STANDARD","source_doc+R0_PHASE1","DIRECT_ADOPT_NATIVE",
    "portable role/skill/instruction package format and trigger/expiry semantics",
    "use standard markdown/YAML frontmatter for project instructions and skills; bind to AES WorkOrder/RoleCapsule",
    "small policy wrapper for source/expiry/permission checks",
    "skills≠independent principal; AGENTS.md cannot grant Finance/Release authority; prompt injection treated as data",
    "R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-08_2026-08-04_r2.md:L2242-L2251")
add("A-15","D-11","Python 3.11 + stdlib","RUNTIME_LANGUAGE","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "standard library (json/sqlite3/hashlib/pathlib/unittest/etc.), cross-platform runtime baseline",
    "prefer stdlib in AES/CKRS helpers and local adapters; pin interpreter by repo/env spec",
    "minimal stdlib-first adapter code; no own runtime/package mgr",
    "actual interpreter/version/license/Windows probe still needed; not proof of correctness",
    "R1_SQS_THC/【1】SQS-THC_工程開發文檔/SQS-THC_工程開發文檔_DOC-01_2026-08-04_r2.md:L61-L70")
add("A-16","D-02,D-11","Pydantic","SCHEMA_LIBRARY","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "typed data models, validation, serialization and generated JSON schema",
    "internal DTO/config validation; domain canonical types still FSDT-owned; explicit schema version",
    "thin domain schema bridges/aliases; no automatic canonical inference",
    "Pydantic model ≠ FSDT canonical contract; no self-approval of financial semantics; pin/license pending",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-17","D-02,D-11","JSON Schema 2020-12","SCHEMA_STANDARD","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "schema validation, message boundaries, docs and interoperability",
    "canonical external message/envelope schema; Pydantic/other validators implement it",
    "small registry/version/resolution policy and validator adapter",
    "schema validity≠semantic/financial truth; no uncontrolled schema drift; canonical FSDT terms stay",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-18","D-11","pytest","TEST_RUNNER","fresh_web_2026-12-26","DIRECT_ADOPT_NATIVE",
    "fixtures, parametrization, assertions, plugin/test discovery",
    "test suite for adapters/schemas/invariants; fixture-driven POS/NEG/EDGE cases",
    "thin fixture/locator/case adapter and evidence report writer",
    "pytest green≠independent R16/Oracle; not proof of financial method/risk; license/probe pending",
    "tools/web-evidence-phase4.json#W4-03")
add("A-19","D-11","Hypothesis 6.179.2 docs latest (6.179.0 quickstart)","PROPERTY_TEST_LIBRARY","fresh_web_2026-12-26","DIRECT_ADOPT_NATIVE",
    "property-based generated examples, shrinking, strategies, pytest integration",
    "round-trip/schema/invariant property tests; seed/record failed examples in evidence",
    "thin domain generator strategies + deterministic seed/oracle recording",
    "generated examples do not replace domain oracle or market data; not R16; dependency/lockfile needed",
    "tools/web-evidence-phase4.json#W4-03")
add("A-20","D-11","Ruff","LINT_FORMAT_TOOL","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "fast Python lint/format rules for local/CI code quality",
    "pre-commit/CI lint, never domain acceptance",
    "small repo config; no custom lint framework",
    "lint pass≠correctness/authorization; not financial oracle",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-21","D-11","uv / lockfile / pip-compatible packaging","PACKAGE_MANAGER","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "dependency resolution, deterministic lockfiles, venv/tool execution",
    "project dependency pinning and reproducible environment; only allowlisted packages; no second package manager",
    "thin license/provenance/versions allowlist; no custom package resolver",
    "Pin≠installed/license-cleared; add lockfile/SBOM; uv Windows probe needed",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-22","D-03,D-09","SQLite WAL + FTS5 + BM25","LOCAL_STATE_SEARCH_ENGINE","fresh_web_2026-12-26","DIRECT_ADOPT_NATIVE",
    "single-file ACID state, WAL concurrency semantics, FTS5 full-text search/BM25, local portability",
    "local cache/evidence/index store; PIT/rights envelope outside; AES state.db separate control ledger; FTS5/BM25 optional knowledge index",
    "thin source/rights/version/schema/access adapter; thread/Writer discipline; backup/restore",
    "not financial source of truth; WAL writer-lock/VFS/checkpoint caveat; revoked cache must purge; no second canonical queue",
    "tools/web-evidence-phase4.json#W4-02; R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-23","D-03,D-09","DuckDB","LOCAL_ANALYTICS_ENGINE","fresh_web_2026-12-26","ADOPT_THIN_ADAPTER",
    "in-process analytical SQL, Parquet read/write and columnar scan/aggregation",
    "read-only as-of research queries over Parquet/Arrow; access through PIT/Rights adapter; no canonical write path",
    "thin as-of/query-scope/rights wrapper and result provenance; fallback to file/Python",
    "not financial truth; daily OHLCV not intraday; DuckDB file format/version/write concurrency requires pin/probe; no default format upgrade",
    "tools/web-evidence-phase4.json#W4-02; R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-24","D-03,D-09","Parquet","COLUMNAR_FORMAT","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "columnar storage, compression, schema evolution and Arrow interoperability",
    "research/backtest/evidence datasets partitioned by source/version/as_of; metadata sidecar hashes/rights",
    "thin dataset manifest/partition/rights/PIT metadata and schema bridge",
    "Parquet file not ownership/rights or PIT proof; no silent format upgrade; need DuckDB/Arrow engine pin",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-25","D-03,D-09","Apache Arrow / PyArrow","IN_MEMORY_INTERCHANGE","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "typed columnar in-memory representation, zero-copy interchange, schema metadata across engines",
    "DuckDB/Polars/Parquet interchange for analytical adapters; keep contracts in FSDT objects",
    "thin field/unit/time/schema mapping; no second truth store",
    "Arrow schema≠financial semantic contract; validate units/timezone/rights before computation",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-26","D-03,D-08","pandas / Polars","DATAFRAME_LIBRARY","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "tabular data manipulation, joins, resampling, groupby, fast column operations",
    "research ETL only behind typed adapters; pinned version and deterministic engine; no canonical object mutation",
    "thin adapter/units/time/ordering/leakage test harness; choose one engine per dataset path",
    "pandas/Polars method/default backend drift; not financial truth; no lookahead leaks; license/Windows pin",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-27","D-03,D-08","NumPy / SciPy","NUMERIC_LIBRARY","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "stable array/math/stats/optimization primitives for quant/research calculations",
    "quantitative/statistical building blocks inside research adapters and test oracles",
    "thin domain unit/time/return/fee schema; no alpha/strategy approval",
    "numeric result not method validity/risk authorization; pin/license and deterministic seeds required",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-28","D-08","scikit-learn","ML_LIBRARY","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "classical ML estimators, preprocessing, model selection, pipelines",
    "research experiment adapter behind frozen split/OOS/leakage tests; record data/version/seed/model card",
    "thin research lineage, workflow/feature schema, leakage/time-series split guard, model card adapter",
    "not financial oracle/strategy approval; no automatic model promotion; dependency pin/license pending",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-29","D-08,D-04","TA-Lib","INDICATOR_LIBRARY","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "common technical indicator implementations (SMA/EMA/RSI/ATR/MACD etc.)",
    "only as reference/auxiliary numeric feature under SQS MethodVariant; compare to canonical method/fixture",
    "thin mapping/warmup/lookahead/NaN policy tests; no Method truth adoption",
    "TA-Lib indicator ≠ SQS canonical ICT/SMC method or trading signal; pin/license/Windows",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-30","D-08","MLflow","EXPERIMENT_PLATFORM","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "experiment tracking, metric/param logging, model registry, artifact store",
    "only if Original ECP/R17 FitGap satisfies HARD requiredness; local server/in-process mode; record lineage; never override Trial/validation",
    "thin dataset/seed/adapter and canonical trial mapping; fallback local JSON/Parquet ledger if no Need",
    "ECP TECH14 HARD vs DOC17 RESEARCH_ONLY conflict -> HARD_SOURCE_FITGAP_HOLD; not installed; no second Trial SSOT; no financial approval",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-31","D-08","Qlib","QUANT_RESEARCH_PLATFORM","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "quant data workflow/feature/model/portfolio research stack and backtest components",
    "only under HARD requiredness/FitGap and isolated research adapter; expected return benchmark/alpha research, not Truth",
    "thin data schema/calendar/expense/method adapter and canonical result export; no direct Live",
    "ECP TECH15 HARD vs DOC17 RESEARCH_ONLY conflict; no install default; no promotion to active strategy; raw market data rights",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-32","D-08","DVC","ML_DATA_VERSIONING","source_doc+phase_baseline","REFERENCE_ONLY",
    "dataset/model/experiment lineage and reproducibility", "reference only; do not build or require second data version registry",
    "none now", "not needed if source manifest+Git+Parquet already covers; no duplicate dataset registry; no install",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-33","D-07,D-08","vectorbt / NautilusTrader","BACKTEST_EXECUTION_LIB","source_doc+phase_baseline","REFERENCE_ONLY",
    "vectorized backtest/event-driven order simulator/execution components",
    "reference/benchmark only; no live integration; no replacement of R09/Paper/Replay/BoR",
    "none; SQS own Paper/Replay and order semantics remain",
    "not approved simulator/execution truth; no live broker; dependency/license/data rights unverified",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-34","D-06,D-08","skfolio / MAPIE / PyOD / pyextremes","RESEARCH_ANALYTICS_LIB","source_doc+phase_baseline","REFERENCE_ONLY",
    "portfolio optimization/conformal prediction/outlier/anomaly/extreme value analytics",
    "only research-shadow experiments behind frozen dataset/fixture; compare to Taleb/AQT Hard Gates; no automatic promotion",
    "thin experimental wrapper + overtime/determinism/version capture if chosen in pilot",
    "research-only; no RiskAuthorization/position approval; not installed; data/method calibration/license unverified",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-35","D-03,D-11","Pandera / Great Expectations","DATA_VALIDATION_LIB","source_doc+phase_baseline","REFERENCE_ONLY",
    "declarative dataframe/schema/data quality expectations and validation reports",
    "could be evaluated only if Pydantic/JSON Schema + pytest fixtures prove insufficient; avoid duplicate validation framework",
    "none until measured gap; minimal Pydantic+JSON Schema+pytest already adopted",
    "OPTIONAL/conditional; not a canonical data contract; no second validation platform; not installed",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-36","D-09","QMD","HYBRID_SEARCH_TOOL","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "hybrid lexical/BM25+vector search, section/index commands, optional local retrieval",
    "optional local research retrieval after SQLite FTS5/BM25+exact locator prove insufficient; pinned install isolated; output evidence only",
    "thin index/permission/freshness/revocation adapter; fallback SQLite FTS5/regex",
    "not default; not financial truth; semantic score not evidence; need install/probe/license; cannot access unauthorized source",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-37","D-09","pgvector / Qdrant / Neo4j / GraphRAG","VECTOR_GRAPH_DB","source_doc+phase_baseline","DO_NOT_BUILD",
    "vector similarity index, graph database/retrieval over entities/relations",
    "do not build/Gold-plate for MVP; only after measured Recall Need and explicit owner + isolated pilot, with export/delete",
    "none now; FTS5/BM25 + CKRS locator covers baseline",
    "unproven Recall/graph benefit; avoid second knowledge SSOT; no default service/Neo4j/Qdrant",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-38","D-13","W3C PROV / PROV-O vocabulary","PROVENANCE_STANDARD","source_doc+phase_baseline","ADOPT_THIN_ADAPTER",
    "provenance entities/activities/agents/derivations, interoperable lineage vocabulary",
    "map SourceProvenance/claim/EvidenceEnvelope relationships to PROV-compatible fields; keep original locators/SHA",
    "thin schema mapping/serialization and negative tests; not full RDF/Graph platform",
    "PROV terms not evidence or trust; no second graph knowledge base; no semantic entailment claim",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-39","D-13","OpenTelemetry","OBSERVABILITY_STANDARD","source_doc+phase_baseline","ADOPT_THIN_ADAPTER",
    "traces/metrics/logs instrumentation semantic conventions and exporters to local/backends",
    "instrument adapters/workflow/effect spans with correlation id; export only local or approved collector; audit provenance",
    "thin span/event mapping to EvidenceEnvelope and local journal; redact secrets; sampling/retention policy",
    "telemetry is not Evidence/acceptance/security certificate; OTel HARD requiredness remains; no secret in attributes; not SRE SSOT",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-40","D-13","Langfuse / Arize Phoenix","LLM_OBSERVABILITY_UI","source_doc+phase_baseline","REFERENCE_ONLY",
    "LLM/agent trace/evaluation dashboards and prompt/experiment analytics",
    "reference only; optional after actual LLM observability need; not required for MVP",
    "none; OTel/local journal/receipts cover baseline",
    "not installed; no financial/decision provenance substitute; no secret/prompt data leakage",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-41","D-13","Prometheus / Grafana","METRICS_DASHBOARD_STACK","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "metrics scraping/time-series storage/dashboards/alerts for long-running ops",
    "only if multi-consumer operational need exists; local dev mode/isolated; not on critical path",
    "thin OTel/metrics exporter mapping and alert policy; fallback local journal",
    "not MVP default; extra service/cost/retention; alert not evidence/checker; not installed",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-42","D-11","Dependabot","DEPENDENCY_UPDATE_BOT","source_doc+phase_baseline","DIRECT_ADOPT_NATIVE",
    "automated dependency update PRs and vulnerability alerts in GitHub",
    "enable on repo with branch protection and independent review; pin/lockfile updates require tests/SBOM",
    "small allowlist/policy config; no custom update bot",
    "automated PR not auto-merge/release; supply-chain review remains; no secrets exposure",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-43","D-11","Syft (SBOM)","SBOM_TOOL","source_doc+phase_baseline","ADOPT_THIN_ADAPTER",
    "generate SPDX/CycloneDX SBOM from images/filesystems/source",
    "CI/release step generate SBOM for built artifacts; attach manifest path/hash; store evidence per release scope",
    "thin SBOM inventory/policy and attestation map; no own SBOM database",
    "SBOM alone ≠ security/license clearance/R18; outputs untrusted without review; release scope only",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-44","D-11","Sigstore / Cosign","SIGNING_ATTESTATION","source_doc+phase_baseline","ADOPT_THIN_ADAPTER",
    "keyless/container/signature verification and attestation storage transparency log",
    "sign/verify build artifacts or manifests only when original release scope requires; pinned version/policy",
    "thin policy, key/identity, verification receipt and exception workflow; no custom crypto",
    "signature proves key/identity not financial truth/release approval; not default install; pin/license/Windows",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-45","D-11","SLSA / OpenSSF / Scorecard","SUPPLY_CHAIN_FRAMEWORK","source_doc+phase_baseline","ADOPT_THIN_ADAPTER",
    "provenance levels, build hardening checklist, dependency/repo risk signals",
    "map selected release artifacts to provenance checklist and Scorecard evidence; no self-certified level claim",
    "thin policy/control mapping and exception register; no own framework implementation",
    "framework guidance not production/release approval; HARD source obligation not default install; Scorecard is signal",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-46","D-11","gh-aw","AGENTIC_CI_PLUGIN","source_doc+phase_baseline","REFERENCE_ONLY",
    "agentic GitHub workflow helpers for read-only issue/PR triage/review",
    "optional read-only triage/review only; isolated workflow token; no merge/grant/release",
    "none; use existing code review + GitHub Actions", "REFERENCE_ONLY; not critical path; no code merge/release authority",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L368-L390")
add("A-47","D-10","Temporal","DURABLE_WORKFLOW_PLATFORM","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "durable workflow orchestration, retry/state history, timers, activity execution",
    "only after measured bottleneck where native Codex/AES/Journal cannot meet Need; mutually exclusive single pilot; implement export/rollback",
    "thin adapter must not duplicate domain state; fallback native scheduler; bounded worker/grant scope",
    "not default; no second scheduler/queue/lease writer; install/licensing/server/Windows unproved; durability not financial truth",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-48","D-10","Restate","DURABLE_EXECUTION","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "durable execution / service state/outbox-like invocation semantics",
    "only isolated pilot when measured failure/recovery need and owner approves; never dual durable engine with Temporal",
    "thin provider adapter, state export, fallback; no domain canonical state in Restate",
    "EVAL_ONE_ONLY; not default; no dual install; pin/license/Windows; no second workflow scheduler",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-49","D-03,D-10","Kafka / Redis","BROKER_CACHE_INFRA","source_doc+phase_baseline","DO_NOT_BUILD",
    "event streaming/log, in-memory cache/queue",
    "do not build/deploy for single-Windows MVP; think of local file/queue/DE only after proven throughput/HA need",
    "none; local SQLite/files/queue semantics first",
    "unnecessary ops/security burden for one-person host; no second queue/cache SSOT; pilot only if measured",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-50","D-03,D-09,D-13","PostgreSQL / TimescaleDB","RELATIONAL_TS_DB","source_doc+phase_baseline","DO_NOT_BUILD",
    "multi-user RDBMS/time-series extensions, concurrency and SQL ecosystem",
    "do not default; local SQLite/DuckDB/file-first; only after real multi-process/multi-user scale/HA proof and owner",
    "none; optional future adapter via JDBC/sqlachemy-like (no own DB layer now)",
    "not needed on single host; second DB/ops/cost; rights/retention/secret; no default install",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-51","D-11,D-13","Kubernetes / Docker OCI","CONTAINER_ORCHESTRATION","source_doc+phase_baseline","DO_NOT_BUILD",
    "container build/OCI image distribution (Docker), cluster scheduling (Kubernetes)",
    "no Kubernetes/single-host orchestration; Docker/OCI only reference/deferred if reproducible packaging Need; Windows single-machine native first",
    "none now; defer rule and fallback local venv/Git/AES worktree",
    "not MVP default; K8s/Docker daemon requires license/host/root/security/cost; no second runtime/control plane",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-52","D-07,D-12","Fabric FDA Router / Lease / Capability Matrix","EXISTING_NATIVE_DESKTOP_CONTROL","R0_PHASE3_baseline+source_doc","REUSE_EXISTING_NATIVE",
    "single Fabric FDA router, lease/fencing, capability matrix and 7-slot effect admission",
    "reuse existing Fabric FDA; XQ/XS via original 7 slots; no second desktop controller; all bindings Build/SKU/Session/Lease",
    "thin adapter mapping OrderIntent/EffectAttempt/Receipt/UNKNOWN reconcile to FDA/R13; XQ-specific fixture",
    "FDA UI ACK≠BrokerFill; Live broker_live_submit DENY; exact build/SKU/lease required; no bypass",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/P0/SWOF_SQS-THC_設計升級原意_需求.md:L297-L316")
add("A-53","D-12","XQ / XScript Platform","EXTERNAL_DESKTOP_PLATFORM","R4_source+source_doc","CONDITIONAL_PILOT",
    "XScript compile/run, XS scripting, charting/radar/watch/backtest platform semantics",
    "only via original Fabric FDA/XQ 7 slots with exact Build/SKU/Session/Lease; use as observation/compile/backtest provider; never canonical truth",
    "thin XQ adapter + contract mapping + provider-off/version/raw fixture",
    "GUI/compile/backtest success≠strategy validity/authority; platform docs/license/proprietary; R4 no SQS lineage; no auto-trade",
    "R4_PRO_TECH_DOC/XQ&XS_專業技術文檔/XQ&XS_專業技術文檔_DOC-00_2026-07-27_r1.md:L79")
add("A-54","D-12","pywinauto / Windows UIA / Microsoft AutoGenesis","GUI_AUTOMATION_OPTION","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "Windows UI automation/mouse/keyboard/Windows Accessibility APIs and agentic GUI backend research",
    "only under Fabric FDA message-level permission and exact build/window/lease; never standalone desktop controller; AutoGenesis reference only",
    "thin FDA message handler/selector/audit window checks/fixture; fallback manual",
    "GUI screenshot not truth; zero-mouse/foreign-window/expired lease reject; no separate CUA framework; no live order",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L420-L451")
add("A-55","D-03,D-07","TWSE / TPEx official rules & market data","OFFICIAL_MARKET_SOURCE","R4_source+source_doc","ADOPT_THIN_ADAPTER",
    "official rulebook, trading calendar, tick/session, disclosure, daily OHLCV, intraday data(via rights)",
    "RuleSnapshot/Calendar effective-date snapshot -> PIT/ClosedBar/Rights adapter; version/SHA/lineage; no redistribution unauthorized",
    "thin official source fetch/snapshot/effective-date/license/RuleSnapshot parser and tests",
    "official rule ≠ usable data right/real-time license; holiday/rule change must as-of; no intraday from daily; no lookahead",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-56","D-03","FinMind","HISTORICAL_DATA_PROVIDER","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "historical Taiwan market/financial/alternative datasets via API",
    "only if subscription/rights permit; historical research candidate; dataset registration/manifest; no streaming claim",
    "thin data rights/entitlement/client/retry/pit metadata adapter; fallback sanctioned local data",
    "rights/terms/source quality/field coverage unverified; not realtime; not canonical dataset; no default install",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-57","D-03,D-07","Shioaji (broker API)","BROKER_DATA_API","source_doc+phase_baseline","CONDITIONAL_PILOT",
    "Taiwan broker simulation/live trading APIs, market data/order/account interface",
    "only as an authorized external provider candidate; first historical/simulation/read-only; live never default; rights/contract verified by owner",
    "thin provider adapter under FDA/R09/R00/R13 and provider-off/negative tests; no direct order path",
    "broker write credential/contracts/regulatory limits unverified; no autonomous order; API tenant/live mode risk; FIN_ORDER=DENY",
    "R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L501-L519")
add("A-58","D-12","Streamlit / Lightweight Charts / Plotly","UI_CHART_LIBRARY","source_doc+R0_PHASE3","CONDITIONAL_PILOT",
    "fast local web dashboards/charts/interactive visualization",
    "read-only operator/research dashboard after Need and host/license; generated from canonical artifacts; no order buttons",
    "thin read-only projection/export adapter; static report fallback",
    "UI not truth/required pipeline; not install default; no live order/approval; license/security/secret review",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-59","D-08,D-12","Jupyter / Notebook","INTERACTIVE_COMPUTE","source_doc+phase_baseline","REFERENCE_ONLY",
    "interactive Python notebook environment for research/analysis",
    "reference/user-local optional only; not canonical runtime/evidence; generated reports from tools; no notebook as required gate",
    "none; use CLI/scripts + pytest + DuckDB if needed",
    "not reproducible/shippable gating by itself; no embed secrets/data; no separate canonical env; license/probe",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-60","D-13","Velero / backup tools","BACKUP_RESTORE_TOOL","source_doc+phase_baseline","REFERENCE_ONLY",
    "Kubernetes backup/restore and disaster recovery for cluster state",
    "not applicable to single-Windows local-first baseline; reference if K8s future; keep local snapshot/Git/DR instead",
    "none now; local file/Git/LastGood backup policy instead",
    "K8s-only scope; no default; not needed for MVP; no release proof",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")
add("A-61","D-09","WeKnora / Zotero","KNOWLEDGE_REFERENCE_TOOL","source_doc+phase_baseline","REFERENCE_ONLY",
    "document knowledge management / citation manager research/reference behaviors",
    "reference only for source/citation UX; no default install; CKRS/provenance/anchors handles evidence",
    "none; optional Zotero export import adapter if user needs",
    "not canonical knowledge/evidence SSOT; license/data privacy; no automatic truth",
    "R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_技術選型／外部輪子_升級藍圖.md:L1105-L1119")

BLUEPRINTS = [
    ("BP-01", "AES/CKRS Research & Engineering Control Plane", "D-01,D-10,D-13,D-14", "AES 1.0.0 + CKRS 0.7.0 + Native Codex + Git worktree", "GoalCard/PlanRevision/LaneMatrix/Grant/Lease/EffectAttempt/KCKR O0–O8/evidence/report-audit/manifest", "最薄 Goal/Plan→domain task/FSDT/R16 mapping; thin adapter for financial boundary; no own control plane", "不取代 fsdt/R09/R00/R13/R16/R18/HGK；local receipts TEST_ENV_ONLY; no host attestation"),
    ("BP-02", "Local-first Typed Data & Search Substrate", "D-03,D-09,D-11", "SQLite WAL/FTS5/BM25 + DuckDB + Parquet/Arrow + Python stdlib/Pydantic", "Dataset manifest/rights/PIT → Parquet partition → DuckDB as-of query → SQLite/FTS5 index; deterministic rebuild", "最薄 Source/Right/PIT/schema adapter, dataset version/lineage, cache revocation purge, fallback file", "not financial truth; WAL single-writer caveats; no GraphDB/second DB default; daily≠intraday"),
    ("BP-03", "Spec/Blueprint Authoring View", "D-01,D-04,D-11", "OpenSpec v2.4.2 + GitHub Spec Kit v1.4.3 (conditional) + Pydantic/JSON Schema", "author-side Requirement/Spec draft → schema validate → round-trip OriginalNamespace::ID/SHA/Owner/NEG → SBL/PIPD Writer candidate", "最薄 lossless export/import + ID/SHA/Owner/span mapper; no second spec DB", "SBL/PIPD canonical not replaced; OpenSpec/SpecKit not installed/qualified; no second compiler"),
    ("BP-04", "Test / Property / Fixture Evidence", "D-04,D-06,D-13,D-11", "pytest + Hypothesis 6.179.2 docs latest (6.179.0 quickstart) + JSON Schema/Pydantic + Python unittest", "schema/fixture/model → POS/NEG/EDGE property/examples → deterministic seed/shrink → evidence ledger", "最薄 domain generator + oracle/fixture locator + report exporter", "test green≠R16/independent oracle; Maker≠Checker; not financial or trading validation"),
    ("BP-05", "Local Observability & Effect Evidence", "D-10,D-13", "OpenTelemetry + local Journal/Incident/LastGood + AES Effect/Delegation receipts", "AES task/effect → OTel span/event -> local journal -> EvidenceEnvelope/claim ceiling correlation; redact", "最薄 span/evidence mapping, correlation id, retention/redact/ProviderOFF", "OTel not acceptance/physical proof; no secrets; not SRE SSOT; don't instrument financial confidential data"),
    ("BP-06", "Research / Experiment / Quant Conditional Stack", "D-08,D-06", "pytest/Hypothesis + NumPy/SciPy + MLflow/Qlib (HARD_FITGAP_HOLD) + reference libs", "research charter → frozen dataset/PIT → feature/model/backtest → trials/lineage (conditional MLflow/Qlib) → independent validation/paper", "最薄 Trial/Experiment/Validation object adapter + OOS/cost/leakage/TCA test", "research only/candidate; no RiskAuthorization/active strategy; MLflow/Qlib conflict not closed; no second Trial SSOT"),
    ("BP-07", "Knowledge / Replay / Provenance", "D-09,D-13,D-04", "SQLite FTS5/BM25 + file-first + W3C PROV mapping + CKRS evidence locator + QMD optional", "source→SourceCapsule→anchor/index→retrieval/citation→Replay/AIKD/NRTV; rights/revocation propagation", "最薄 provenance/anchor/citation/revocation/replay adapter; QMD only measured recall Need", "RAG/embedding/KG never truth; no default vector/graph DB; rights purge mandatory"),
    ("BP-08", "Desktop Effects / XQ/XS 7-Slot Boundary", "D-07,D-12", "Fabric FDA Router/Lease/Capability Matrix + XQ/XScript + pywinauto/UIA conditional", "exact Build/SKU/Session → FDA Lease → 7 effect slots → FDA readback/R13 BoR → UNKNOWN reconcile", "最薄 slot contract/effect receipt/negative drills; no second desktop controller", "GUI ACK≠BrokerFill; Live submit DENY; no standalone pywinauto; no external bypass of FDA"),
    ("BP-09", "CI / Supply Chain / Release Evidence", "D-11,D-13", "GitHub/Actions + lockfiles + Dependabot + Syft SBOM + Sigstore/Cosign + SLSA/OpenSSF", "commit/PR → CI tests → SBOM/provenance → signature/verify → independent review → release-scope manifest", "最薄 release scope/policy/allowlist/provenance mapping; no custom CI/signing crypto", "CI/SBOM/signature not R16/R18/release approval; no auto merge/grant; not default install"),
    ("BP-10", "Optional Agent Host/Codex Worker Runtime", "D-10,D-12", "AES/Native Codex + Hermes v0.23.2 optional + MCP allowlisted adapters", "Goal/TaskSpec → AES Grant/WriteSet → worktree → bounded Codex worker → diff/test/readback; Hermes optional UI only after Host probe", "最薄 Host capability/version/profile/first-API/Stop probe + MCP allowlist/receipt adapter", "HOST_PENDING; tag≠installed; no second queue/AgentOS; no autonomous Finance/Risk actions"),
]

MINIMAL = [
    ("M-01", "FSDT Contract & Domain Schema Kernel", "src/kernel/fsdt 金融語義唯一 Writer；T-02/D-02/D-03/D-04", "Canonical typed objects、units/currency/tick/lot、clock/error、Sensitivity/authorization invariants；source-bound contract", "Pydantic/JSON Schema 只作驗證；DuckDB/Parquet 只作資料；外部框架不可當 Truth", "schema round-trip; lookahead/rights/unknown/units/tick/lot NEG; owner/reader binding", "不可外包/拆分至第二 Kernel；缺 owner/reader/schema→HOLD"),
    ("M-02", "PIT / Rights / Market Rule Thin Gate", "FiveClocks/ClosedBar/effective-date Rules/Rights/Revocation；D-03", "typed ClockVector/RuleSnapshot/RightsEpoch、as_of 查詢與拒收；source locator/SHA", "SQLite/FTS5/DuckDB/Arrow、TWSE/TPEx snapshots、PIT fixture", "time-zone/future/unclosed/revoked/unknown rule NEG; historical replay", "時間因果與 rights 判斷不可由外部 DB/LLM/UI 反向定義"),
    ("M-03", "Financial Decision / Effect / Reconcile Boundary", "R09/R00/R13/R16/R18、HumanApproval、Veto、UNKNOWN reconcile；D-06/D-07", "RiskAuthorization/VetoReceipt、OrderIntent/EffectAttempt/Receipt、UNKNOWN state machine、BookOfRecord ref", "Fabric FDA Router/Lease; XQ/XS 7 slots; Pywinauto only under FDA; external broker API conditional", "no-maker-self-approve; GUI ACK↔Fill; UNKNOWN query-before-retry; FIN_ORDER=DENY", "金融 Writer/Risk/BoR/Release 不可外包；外部方案只提供 read/observation"),
    ("M-04", "Evidence / Claim / Independent Acceptance Envelope", "D-13；EvidenceEnvelope/ClaimCeiling/Oracle/POS-NEG；R16/R18", "source-bound claim evidence, provenance/independence/semantic/challenge four axes, claim ceiling, release gate", "CKRS 0.7.0、OpenTelemetry、W3C PROV、Git/SHA、pytest/Hypothesis、AES manifests", "no claim without locator; coverage≠semantic truth; local receipt≠R16/R18; report-audit heuristic", "獨立 checker/Publisher/HGK 決策不可自簽；AES/CKRS not R16/R18"),
    ("M-05", "Thin External Adapter / Port Layer", "全部 D-01..D-14 邊界", "typelib ports for DB/search/ML/experiment/spec/UI/host/broker；ProviderOFF/fallback/version/capability manifest", "Pydantic/JSON Schema contracts + stdlib adapters + external library interfaces", "every external tool has `admit/FitGap/pin/license/probe/consumer/ProviderOFF/rollback`; redact/limits/timeouts", "不得把外部 model/schema/API 反向當 domain canonical；第二 runtime/queue/DB 不自建"),
    ("M-06", "WnM / B / Work Control Bridge (AES mapping)", "D-05,D-10,D-14；PH00–04/24 WnM/可變 B", "AES PlanRevision/Task ticket/Grant/LaneLease/EffectAttempt 對應 R5 WnM/B/PH/WP；WF-01..06/18 phase 保持金融時空", "AES 1.0.0、Native Codex、Git worktree、CKRS dynamic DAG、optional Hermes UI", "task scope inside lane; stop/resume/UNKNOWN reconcile; W accepted only with W integration oracle", "不建立第二 scheduler/queue/PIPD compiler；不把 W/PHT/PIPD/PH 名混用；B→W PASS 不可偷渡"),
    ("M-07", "Minimal Operator/Report Surface", "D-12；12 WorkSurface/UX V01–V12 最小子集", "read-only projection of canonical artifacts/evidence/replay/risk summary；輸出 Markdown/TSV/JSON/靜態 HTML", "Markdown/TSV/JSON + optional Streamlit/Lightweight Charts/Plotly/Hermes UI after Need & probe", "report reproducible from source/inputs; no order buttons; local-only; revoked content removed", "不建完整 Trading Terminal/Chart/Agent UI 平台；UI/dashboard不當真相/證據"),
    ("M-08", "Governance / Adoption / Exception Register", "D-01,D-13；Owner Truth Matrix/CR/TT/Claim Ceiling", "thin decision ledger: candidate/evidence/need/FitGap/pin/license/owner/consumer/ProviderOFF/exit/claim ceiling", "AES/CKRS receipts、Git commit、source inventory、Phase3/4 master table and accepted citations", "every adoption has source locator/official URL/date/status and revocation/rollback path; no Owner self-sign", "Owner/HGK/PolicyEpoch/Release 權威不可外包；CR/TT 保留 HOLD 不捏造 closure"),
]

def write_tsv(name, cols, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(cols); w.writerows(rows)

def main() -> int:
    cols_c = ["id","domain_ids","candidate","candidate_type","evidence_kind","decision","native_capability_evidence_architecture","integration_pattern","thin_self_build_remaining","protected_boundary_negatives","source_ref","adoption_status"]
    C_rows = [list(r) + ["HOLD_NOT_INSTALLED_NEED_FITGAP"] for r in C]
    write_tsv("external_candidates.tsv", cols_c, C_rows)
    cols_d = ["domain_id","domain_name","primary_external_candidates","adoption_mode_summary","delete_or_do_not_build","thin_self_build_remaining","protected_core","evidence"]
    write_tsv("domain_adoption_decisions.tsv", cols_d, DOMAINS)
    cols_z = ["zone_id","zone_name","preferred_external_stack","decision_summary","do_not_build_and_boundary"]
    write_tsv("technical_zone_adoption.tsv", cols_z, ZONES)
    cols_b = ["blueprint_id","name","domains","external_stack","integration_flow","thin_self_build","protected_boundary"]
    write_tsv("integration_blueprints.tsv", cols_b, BLUEPRINTS)
    cols_m = ["id","name","owned_invariant_domain","minimal_self_build_contract","adopted_external_suppliers","acceptance_pos_neg_oracle","never_outsource"]
    write_tsv("minimal_self_build.tsv", cols_m, MINIMAL)
    decision_counts = Counter(r[5] for r in C)
    summary = {
        "schema_version": 1, "kind": "PHASE4_ADOPTION_SUMMARY", "generated_on": "2026-12-26",
        "claim_ceiling": "SOURCE_BASED_DESIGN_ANALYSIS_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY",
        "decision_legend": dict(DECISIONS),
        "candidate_count": len(C), "decision_counts": dict(sorted(decision_counts.items())),
        "all_candidates_status": "HOLD_NOT_INSTALLED_NEED_FITGAP",
        "domain_count": len(DOMAINS), "zone_count": len(ZONES),
        "blueprint_count": len(BLUEPRINTS), "minimal_self_build_count": len(MINIMAL),
        "source_refs": "R3/R5/R4/R1/R2 + Phase1–3 baseline + fresh Phase4 web evidence (W4-01..03; 3 query groups returned, MLflow/Hermes not returned this run)",
        "candidate_count_reconciliation": {
            "lane_l1_survey_rows": 63,
            "main_master_candidate_rows": len(C),
            "explanation": "l1 U1-01..U1-63 is a survey of 63 observations (including merged/duplicated items and the internal SWNDF source concept). Main synthesizes 61 adoption rows A-01..A-61 by splitting AES/CKRS into A-01/A-02, merging co-adopted same-boundary tools (e.g. Git/GitHub, SQLite WAL/FTS5, vector/graph DB family, cloud protocol/infra variants), excluding the non-installable internal SWNDF concept from the external-candidate table (kept in MUST_SELF_KEEP/domain boundary), and adding Phase2/3-registry candidates such as MCP, Ruff, Superpowers/gstack/GSD, Prometheus/Grafana and UI/backup/reference tools. The two tables are different units and must not be added; neither number is an installed/qualified count.",
            "retained_internal_concept": "U1-34 SWNDF retained as source-concept / MUST_SELF_KEEP boundary, not counted as external installable candidate",
            "important": "Not an installation or procurement list; every row remains research/HOLD_NOT_INSTALLED."
        },
        "not_claimed": ["no installed/qualified/license-cleared", "no production/live/broker write", "no R16/R18/host attestation", "no Owner approval", "no SWOF/FHS implementation/availability"],
    }
    (OUT / "adoption_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    master = {
        "schema_version": 1, "kind": "PHASE4_EXTERNAL_ADOPTION_MASTER_TABLE",
        "claim_ceiling": summary["claim_ceiling"], "decision_legend": dict(DECISIONS),
        "domain_adoption_decisions": [dict(zip(cols_d, r)) for r in DOMAINS],
        "technical_zone_adoption": [dict(zip(cols_z, r)) for r in ZONES],
        "external_candidates": [dict(zip(cols_c, r)) for r in C_rows],
        "integration_blueprints": [dict(zip(cols_b, r)) for r in BLUEPRINTS],
        "minimal_self_build": [dict(zip(cols_m, r)) for r in MINIMAL],
        "counts": {"candidates": len(C), "decisions": dict(decision_counts), "domains": len(DOMAINS), "zones": len(ZONES), "blueprints": len(BLUEPRINTS), "minimal": len(MINIMAL)},
        "candidate_count_reconciliation": summary["candidate_count_reconciliation"],
    }
    (OUT / "EXTERNAL_ADOPTION_MASTER_TABLE.json").write_text(json.dumps(master, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    md = []
    md.append("# SQS-THC 外部開源／插件／工具／套件與實際整合方案｜導入裁決總表（Phase 4）\n")
    md.append("> 日期：2026-12-26（Asia/Taipei）。Claim ceiling：`SOURCE_BASED_DESIGN_ANALYSIS_AND_LOCAL_STRUCTURAL_RECEIPTS_ONLY`。\n> 本表整合 Phase1–3 研究（意圖/原意/需求總表、全域域總表與研究報告）、R1–R5 680 檔、2026-12-26 fresh web 3 組及外部方案研究；所有外部方案皆為**研究候選/導入裁決**，不是已安裝、已 license-cleared、已 Windows/probe 合格、已 production/live 或 Owner 核准。\n")
    md.append("## 0. 導入決策圖例與候選統計\n")
    md.append("| 決策 | 定義 |\n|---|---|")
    for k, v in DECISIONS:
        md.append(f"| `{k}` | {v} |")
    md.append("\n**候選計數**：" + "、".join(f"`{k}`={v}" for k, v in sorted(decision_counts.items())) + f"；合計 **{len(C)}** 個外部/既有候選，**{len(DOMAINS)}** 個 domain 裁決、**{len(ZONES)}** 技術區、**{len(BLUEPRINTS)}** 實際整合藍圖、**{len(MINIMAL)}** 個最小自建 invariant。\n")
    md.append("> **母數對帳（不可相加）**：l1 survey 為 **63 個 U1 觀測列**（含合併/重複觀測與內部 SWNDF 概念）；本 Main 總表為 **61 個 A 導入裁決列**（AES/CKRS 拆分、同邊界工具合併、SWNDF 留在 MUST_SELF_KEEP/域邊界、並補入 Phase2/3 registry 的 MCP/Ruff/Superpowers 等候選）。63 ≠ 61 是**不同分析單位**，不是漏列或安裝數；對帳欄見 `adoption_summary.json` 與 `EXTERNAL_ADOPTION_MASTER_TABLE.json` 的 `candidate_count_reconciliation`。兩者皆為研究/HOLD_NOT_INSTALLED。\n")
    md.append("## 1. 14 域外部導入裁決總表\n")
    md.append("| Domain | 域 | 主要外部候選 | 決策摘要 | 不要自建/不做 | 剩餘最小自建 | Protected core |\n|---|---|---|---|---|---|---|")
    for r in DOMAINS:
        md.append("| " + " | ".join(x.replace("|", "\\|") for x in r[:7]) + " |")
    md.append("\n## 2. 17 技術區塊對映\n")
    md.append("| Zone | 區塊 | 首選外部/既有堆疊 | 決策 | 不做/邊界 |\n|---|---|---|---|---|")
    for r in ZONES:
        md.append("| " + " | ".join(x.replace("|", "\\|") for x in r) + " |")
    md.append("\n## 3. 候選外部方案逐項導入裁決表（A-01..A-61）\n")
    md.append("> 完整 61 列亦見 `deliverables/external_candidates.tsv`（機器可讀；每列含 source_ref、integration pattern、thin self-build、boundary，以及 `adoption_status=HOLD_NOT_INSTALLED_NEED_FITGAP`）。所有列皆為研究裁決，不是已安裝／已合格。\n")
    md.append("| ID | Domain | 候選方案/工具/套件 | 類型 | 證據 | 決策 | 借用 native 能力/證據/架構 | 整合模式 | 剩餘最小自建 | 保護邊界/負例 |\n|---|---|---|---|---|---|---|---|---|---|")
    for r in C:
        md.append("| " + " | ".join(x.replace("|", "\\|") for x in [r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],r[8],r[9]]) + " |")
    md.append("\n## 4. 實際整合方案藍圖（BP-01..BP-10）\n")
    md.append("| ID | 藍圖 | 涉及域 | 外部堆疊 | 整合流 | 最小自建 | 保護邊界 |\n|---|---|---|---|---|---|---|")
    for r in BLUEPRINTS:
        md.append("| " + " | ".join(x.replace("|", "\\|") for x in r) + " |")
    md.append("\n## 5. 最小、最簡、最薄、最快自建面（M-01..M-08）\n")
    md.append("| ID | 最小自建 invariant | 領域 | 最小契約 | 外部供應 | POS/NEG/Oracle | 永不可外包 |\n|---|---|---|---|---|---|---|")
    for r in MINIMAL:
        md.append("| " + " | ".join(x.replace("|", "\\|") for x in r) + " |")
    md.append("\n## 6. 必須保留的硬邊界\n")
    md += [
        "- `src/kernel/fsdt` 是唯一金融 Writer；R09/R00/R13/R16/R18、HG-KSEOS、`FIN_ORDER=DENY` 不可外部化或自動化。",
        "- SWOF/FHS 仍為未實作、無證可行基座；不得採用其零件作前置；其需求由 AES 全棧/全內鏈或核可外部工具承接。",
        "- 所有 external candidate 均須 `Need → FitGap → pin/version → license → Windows/probe → consumer → ProviderOFF → rollback/exit`；研究裁決不是已安裝/已 Qualified。",
        "- 60+ 工具/方案的來源/版本/關聯：`tools/external-tool-evidence-phase4.md`、`tools/web-evidence-phase4.json`、`deliverables/external_candidates.tsv`；R3/R5/R4 原文 locator 見 backend report 與 lane claims。",
        "- R3/R5 AES/CKRS/PA-ASES literal=0；AES/CKRS 是 Phase1–4 推論與本地控制面，不是來源歷史決議；local receipts `TEST_ENV_ONLY`。",
    ]
    (OUT / "EXTERNAL_ADOPTION_MASTER_TABLE.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, **summary["decision_counts"], "candidates": len(C), "domains": len(DOMAINS), "blueprints": len(BLUEPRINTS), "minimal": len(MINIMAL)}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
