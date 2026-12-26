# SWOF / FHS → AES 1.0.0 全棧／全內鏈取代矩陣（Phase 3 全域版）

> 研究提案，非 Owner 核准，不是 runtime/host/finance 許可。
> **INFERENCE LABEL**：本輪 680 檔（含 R3 65 檔與 R5 82 檔）全文關鍵詞中，
> `AES`、`CKRS`、`PA-ASES` 在 R3/R5 均為 **0**；`SWOF/FHS→AES` 是 Phase 2/3 的工程推論，
> 不是來源文件或 Owner 已作決議（`lanes/l3-upgrade-evolution/lane-report.md` §5、§7.2）。
> 來源文件最高宣稱皆為 `AUTHOR_DESIGN_ONLY` / `SOURCE_BASED_DESIGN_ANALYSIS_ONLY`。

## 1. 不可被 AES 取代的原權威

| 不可取代 | 原權威 | AES/CKRS 邊界 |
|---|---|---|
| Financial Contract Kernel | `src/kernel/fsdt`、R02/R09/R00/R13 | AES 只讀 evidence/handoff；不生成／改寫 RiskAuthorization、HumanApproval、BrokerFact |
| 時間/PIT | `temporal`、FiveClocks、TWSE/TPEx RuleSnapshot | CKRS LOCATOR/日期不取代因果時鐘；look-ahead/unknown/rights fail closed |
| PIPD Canonical Writer | R3/R5 所稱原 SBL `integrations/pipd/`（真 repo/owner 未綁） | AES Blueprint Compiler/CKRS/Plan 是 view/evidence，不是 second canonical PI/PD |
| 獨立 Checker/Publisher | 原 R16/R18（含 HGK/Receiver） | AES acceptance/reviewer/manifest 只 local structural；不可自簽 R16/R18 |
| 正式治理/Issuer | HG-KSEOS / 原 Issuer/PolicyEpoch | AES activation/grant 是研究/工程控制 local receipt；不能取代 HGK Issuer/Grant |
| 外部世界事實 | R13 Broker Book of Record、XQ/FDA Build/SKU/Lease | 本研究無真 Broker/XQ host；GUI ACK、Paper、模擬不得作 BrokerFill |
| 實盤下單 | R09+R00+R13+原金融 ECP | `FIN_ORDER=DENY`；Live 另案 |

（依據：`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1250-L1258`；
R5 SST 11-21 frontmatter `R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31`；
`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L368-L402`。）

## 2. FHS 五 Typed Seam → AES/CKRS 內鏈

| FHS seam（R3 方案 §04.3 / R5 L1 §11.2） | 原作用 | AES/CKRS 取代承載 | 保留／負例 |
|---|---|---|---|
| S1 Source/Intent/Profile→PI | SourceSHA/Goal→Canonical PI | AES GoalCard/GoalBinding + CKRS brief/OutcomeContract/ResearchHandoff；Blueprint Compiler view | 不由 AES 自簽 PI；缺 SourceSHA/Owner→HOLD |
| S2 PI→PD/ECP/TQAEP | Repo late bind/Effect/Oracle/Consumer | AES PlanRevision/LaneMatrix/HostReceipt/ExecutionGrant/Lease/EffectAttempt；FDE Assure | 真 repo/ACL/Reader 未綁→REPO_UNBOUND；AES 不作 PIPD writer |
| S3 PLAN/Policy→HGK Admission | WorkID/Subject/Scope/PolicyEpoch | AES activation/host receipt/scope proof + read-only handoff；HGK 原 Issuer 外部保留 | AES activation≠HGK grant；缺 origin issuer→HOLD |
| S4 HGK Work→Runtime→World | WorkOrder→Hermes/Codex→WorldRaw | Native Codex scheduler + DispatchTicket + DelegationReceipt + EffectAttempt + repo readback | Hermes optional UI；UNKNOWN 不重試；R13 不在本研究範圍 |
| S5 Raw/Oracle→Checker/Publisher | Batch Evidence→WM Closure→PH | CKRS evidence/challenge/report-audit + AES reviewer/acceptance/DeliveryManifest | 原 R16/R18 不由 AES 自簽；CI/self-review 非 checker |

