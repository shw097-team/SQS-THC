# Coverage outline (O2)

The canonical report must explicitly cover all 12 dimensions selected by the CKRS
OutcomeContract:

1. `original_intent` — user/owner original intent, JTBD, non-goals, source boundary.
2. `design_intent` — design and upgrade rationale, staged convergence logic.
3. `requirements` — atomic requirements, invariants, acceptance and negative cases.
4. `pain_points` — duplication, time/truth drift, fake control, over-engineering, tool bloat.
5. `functions` — product/domain functions, workflows, capabilities and typed objects.
6. `goals` — measurable outcomes, scoped success, explicit non-goals.
7. `comparison` — R6 vs R1 vs R2 crosswalk; SWOF vs AES; FHS vs AES.
8. `counterevidence` — overclaims, conflicts, missing implementation evidence, limits.
9. `tradeoffs` — thin contract vs full platform, native-first, financial truth ownership.
10. `recommendation` — target architecture, migration waves, decision gates, roadmap.
11. `evidence` — precise corpus locators, SHA-256 inventory, lane reports, receipts.
12. `limitations` — corpus-only scope, no external verification, design vs runtime.

## Evidence route

- R6 primary: 2026-11-21 SST_PLP r2 blueprint, SWOF mainline, ten-question ledger,
  SWOF master/DOC volumes and SPEC_LEDGER.
- R1 cross-check: engineering DOC-00/05/09/10/11/12, FSDT DOC-01/05/12/25,
  ECP DOC-02/07/09/17, technical volumes.
- R2 intent: 2026-08-01 SQS blueprint, integration convergence blueprints,
  pre-implementation mandatory coverage, P0-CIP/RBWI and design-intent discussions.

## Challenge triggers

- `T1`: Does the archive prove SWOF/FHS are implemented and viable? Challenge with
  archive claim ceilings / HOLDs / repo-boundary statements.
- `T2`: Is replacing the engineering substrate with AES consistent with the
  financial-truth single-writer boundary, or does it create a second control plane?
- `T3`: Does the presence of `AES`/`CKRS` in the historical corpus create any
  evidence that AES was already adopted by SQS-THC? (Keyword counts are near zero;
  absence must not be converted into adoption evidence.)
