# Decision / HOLD Register

> These are Owner/HGK decisions and unresolved gaps. The research does not self-grant them.

| ID | Decision / gap | Why it blocks | Proposed next step | Status |
|---|---|---|---|---|
| DR-01 | Admit AES 1.0.0 as research/engineering control layer while HG-KSEOS remains sole formal governance | avoiding dual control plane / authority collision | Owner/HGK scoped ChangeSet/WorkOrder naming AES outputs as read-only engineering evidence | OPEN |
| DR-02 | Canonical Five Clocks schema and alias mapping | R1 has multiple conflicting field sets; wrong mapping creates hidden look-ahead/rights error | FSDT/ECP Owner ratifies `event_time / observed_at / technical_ready_at / authorized_available_at / decision_time` and alias table; AES adapter fail-closed on unknown | OPEN |
| DR-03 | ECP vs RBWI operational authority | ECP-5 says projection; ECP-6 depends on unproven SWOF lineage to claim single operational authority; ECP formal body not independently re-audited | Owner ratifies one active operational control plane and explicit migration/cutover receipt | OPEN |
| DR-04 | 47 unsigned D-IDs (Owner approvals=0/47) and Q01–Q03/H01–H12 | R6 design choices are not approved and many are HOLD | run Owner decision session with per-D-ID disposition and signed record | OPEN |
| DR-05 | Exact five narrow-waist canonical list | R2 has no literal term; R6 DOC-00 and DOC-16 list different objects | keep principle of unique writer per financial boundary; choose exact list in a formal schema revision | OPEN |
| DR-06 | FHS five-seam vs seven-root reconciliation | latest main text lists seven roots; r2 evidence appendix PLP-12 says five seams | Owner/Original Reader classifies both as same axis or separate layer; keep seven roots in implementation map until decided | OPEN |
| DR-07 | AES loop audit remediation | mounted packaged runtime lacks TRC probe/consumer, JIT decisions, EDL report, FSOC trust-anchor evidence; CLI returns FAIL_CLOSED | remount complete AES release bundle with genuine evidence or explicitly scope loop audit to unavailable; never fabricate receipts | OPEN |
| DR-08 | Real repo late binding and host qualification | no actual HEAD/ACL/dirty/PolicyEpoch, Windows/XQ build, repository tests in this research | run scoped late-binding probe under Owner WorkOrder; record POS/NEG and rollback | HOLD |
| DR-09 | Market data rights/RuleSnapshot/real XQ/FDA and Broker facts | no current official rules/rights/broker raw; live not authorized | separate regulated data/effect workstream; keep `OUT_OF_SCOPE` in research | BLOCKED / OUT_OF_SCOPE |
| DR-10 | External independent checker/reviewer | internal fresh verifier is same-model context, not R16/R18/organizational SoD | commission independent review before any production/release claim | OPEN |

## Research-level status

- This research run may be `COMPLETE` only at CKRS local structural level if all its
  own deliverables/audits pass.
- It never changes any of the above decisions to `CLOSED`.
