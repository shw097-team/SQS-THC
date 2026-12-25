# SWOF / FHS → AES 1.0.0 全棧／全內鏈升級取代矩陣

> 研究提案，非 Owner 核准，不是 runtime/host/finance 許可。
> 來源：R3【3】升級規劃 + Phase 1 封存研究 + 本輪 Main/3 lanes。所有 `SWOF`/`FHS`
> 前提均為尚未實作、無證可行；保留 R3 原始義務，但不把其設計當實作。
> **INFERENCE LABEL**：R3 65 檔全語料 `AES=0`、`CKRS=0`、`PA-ASES=0`、`七根=0`；
> 本矩陣所有「SWOF/FHS → AES/CKRS」對應均為 Phase 2 的工程推論/候選映射，
> **不是** R3 已作的技術選型或 Owner 決策，必須經 Owner CR 才能成為正式選型。

## 1. 最高邊界：AES 取代工程基座，不取代金融／世界權威

| 不可被 AES 取代 | 原權威 | 保留規則 |
|---|---|---|
| Financial Contract Truth | SQS `src/kernel/fsdt` / R02/R09/R00/R13 | AES 只讀/evidence/handoff，不能生成/改寫 RiskAuthorization/HumanApproval/BrokerFact |
| PIPD Canonical | 原 SBL `integrations/pipd/`（R3 claim，真 repo 未綁） | AES Blueprint Compiler/CKRS/OpenPlan 是 view/evidence；不能 Sidecar 自稱 Canonical |
| Independent Checker / Publisher | 原 R16 / R18 | AES Verifier/Acceptance/Reviewer 只 local structural，不能自簽 R16/R18 |
| Formal Governance | HG-KSEOS / 原 Issuer/PolicyEpoch | AES activation/grant 是研究/工程控制 local receipt；不能取代 HGK Issuer/Grant |
| External World Facts | R13/Broker Book of Record / XQ/FDA Build/SKU/Lease | 不在本研究範圍；GUI ACK/Paper 永非 BrokerFill |
| Live Order | R09 + R00 + R13 + 原金融 ECP | `FIN_ORDER=DENY`；Live 另案 |

（依據：R3 r4 `L35-L42,L128-L155`；方案 `L155-L158,L255-L276`；Phase 1 canonical §1/§10）

## 2. FHS 兩軸：五 Typed Seams（S1–S5）→ AES 內鏈

| FHS seam（R3 方案 §04.3） | 原作用 | AES/CKRS 取代承載 | 保留/負例 |
|---|---|---|---|
| S1 Source/Intent/Profile→PI | SourceSHA→Goal/Requirement→PI | AES GoalCard/GoalBinding + CKRS OutcomeContract/ResearchHandoff；Blueprint Compiler view | 不由 AES 自簽 Canonical PI；缺 SourceSHA→INTENT_HOLD |
| S2 PI→PD/ECP/TQAEP | Repo late bound/Effect/Oracle/原 Consumer | AES PlanRevision(CAS)+LaneMatrix+HostReceipt→ExecutionGrant/Lease→EffectAttempt；FDE Assure | 無真 repo/ACL/Reader→REPO_UNBOUND；AES 不得當原 PIPD writer |
| S3 PLAN/Policy→HGK Admission | WorkID/Subject/Scope/PolicyEpoch | AES activation/host receipt/read-only handoff + scope proof；原 HGK Issuer 仍在外部 | AES activation ≠ HGK grant；缺 origin issuer→HOLD |
| S4 HGK Work→Runtime/World | WorkOrder→Worktree/WorldRaw | Native Codex scheduler + DispatchTicket + DelegationReceipt + EffectAttempt + repo readback | Hermes optional UI；UNKNOWN 不重試；R13 不在範圍 |
| S5 Raw/Oracle→Checker/Publisher | Batch Evidence→WM Closure→PH | CKRS evidence/evidence-challenge + AES reviewer/acceptance/manifest | 原 R16/R18 不由 AES 自簽；CI/self-review 非 checker |