> R5 L1 §11.2 仍保留 `SW-01..08`、FHS 五 Seam、GENIE read-only consumer 三者分開；
> R5 SST 11-21 進一步以「FHS 七根退出圖、`GENIE_OFF + FHS_GENERAL_OFF + SWOF_OFF` 下
> SQS 仍可用」為設計命題（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`；
`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L334-L367`），
但仍只是作者端設計，不是原 Owner 核准。

## 3. FHS 七個影響根（Phase 1）→ AES full-inner-chain

| 七根 | 原需求／影響 | AES 取代 | 必要回執／負例 |
|---|---|---|---|
| startup | Host/Profile/初始化與能力啟動 | Native Codex Goal + AES GoalBinding + CKRS brief | 缺 Host→HOST_PENDING；不得阻合法 READ/DRAFT |
| build | Git/Python/工具鏈/版本 | Python stdlib 優先 + AES TRC（8 mandatory）/ pin/probe/consumer/rollback | packaged loop audit `FAIL_CLOSED` 保留；不得造 TRC/EDL/FSOC |
| CI | 工程驗證／自動化 | Verification JIT + Acceptance/ReviewerReceipt + CKRS report-audit/manifest verify | CI green/self-check≠R16/R18；hash/tag 非世界真理 |
| profile | Agent 角色/Profile/責任 | AES LaneMatrix + bounded subagents + disjoint worktrees；只 local structural | Profile `risk`≠R09；越 scope→DENY；同模型≠組織獨立 |
| runtime | 執行／排程／狀態 | Native Codex scheduler + AES state.db ledger + CKRS O0–O8 動態 DAG | 第二 scheduler/queue/daemon、UNKNOWN 盲重試→DENY |
| GENIE | 共享能力/WorkSurface | CKRS read-only evidence + optional projection adapter | 不得為硬依賴；ProviderOFF 仍 SQS core；GENIE 版本/ABI 未證 |
| DEV-admission | WorkOrder/寫入/效果准入 | PlanRevision + ExecutionGrant/Lease + EffectAttempt/readback | 無 grant/stale plan/未授權寫入→DENY；不宣 host attestation |

> R5 L1 §12 / SST §05 也將七根稱影響域而非七個新服務，且 SST 11-21 明列退出圖；
> 五 Seam 與七根是正交軸，無同 Scope 映射，不得說「五 Seam 證明七根」或反之
> （`lanes/l3-upgrade-evolution/lane-report.md` §7.2；`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L68`）。

## 4. SWOF 八 Shared Ports → AES/CKRS read-only envelope

SWOF `SW-01..08` 是未證的 read-only Port 候選；原 ABI 未得，官方表與 r4 §09.4 候選命名衝突，
本矩陣只採「read-only 契約／無金融授權」語義，所有 Port 在 `SWOF_OFF` 回退。Phase 2 的逐 Port
對應（FinancialDecisionProjection、CapabilityResultEnvelope、BoundedTaskExchange、RiskSummaryProjection、
ScreenObservationEnvelope、DomainOracleProjection、ContractHandoffEnvelope、ExternalFactProjection）
保留為 `R0_PHASE2_BASELINE/replacement/sw-of-fhs-to-aes-upgrade-matrix.md`；本輪新增的約束是：

- **R5 L1 §11.1 / SST §07 仍判 `SWOF_ABI_UNBOUND`**：沒有原 Producer schema/owner/rights，不得啟用；
- SWOF Port 任一條目不得成為第二金融、風控、券商、WorkOrder 或 Queue 寫入者；
- Phase 3 master table 以 `D-07`/`D-14`/`X-21` 保留 Port 語義，將研究/工程證據映射到
  CKRS evidence/report/manifest 與 AES Grant/Effect/readback；
- 任何 `SWOF_ON` 必須先有同 Dataset/PIT/Rights/OOS/Cost 的 ON/OFF parity 與 Owner/Reader ACK，
  否則只保留 `SWOF_OFF`（`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L334-L367`；
  `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1250-L1258`）。

## 5. 17 技術區塊 → AES / 已查核外部工具

R3/R5 技術選型與 R5 SST 11-21 §06 的 17 區完整外部技術清冊見
`deliverables/external_technology_integration.tsv`（22 列）與
`deliverables/external_technology_registry_440.tsv`（440 個來源身份）。

| 技術域 | 最新來源候選／限制 | Phase 2/3 取代裁決 |
|---|---|---|
| Native Agent Host | Hermes v0.22.5→v0.23.1→**v0.23.2**（R5 SST 11-21）；HOST_PENDING | AES 1.0.0 + Native Codex 為主研究/工程控制；Hermes 只在真 Windows Host probe 合格後 optional UI；不建第二 AgentOS |
| Coding/Spec/PIPD | SBL `integrations/pipd`（claim）、Codex、OpenSpec v2.1.1→fresh web v2.4.2、Spec Kit v1.4.3 | 保留原 SBL writer/Codex bounded；AES/CKRS/OpenSpec 只 view/evidence；不建第二 canonical |
| Test/Skills/CI | unittest、pytest、Hypothesis、Ruff、Superpowers v7.0.2、gstack v1.102.1.0、GitHub Actions/lockfiles | 保留作 test/fixture/verification helpers；不能取代 R16；CI green≠R18 |
| Schema/Local/Data | Python 3.11、Pydantic、JSON Schema、SQLite WAL/FTS5、DuckDB/Parquet/Arrow、NumPy/SciPy/Polars/pandas | 重用/pin；local-first；不預設升格式/第二 DB；fresh web docs 只支持官方能力存在，不是安裝/合格 |
| Research/Quant | FAR/AMSE/TrialRegistry、MLflow/Qlib（ECP HARD vs DOC17 RESEARCH_ONLY → HOLD）、skfolio/MAPIE/PyOD/pyextremes、vectorbt/NautilusTrader | 只作 candidate/reference/Research-only；不得以研究輸出升 Active/RiskAuthorization；HARD 不私降 |
| Knowledge/RAG | SWNDF、FTS5/BM25、QMD optional、pgvector/Qdrant/Neo4j/GraphRAG | 以 SQLite/FTS5 + CKRS exact-lexical/locator/evidence 為先；Graph/Vector 只 Recall Need 試點；RAG 不改 SSOT |
| UX/FDA/XQ | Hermes Desktop、12 WorkSurface/UX V01–V12、Fabric FDA Router/Lease、7 slots、pywinauto/UIA 研究候選 | 保留唯一 FDA Router；圖表/UI/報告是 projection；Live broker_submit 永久 DENY；GUI ACK≠BrokerFill |
| SRE/Supply/Scale | 原 Journal/Incident/LastGood、OTel/Prometheus/Grafana/Langfuse/Arize、SBOM/SLSA/Sigstore/OpenSSF、K8s/Redis/Kafka/Temporal/Restate | local-first；只在量測 Need 與原 Owner 下單獨試點；不建第二 scheduler/queue/DB；來源 Requiredness 保留 |

## 6. WnM / B / PH → AES/CKRS/Native Codex

- R5 L1 §16 定 `PH00`（非 Edition）+ `PH01–PH04`、24 Canonical WaveID、變動 B、Hard/Soft/Conditional DAG；
  R5 SST 11-21 保留 92 DOC/81 H1/24 W，Q01–Q03 pending、H01–H12 hold、
  `legacy_supersession SUPERSESSION_PENDING`、`FIN_ORDER=DENY`。
- AES 對應：PlanRevision 的 W-group tasks + DispatchTicket per B + ExecutionGrant/LaneLease per B +
  EffectAttempt/UNKNOWN reconcile + LaneMatrix disjoint scope；CKRS O0–O8 是研究 DAG；
  Native Codex 是唯一 scheduler，不建第二 queue/daemon。
- W PASS 仍需 all required B + W Integration Oracle + 原 Checker/Receiver/Publisher；
  `all_batches_done=true` 不構成 W 正式合格；80 vs 83 B 作者字面 CR 保留，不硬鎖 B 數。

（依據：`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PLP/藍圖/SWOF_SQS-THC_PLP_藍圖_r2.md:L1848-L1937`；
`R5_LEGACY_ARCHIVE/SWOF_SQS-THC_PIPD-LS-PKG/藍圖/SST_PLP_藍圖_2026-11-21_r2_HIGH_RETENTION_AUDIT_PATCHED.md:L20-L31`；
`R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_全域產品技術能力域_鑑定報告.md:L1250-L1258`。）

## 7. 升級後 Fail-Closed 檢查清單

1. `FHS_GENERAL_OFF/GENIE_OFF/SWOF_OFF`：SQS 合法 READ/DRAFT/Replay/PH01 仍能運作。
2. 任一 SWOF port 移除/ProviderOFF 不得使 SQS core/FSDT/R09 失效。
3. 缺原 Owner/Reader/Repo/ACL/Permission/Checker → 只停 affected B/effect，不禁合法 READ/DRAFT。
4. 缺 `WnM` coverage/OriginalID/NEG/Oracle 或 B 空/散 atom → TRACE_HOLD。
5. 無真 `HEAD/HostID/PolicyEpoch`、Grant、Lease 或 stale plan → DENY。
6. UNKNOWN effect → 原 WorldReader reconcile；只可在 NOT_APPLIED+有效准入後一次重試。
7. 任何 external tool（OpenSpec/Temporal/MLflow/DuckDB/Hypothesis 等）未 pin/license/probe/consumer/
   ProviderOFF/rollback → NOT_ADMITTED，不得寫 qualified。
8. R4 專業文獻（Taleb/AQT/TW-ICT/ICT&SMC/XQ&XS）未經 SQS Owner/Reader CR → 只能 reference/method donor；
   全文無 SWOF/FHS/SQS-THC 連結，不能宣 lineage/相容性。
9. AES `loop audit` packaged `FAIL_CLOSED` 保留；所有 AES/CKRS local receipts 仍 `TEST_ENV_ONLY`、
   `host_authenticity_verified=false`。
