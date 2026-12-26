# Generation date correction note

The deterministic `evidence/corpus-inventory.json` `effective_date` / `generation_bucket`
fields are a navigation heuristic: they select the filename date, else the earliest date-like
string in the first 40 lines, else mtime. A later manual frontmatter/cover check by lane
`l3-upgrade-evolution` found **14 files in R3/R5** whose first date-like string was an
in-content citation (e.g. `profile_version ... 2026-08.07`), not the document's own date.

- Example: `R3_UPGRADE_PLAN/【1】SQS-THC→SWOF_升級/【1】SQS-THC 跨藍圖整合/SWOF_SQS-THC_升級整合工程藍圖.md:L4`
  states date `2026-10-13`, version r4 (lane evidence `U3-C40`), whereas inventory labeled it 2026-08-07.
- The correction affects **R3 6 files + R5 8 files**. They are G1/G2 author designs, not G0 originals.
- **Corrected generation buckets** (manual frontmatter/cover/msg-time precedence):
  - `G0_INITIAL_ORIGIN`: **533** = R4 117 + R1 102 + R2 314
  - `G1_MID_UPGRADE`: **124** = R3 55 + R5 69
  - `G2_CURRENT_LATEST`: **23** = R3 10 + R5 13
  - Total 680.
- **Conclusion**: R3/R5 contain no first-hand G0 design text. G0 is formed by R4 professional
  references + R1/R2 original engineering/design documents + Phase 1 baseline. All source
  files remain `AUTHOR_DESIGN_ONLY` / `SOURCE_BASED_DESIGN_ANALYSIS_ONLY` at their highest
  claims; the correction does not raise any claim ceiling.

Source: `lanes/l3-upgrade-evolution/lane-report.md` §2.1–§2.5, §7.2 (CR-U3-01);
`lanes/l3-upgrade-evolution/claims.json` `U3-C40` and date-related claims.