## 3. FHS 七個影響根（Phase 1）→ AES full-inner-chain

| 七根 | AES 取代 | 必要 receipt | 負例 / 限制 |
|---|---|---|---|
| startup | Native Codex Goal + AES GoalBinding + CKRS brief | goal-card/plan-import/brief | FHS init 缺不得阻離線研究；無 host→HOST_PENDING |
| build | Git/Python + AES TRC 8 mandatory tools 目標 | r14 toolchain pin/probe/consumer/rollback | 本機 loop audit `FAIL_CLOSED`；不得造 TRC receipt |
| CI | Verification JIT + Acceptance/ReviewerReceipt + CKRS report-audit/manifest | audit/manifest verify | CI green/self-check≠R16；hash/tag 非世界真理 |
| profile | AES LaneMatrix + bounded subagents + disjoint worktrees | lanes validate/host probe | profile 名稱 `risk`≠R09；越 scope→DENY |
| runtime | Native Codex scheduler + AES state.db ledger + CKRS O0–O8 DAG | activation/grant/lease/forward receipts | 第二 dispatcher/queue、UNKNOWN 盲重試→DENY |
| GENIE | CKRS read-only evidence + optional projection | CKRS manifest/handoff | 不得為硬依賴；ProviderOFF 仍 SQS core |
| DEV-admission | PlanRevision + ExecutionGrant/Lease + EffectAttempt/readback | grant/verify-grant/effect receipts | 無 grant/stale plan/未授權寫入→DENY |

> 七根與五 Seam 是正交影響/介面軸，未有 Owner mapping 前不可說「七根=五 Seam」；
> `S1/S2` 也是產品階段名稱，R3 明言不推測同 FHS/本地 S1–S4（方案 L243-L253）。

## 4. PH00 Foundation Fit：FHS consumer → AES Foundation Contract

| R3 PH00 原件 | FHS 原消費 | AES 取代 | 邊界 |
|---|---|---|---|
| Fabric Policy/FAR NAV | `effect_permission=NONE` route/source locator | CKRS scope+source cite+read-only handoff；AES purpose routing | 只導航/來源，不派發效果；AES 也不成 HGK Issuer |
| FHS L0/L1/L2 | L0 A/B Goal、50 H1、22 WP/36 edge | AES Goal/Plan/CKRS DAG 只消費具名能力；不複製 50 H1/22 WP | 不做全域 `FHS_READY=true`；缺 ACK 只 `FHS_PORT_UNBOUND` |
| FHS S1-S5 | 五 typed seam | §2 的五條 AES/ CKRS 對應 | 原 Schema/ABI 未綁→`ABI_BIND_HOLD` |
| GENIE WM/B method | WM/B 產包方法 | AES PlanRevision+Batch control card + CKRS artifact | 不共享 GENIE WorkID / 26 Wave，不重開 GENIE PROJ |
| Hermes v0.23.1 Host | Runtime/Plugin/Kanban/Swarm | AES Native-Codex-first；Hermes optional UI adapter | Host 六分未過→HOST_PENDING；不假稱已安裝 |
| F0-F3 maturity | Design/Binding/Native/Extended | AES L0-L3 + host/consumer ACK；效果層仍需外部 R16/R18 | F0/F1只唯讀/ Plan；F2/F3 不能由本報告宣 |

（依據：r4 `L128-L140`；方案 `L225-L253`；4stage `L23-L33`）

## 5. SWOF 八 Shared Ports → AES/CKRS read-only schema

公共 header（R3 4stage L992）：`port_id,schema_version,source_object_id,source_sha256,mapping_sha256,owner,receiver_id,owner_binding_ref,source_attestation,tenant_id,rights_scope,rights_epoch,purpose,direction,known_at,first_available_at,decision_as_of,effect_intent=NONE`。任何 payload 出現 `human_approval/risk_clearance/broker_fill/order_action`（含巢狀/NULL）一律 NACK。

