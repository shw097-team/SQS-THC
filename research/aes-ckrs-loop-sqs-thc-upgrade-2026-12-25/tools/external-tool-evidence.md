# External Tool Web Evidence (supplementary)

Search date: 2026-12-25. Public U1-style web search only; no runtime, license,
Windows-compatibility, security or Host qualification is claimed. A search hit is
not an admission receipt; every tool still needs AES TRC/SBB Fit/Gap, pin,
license, ProviderOFF and consumer proof before use.

## Retrieved public sources

| Tool / topic | Public official or primary docs retrieved | What the retrieved page can support | What it cannot support |
|---|---|---|---|
| OpenSpec | https://openspec.dev/changelog/ ; https://github.com/Fission-AI/OpenSpec/releases ; https://github.com/Fission-AI/OpenSpec | Changelog/release chronology; v2.0.0 entry and CLI commands (e.g. `openspec update`) | Not a PIPD canonical writer; not installed/qualified in this host |
| Temporal | https://docs.temporal.io/develop/ ; https://docs.temporal.io/encyclopedia/temporal-sdks | Durable execution/workflow concept, official SDK docs | Not a default replacement scheduler; must be mutually exclusive pilot only |
| Restate | https://docs.restate.dev/ ; https://docs.restate.dev/concepts/services | Durable execution/services concept | Same as above; not a second queue/lease writer by default |
| DuckDB Parquet | https://duckdb.org/docs/stable/data/parquet/overview ; https://duckdb.org/docs/stable/data/parquet/tips | DuckDB official Parquet reading/writing docs | Not a new canonical storage truth; no default file-format upgrade |
| Apache Arrow / Parquet | https://arrow.apache.org/docs/format/Columnar.html ; https://arrow.apache.org/docs/ | Arrow columnar format and Parquet documentation | Not a data-rights or PIT qualification |
| SQLite WAL | https://sqlite.org/wal.html ; https://sqlite.org/write-ahead-log.html | Local WAL behavior and single-writer/VFS caveats | Not a distributed database or finance truth |
| SQLite FTS5 | https://sqlite.org/fts5.html | Official FTS5 full-text search documentation | Not semantic retrieval/embedding proof; not RAG quality proof |
| pytest | https://docs.pytest.org/en/stable/ | Test runner documentation | Tests are not independent R16/Checker receipts |
| Hypothesis | https://hypothesis.readthedocs.io/en/latest/ | Property-based testing documentation | Generated examples are not domain Owner approval or full oracle |

## Phase-2 use decision

1. **Keep as existing/optional tools** (subject to AES TRC + original need):
   Python/pytest/Hypothesis, SQLite WAL/FTS5, DuckDB/Parquet/Arrow.
2. **Conditional/author-view only**: OpenSpec (author/spec view; never PIPD canonical),
   MLflow/Qlib (only if original requiredness/Need and Fit/Gap say so).
3. **Not default on single Windows host**: Temporal, Restate, Kafka, Redis,
   Kubernetes, second AgentOS/Queue/scheduler. Only a measured bottleneck and an
   original-owner Need can justify an isolated pilot, with rollback.
4. **Superseding SWOF/FHS**: AES 1.0.0 is the primary engineering/research control
   and evidence plane; the tools above are adapters or commodity components behind
   AES TRC. They do not replace the SQS Financial Contract Kernel, R09/R00/R13,
   R16/R18, SBL PIPD canonical, or HGK governance.

## Limitations

- Web results are time-sensitive; versions/pages may change after search date.
- Only a subset of R3-named tools was spot-checked; the 440 technical identities
  were not all individually web-researched in this run.
- No claim of license clearance, SBOM, CVE status, Windows installation or runtime
  invocation is made from a search result.
