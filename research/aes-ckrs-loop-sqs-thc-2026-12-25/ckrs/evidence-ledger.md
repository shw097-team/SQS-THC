# Evidence Ledger

This ledger separates the four evidence axes and never treats a hash or locator
as semantic entailment.

## Material claim formally run through CKRS `evidence-verify`

| Claim | Provenance | Independence | Semantic alignment | Challenge | Disposition |
|---|---|---|---|---|---|
| `C10-single-financial-writer`: SQS-THC forbids a second Financial Kernel and keeps `src/kernel/fsdt` as the single financial contract writer | `VERIFIED_FILE_SHA256_AND_LOCATOR` on 2 original files (R1 DOC-00 L140; R6 SST_PLP L334) | `TWO_OR_MORE_ORIGINS` — 2 documents, 2 independent origin keys; same-origin mirror collapse = 0 | `DECLARED_QUOTE_BOUND` — caller-bound verbatim quote `建立第二個 Financial Kernel`; not a deterministic entailment proof | `RESISTED` — real local query `second financial writer: ALLOWED` over 2 candidate lines; 0 matches | `VERIFIED` in `ckrs/verification/c10/evidence-result.json`; research coverage envelope returned `BLOCKED` only because memory/web families were not configured/needed |

Material claim input: `ckrs/verification/c10/verify-input.json`.
Challenge receipt: `ckrs/verification/c10/challenge-query-3689b8da86ee23d9.json`.
Verification result: `ckrs/verification/c10/evidence-result.json`.

> This is documentary independence within the authorized corpus, not external
> organizational independence. The semantic axis is explicitly a
> caller-declared quote binding, not model-independent entailment.

## Corpus-level counterevidence challenge

| Challenge | Query | Tested candidates | Outcome | Receipt |
|---|---|---:|---|---|
| `C02-design-only`: SWOF archive proves only design-stage artifacts, not production | `production: PASS` | 14 metadata/claim-ceiling lines from SST_PLP r2 + SWOF master blueprint | `RESISTED` (0 matches) | `ckrs/verification/challenge-result.json` |

## Evidence inventory

- 487 authorized files / 253,942,643 bytes / 1,681,592 lines / 13,603,123 CJK chars.
- 456 unique SHA-256 objects; 29 duplicate groups kept collapsed, not counted as
  independent opinions (`evidence/corpus-inventory.json`).
- 16 CKRS exact-lexical query ledgers under `ckrs/searches/`.
- Locator validation: see `evidence/locator-validation.json` (syntax/file/line
  bounds only; not semantic entailment).
- CKRS report audit: `ckrs/report-audit.json` (strict coverage over a 487-file
  derived audit view of only the three authorized roots).

## What was not done

- No claim in this report is marked `L4_RUNTIME_SEMANTIC` for SQS-THC.
- No claim is marked `L5_PRODUCTION_ATTESTED`.
- No external web search, no XQ/FDA GUI run, no broker write, no market-data
  ingestion, no independent human checker.
- The mounted AES `loop audit` returned `FAIL_CLOSED` on packaged runtime
  evidence; the failure is preserved in `control/receipts/aes-loop-audit.json`.
