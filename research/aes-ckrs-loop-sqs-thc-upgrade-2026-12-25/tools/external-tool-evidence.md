# External Tool Web Evidence (supplementary, corrected)

Search date: 2026-12-25. Public web search only; no runtime, license, Windows
compatibility, SBOM, CVE, security or Host qualification is claimed. A search hit is
not an admission receipt; every tool still needs AES TRC/SBB Fit/Gap, pin, license,
ProviderOFF and consumer proof before use.

**Correction notice**: an earlier draft of this file and of report section 7.2
implied that a second main-agent web search retrieved DuckDB, Restate, Apache Arrow,
SQLite, pytest and Hypothesis. That is not true and has been removed. This session
ran the platform `web_search` only through lane l2; the platform returned content
for **three topics** (OpenSpec, Temporal, MLflow) and then stopped the turn's search
allowance. All other items below are official URLs already recorded in authorized
R3 documents and read locally on 2026-12-25 (`R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH`);
they are **not** fresh web_search hits. The gap remains recorded as `GAP-WEB-01`.

## A. Fresh web_search results (3 topics only)

Source of truth: `../lanes/l2-tech-selection/web-evidence.json` items `WEB-U2-01..03`.

| ID | Tool / topic | Official URLs returned | What it can support | What it cannot support |
|---|---|---|---|---|
| WEB-U2-01 | OpenSpec | https://github.com/Fission-AI/OpenSpec/releases/tag/v2.0.0 ; https://openspec.dev/changelog/ ; https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md ; https://github.com/Fission-AI/OpenSpec/blob/main/CHANGELOG.md | Search summary: AI-native spec-driven tooling; v2.0.0 chronology, `.agents/skills`, supported tools | Not a PIPD/SBL canonical writer; not installed/qualified in this host; no round-trip proof |
| WEB-U2-02 | Temporal | https://docs.temporal.io/ ; https://docs.temporal.io/workflow-execution ; https://docs.temporal.io/workflows | Durable workflow execution concept and official docs | Not a default or second scheduler/queue/lease writer; mutually exclusive pilot only if measured need |
| WEB-U2-03 | MLflow | https://www.mlflow.org/docs/latest/genai/ ; https://mlflow.org/docs/latest/ ; https://github.com/mlflow/mlflow | Experiment tracking / model registry documentation | Not a replacement for TrialRegistry/FAR/AMSE truth; R3 ECP HARD vs TOOL54 EVAL_ONLY conflict stays OPEN |

## B. R3-secondary official URLs (NOT fresh web_search; locally read R3 references)

| ID | Tool / topic | Official URLs recorded in R3 | Status |
|---|---|---|---|
| WEB-R3-01 | DuckDB | https://github.com/duckdb/duckdb/releases ; https://duckdb.org/2026/10/21/announcing-duckdb-200 ; https://duckdb.org/faq | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH` |
| WEB-R3-02 | SQLite WAL / FTS5 | https://www.sqlite.org/wal.html | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH` (FTS5 page not freshly fetched) |
| WEB-R3-03 | Hypothesis | https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH` |
| WEB-R3-04 | GitHub Actions lockfiles / secure-use pinning | https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/ ; https://docs.github.com/en/actions/reference/security/secure-use | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH` |
| WEB-R3-05 | XQ / XScript + XQ Log Viewer | https://xq.com.tw/announce/ ; https://xq.com.tw/lesson/advanced/log-viewer/ | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH`; vendor pages, not qualified in host |
| WEB-R3-06 | skfolio / MAPIE (research-only wheels) | https://pypi.org/project/skfolio/1.4.12/ ; https://github.com/skfolio/skfolio ; https://pypi.org/project/MAPIE/ ; https://mapie.readthedocs.io/en/stable/content/exchangeability-testing/ | `R3_SUPPORT_ONLY_NOT_FRESH_WEB_SEARCH`; research only, not adopted |

## C. Not freshly checked in this run (gap kept open)

- Restate, pytest, Apache Arrow, SQLite FTS5 page, Quarto/Typst, and the remaining
  R3-named tools were **not** returned by this session's fresh web search.
- `GAP-WEB-01`: fresh web coverage of R3's 440 technical identities is incomplete;
  no claim of exhaustive web verification is made.
- The 440 technical identities were not individually web-researched in this run.

## Phase-2 use decision

1. **Keep as existing/optional tools** (subject to AES TRC + original need):
   Python/pytest/Hypothesis, SQLite WAL/FTS5, DuckDB/Parquet/Arrow.
2. **Conditional/author-view only**: OpenSpec (author/spec view; never PIPD canonical),
   MLflow/Qlib (only if original requiredness/Need and Fit/Gap say so; the ECP HARD
   obligation cannot be silently downgraded by an author).
3. **Not default on single Windows host**: Temporal, Restate, Kafka, Redis,
   Kubernetes, second AgentOS/Queue/scheduler. Only a measured bottleneck and an
   original-owner Need can justify an isolated pilot, with rollback.
4. **Superseding SWOF/FHS**: AES 1.0.0 is the primary engineering/research control
   and evidence plane; the tools above are adapters or commodity components behind
   AES TRC. They do not replace the SQS Financial Contract Kernel, R09/R00/R13,
   R16/R18, SBL PIPD canonical, or HGK governance.

## Limitations

- Web results are time-sensitive; versions/pages may change after search date.
- Only three topics were freshly searched; the rest are R3-secondary or unverified.
- No claim of license clearance, SBOM, CVE status, Windows installation or runtime
  invocation is made from a search result or from an R3-recorded URL.
