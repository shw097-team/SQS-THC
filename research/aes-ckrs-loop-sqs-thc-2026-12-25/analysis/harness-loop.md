# HARNESS + LOOP + Dynamic DAG Trace (Research Run)

> This is the research run's human-readable orchestration trace. It is **not**
> an AES-issued JIT routing receipt and it does **not** turn the mounted AES
> `loop audit` failure into a pass. The authoritative machine receipts are
> `control/state.db`, `control/activation.json`, `control/receipts/*.json`,
> and `ckrs/jit-state.json`.

## 1. Goal → PLAN/TASKS → Activation

- Goal: `goals__create_goal` objective + `control/goal-card.json`
  (`goal-sqs-thc-aes-ckrs-loop`).
- PLAN: `PLAN.md` / `control/execplan.json` → 12 tasks `T01..T12`, one ACTIVE
  PlanRevision.
- Lanes: 4 disjoint read-only lanes (`l6-sw-of-archive`, `l1-sqs-thc`,
  `l2-design-intent`, `l3-verifier`) with 4 actual git worktrees and pinned
  base commit `c1b94d6`.
- Execution control (AES): `control/state.db` → plan import → CKRS binding →
  activation M2 → dispatch ticket → grant/lease → fresh `verify-grant` decision.

## 2. Dynamic JIT DAG transitions

The executable CKRS DAG in `ckrs/jit-state.json` is advanced only by
`ckrs jit-advance`:

| Node | Purpose | Observed transition |
|---|---|---|
| O0 | corpus map / prompt obligations | READY → DONE; evidence `../evidence/corpus-map.md` |
| O1 | parallel targeted retrieval | DONE; 16 query ledgers + 3 parallel source lanes |
| O2 | coverage outline across 12 dimensions | DONE; artifact `coverage-outline.md` |
| O3 | deep read / cross-document synthesis | DONE after 3 source lane outputs merged |
| O4 | coverage gap check | DONE if no unresolved gap remains after verifier remediation |
| O5 | material-claim provenance/evidence axes | DONE; C10 `evidence-verify` (four axes) + C02/C10 challenges |
| O6 | triggered challenge/independent check | `triggered=true`; DONE after verifier review and challenge receipts |
| O1b/O3b | JIT targeted re-read on gap | only inserted when O4 reports a real gap; no synthetic gap is fabricated |
| O7 | single canonical report | DONE after verifier findings addressed |
| O8 | audit/manifest/consistency | DONE after report-audit + manifest-verify |

## 3. HARNESS seven-duty consideration

| Duty | Research-run realization | Status label |
|---|---|---|
| Context | scoped corpus inventory, brief scope, 3-root boundaries, Main context | APPLIED |
| Skill | AES 1.0.0, CKRS 0.7.0 research, orchestration and native subagent tools | APPLIED |
| Harness | Native Codex Goal + subagent + git worktree; AES Goal/Plan/Lane/Lease/State | APPLIED |
| Trajectory | PlanRevision in SQLite, lane commits, CKRS JIT state, appended receipts | APPLIED |
| ToolRealization | AES doctor/plan/lanes/loop/closure/purpose; CKRS brief/search/JIT/evidence/audit/manifest; git/gh | APPLIED with AES packaged loop audit `FAIL_CLOSED` recorded |
| Verification | CKRS report-audit strict, manifest-verify, report locator validator, independent verifier lane | APPLIED; internal verifier is not external R16 |
| Evolution | no repeated-success prefab was promoted; no self-rewrite of active policy | NOT_TRIGGERED |

> This table is a research interpretation of the AES JIT seven-duty contract in
> `jit_v1.py`; it is not an `AES_JIT_SEVEN_DUTY_ROUTING_RECEIPT` and does not
> claim AES's exact-set machine routing was executed for this research.

## 4. LOOP rounds and failure handling

1. **Round R0 — scope/mapping**: read AES/CKRS workflow, mount stack, doctor,
   build corpus inventory and registry, create GoalCard/Plan/LaneMatrix, import
   plan, initialize CKRS DAG.
2. **Round R1 — parallel deep read**: wave 1 spawns 3 source lanes (max active
   children=3); each commits to an isolated lane branch. Wave 2 spawns 1 fresh
   verifier lane after draft integration.
3. **Round R2 — remediation**: Main integrates lane findings into canonical
   report, replacement matrix, conflict/HOLD register, and evidence ledgers;
   applies verifier P0/P1/P2 findings where justified and reruns strict audits.
4. **Round R3 — final delivery**: final CKRS manifest, AES CKRS binding,
   activation/grant/verify, GitHub push/readback. Stop if any required receipt
   fails; do not relabel a failure as PASS.

The real failures preserved:

- The first strict report-audit walked the parent `source/歷史資料庫` root and
  saw 151,553 unrelated files, producing `SOURCE_COVERAGE_BELOW_MIN`; resolved
  by generating a derived audit view containing exactly the 487 authorized
  files (no new evidence), after which strict audit passed.
- Mounted `aes loop audit --root <plugin runtime>` returned `FAIL_CLOSED`
  because packaged reflective evidence (TRC probes/consumer receipts, JIT
  decisions, EDL report, FSOC trust anchor) is absent. This is not repaired or
  hidden; it is reported as a limitation.
- Initial C10 evidence-verify returned `UNVERIFIED` twice due to mismatched
  excerpt line and challenge receipt hash basis; after correcting the input to
  the exact source line, the same command returned claim `VERIFIED`.