| Port（官方表） | payload 必要欄位（摘要） | AES/CKRS 取代 | 保留/不可取代 |
|---|---|---|---|
| SW-01 FinancialDecisionProjection | decision_id, finance_subject, as_of, opinion_ref, permitted_evidence_refs, no_trade, financial_decision_status | CKRS report/evidence ledger + AES handoff/manifest | 只讀投影；不回寫 Finance Truth；no_trade 不得升 trade |
| SW-02 CapabilityResultEnvelope | capability_id,status,result_type,artifact_refs,citations,validation_scope,model_and_validation_refs,known_at | AES TRC receipt + CKRS evidence/challenge result | citations/tool receipt≠金融 Oracle；不升 R16 |
| SW-03 BoundedTaskExchange | task_id,origin,destination,message_kind,action,deadline,budget,reply_ref,workorder_ref | AES DispatchTicket/DelegationReceipt/LaneLease/budget | 無新 Issuer；broker submit 永 DENY；非 DEV Permit |
| SW-04 RiskSummaryProjection | risk_ref,veto_state,observed_at,valid_until,source_receipt_ref | 只讀保存原 R09 veto evidence/constraint card | AES 不可生成/解除 veto |
| SW-05 ScreenObservationEnvelope | screen_id,capture_hash,observed_at,lease_ref,window_id,ui_fingerprint,route_ref,build_ref,action_class,confidence | CKRS operator-fed（明標非直接抓取）或 OUT_OF_SCOPE | 真 XQ/Windows raw 不在本次；UI ACK 非 BrokerFill |
| SW-06 DomainOracleProjection | oracle_id,source_clause_id,fixture_id,expected_predicate,dataset_hash,expected_result,case_time,maker_id | CKRS evidence/challenge + AES acceptance/oracle digest | synthetic/mock≠R16 qualified |
| SW-07 ContractHandoffEnvelope | contract_id,pi_ref,pi_hash,pd_ref,repo_head,admission_ref,admission_state,effect_prohibited,profile_ref | AES Goal/Plan/activation/CKRS binding/DeliveryManifest/handoff | handoff 非 execution permit；`effect_prohibited` 保留 |
| SW-08 ExternalFactProjection | fact_ref,broker_receipt_ref,reconciliation_state,provenance_sha,as_of,ledger_version,broker_origin | 只收錄已授權外部 read-only raw/hash；缺→OUT_OF_SCOPE/HOLD | 不在 AES 重建 R13/Broker BoR |

> 重要衝突：r4 §09.4 另有一套自標 `UNVERIFIED_PORT_MAPPING / SWOF_OFF` 的作者候選命名，
> 與官方 DOC-14 CH29 表不一致；本矩陣只採官方表，另一套禁實作（U3-C45）。
> `SWOF_OFF` 為基線；S1/S2 零依賴，S3/S4 才逐 port optional。

## 6. R3 17 技術區塊 → AES / 外部工具

| # | 區塊 | R3 原選 | Phase 2 升級裁決 |
|---:|---|---|---|
| 01 | Native Agent Host | Hermes 0.22.5→0.23.1 design pin | **AES/Native Codex-first**；Hermes optional UI; Host probe 六分 |
| 02 | Coding Executor | Codex CLI/SDK | 保留 bounded executor；AES Grant/Lease/WriteSet/worktree |
| 03 | Spec/PI/PD | SBL PIPD + OpenSpec | 保留 SBL canonical；AES Blueprint/CKRS；OpenSpec author view |
| 04 | Skill/TDD | pytest/Hypothesis/Ruff/Superpowers | 保留 adapter/test runner；AES Verification JIT；不自簽 R16 |
| 05 | Language/Schema | Python/Pydantic/JSON Schema/uv | 保留+pin；AES scripts stdlib；不改 Windows/XQ ABI |
| 06 | Local State | SQLite/FTS5/WAL | 保留 local store/FTS；AES state.db+ CKRS ledger；不建第二 canonical queue |
| 07 | PIT Analytics | DuckDB/Parquet/Arrow | 保留；不私升 DuckDB2 格式；rights/PIT不變 |
| 08 | Numeric/ETL | NumPy/SciPy/pandas/Polars/TA-Lib | 保留 conditional；MethodVariant/Oracle不變 |
| 09 | Experiment | FAR/AMSE/TrialRegistry + MLflow/Qlib | 保留原 Trial 義務；MLflow/Qlib 條件式，ECP HARD 不私降；CKRS evidence |
| 10 | Knowledge | SWNDF + FTS5/BM25 | **CKRS exact-lexical + locator/evidence + QMD optional**；SWNDF 不再硬基座 |
| 11 | UX/Chart | Hermes SDK/Lightweight Charts/Streamlit | Hermes optional；read-only WorkSurface/report；需真 Host/UX probe |
| 12 | GitHub CI | Actions + lockfiles | 保留 deterministic CI evidence；CI≠R16 |
| 13 | Agentic CI | gh-aw optional triage | 非 critical path；不 merge/release/擴權 |
| 14 | XQ/XS/FDA | Fabric FDA Router/Lease/7 slots | 保留唯一 FDA Router；AES 不取代；真 host 需 probe |
| 15 | Risk/Finance | R02/R09/R00/R13 | 100% 保留；AES 只讀 evidence |
| 16 | Observability/SRE | Journal+OTel | AES EffectAttempt/Delegation/KC receipts；OTel optional carrier |
| 17 | Supply/Scale | GitHub/SLSA/OpenSSF, no K8s/Redis default | AES TRC + provenance/license；Temporal/Restate 只在 measured gap 單獨試點 |

## 7. WnM / B → AES/CKRS/Native Codex

- `WnM` = R3 唯一 W 聚合主包：Wave FUO、Requirement Coverage/OriginalID/NEG/oracle、DAG/ReadySet、
  Batch Registry、Owner/Receiver、Stop/Resume/UNKNOWN、Rollback（方案 L365-L397）。
- `B` = bounded control card：單一 FUO/outcome ∩ Owner/Effect/Permission/WriteSet/Repo/Oracle/Recovery；
  最小 ReadSet = 當前 B + WM Parent Slice + Pinned SourceSlice + 真 repo/host readback；
  2k–4k tokens 只是非強制初始目標，不可截斷 Rights/R09/Permission/TQAEP/Rollback（U3-C52）。
- AES mapping：PlanRevision 的 W-group tasks + DispatchTicket per B + ExecutionGrant/Lease per B +
  EffectAttempt/UNKNOWN reconcile + LaneMatrix disjoint scope；CKRS O0-O8 dependency DAG nodes;
  Native Codex 是唯一 scheduler，不建第二 queue/daemon（U3-C69）。
- W PASS 仍需：all required B + W Integration Oracle + original Checker/Receiver/Publisher；
  `all_batches_done=true` 不是 W PASS（方案 L397；U3-C53）。

## 8. 升級後必要檢查清單（Fail-Closed）

1. `FHS_OFF/GENIE_OFF/SWOF_OFF`：SQS legal READ/DRAFT/Replay/PH01 必須仍能運作。
2. 任一 SWOF port 移除/ProviderOFF 不得使 SQS core/FSDT/R09 失效。
3. 缺原始 Owner/Reader/Repo/ACL/Permission/Checker → 只停 affected B/effect，不禁合法 READ/DRAFT。
4. 缺 `WnM` coverage/OriginalID/NEG/Oracle → TRACE_HOLD。
5. 無真 `HEAD/HostID/PolicyEpoch`、`grant`、`Lease` 或 stale plan → DENY。
6. `UNKNOWN` effect → 原 world reader reconcile，不盲重試；重試政策只因 `NOT_APPLIED` 且有效准入。
7. 任何 external tool（OpenSpec/Temporal/MLflow/DuckDB/Hypothesis…）未 pin/license/probe/consumer/
   ProviderOFF/rollback → NOT_ADMITTED，不可寫 WAS qualified。
8. AES loop audit packaged `FAIL_CLOSED` 維持；AES/CKRS receipts 全部 `TEST_ENV_ONLY`。
