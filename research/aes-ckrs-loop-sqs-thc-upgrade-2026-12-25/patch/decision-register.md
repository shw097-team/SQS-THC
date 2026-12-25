# Phase-2 Decision / HOLD Register

> 所有狀態為本研究 Proposal；不代 Owner 簽決策。來源：R3 方案 CR-01..18、
R3 r4 CR/HOLD、Phase1 DR-01..10、本研究新升級衝突。

| ID | 決策/缺口 | 誰需裁決/需要什麼證據 | 建議 | 狀態 |
|---|---|---|---|---|
| SST-CR-01 | BL-01S 是正式 Baseline 還是 Proposed Phase Gate？ | Original Product Domain Owner、正式版本/Reader | 保持 `BL-01S-PROPOSED`，不要先改 README/交易授權 | OPEN |
| SST-CR-02 | PH01–04 與舊 PH-00–06 / 37–43 WP 的 requirement crosswalk | 原 Program/章 Owner，逐 OriginalID/SourceSHA | 先建立精確 crosswalk，不得以同名 W0 對接 | OPEN |
| SST-CR-03 | `WnM` 作為唯一 Wave Contract 是否被原 Reader 接收？ | SBL/PIPD Writer + ECP/TQAEP Reader | 先維持 author-side WmM preview；不取代 Canonical | OPEN |
| SST-CR-04 | `B` Sidecar schema/version 與原 PIPD @2 對接 | 原 PIPD Reader/SBL Owner | schema 需 versioned/sidecar；禁第二 compiler | OPEN |
| SST-CR-05 | FHS PH00 F0-F3/S1-S5 的能力/Consumer ACK | 原 FHS Producer/Consumer Owner；真 ABI/Repo | FHS 未證前以 AES Foundation contracts 替代；`FHS_PORT_UNBOUND` | OPEN/REPLACED_BY_AES_PROPOSAL |
| SST-CR-06 | Hermes v0.23.1 Windows install/load/actual served | Host Reader/OS Principal | AES-native first；Hermes optional UI；需六分狀態實測 | HOST_PENDING |
| SST-CR-07 | advanced-delegation plugin 是否必要/可隔離 | Runtime/Security Owner/Plugin Reader | 不預設安裝；有 Need 才試 | OPEN |
| SST-CR-08 | Kanban Worker/Swarm crash/resume | 原 Host/Runner 真 Prompt/Request/Response | 先單 worker；量測後才平行 | RUNTIME_UNVERIFIED |
| SST-CR-09 | Codex 對真 Repo HEAD/AGENTS/WriteSet/ECP 的適用性 | 原 Repo/HGK Owner/Runner | 真 repo late bind，AES Grant/Lease 驗證 | REPO_UNBOUND |
| SST-CR-10 | 原 R16/R18 何時對新 Candidate 出有效收據 | 原 R16/R18 受保護 Principal | 本研究不能宣告；保留外部獨立 gate | INDEPENDENT_NOT_GRANTED |
| SST-CR-11 | ICT Object 35 vs 34+1 RouteBackRecord | 原 ICT Method Owner/Reader | 保持 34 upstream +1 owner-pending candidate | SEMANTIC_DIFF_OPEN |
| SST-CR-12 | DOC-17 HARD/Requiredness 與工具降階衝突 | 原 R17/領域 Owner | MLflow/Qlib 等 HOLD_AFFECTED_HARD，不私降 | REQUIREDNESS_HOLD |
| SST-CR-13 | 34 Legacy PI/PD 採用/Archive 時點 | Legacy/SBL Reader，Shadow/Parity | 先 Shadow/Parity，不提前 Archive | LEGACY_NOT_ARCHIVED |
| SST-CR-14 | 37/43 WP 與 R3 WnM/B mapping | 原 Program/WP Owner | 多對多 crosswalk；不可字串對號 | WORK_ID_CROSSWALK_PENDING |
| SST-CR-15 | PH01 非工程 UX/合法金融 E2E 真可重開 | UX/Finance Owners，Raw 操作證據 | Pilot 前先合格 host/rights；否則 REPLAY_ONLY | UX_FINANCE_E2E_NOT_RUN |
| SST-CR-16 | PH02 XQ/XS 7 slots 當期 Build/SKU/Lease | 原 Fabric FDA/XQ Reader | XQ 可另 HOLD，不連坐 S2-CORE | XQ_SCOPED_HOLD |
| SST-CR-17 | PH03 SWOF Producer ABI/ON-OFF 增益 | 原 Producer/SQS Consumer/OOS | 先 SWOF_OFF 基線；未有增益不宣 S3 | SHARED_PARITY_PENDING |
| SST-CR-18 | PH04 Full 與 Broker Live 分離 | R09/R00/R13/R18/Broker | 永久分帳；本研究 FIN_ORDER=DENY | LIVE_SEPARATE_DENY |
| U-DR-01 | AES 是否正式成為研究/工程控制面（HGK sole governance 不變） | Owner/HGK ChangeSet + scoped WorkOrder | 建議採納 AES-first 作為研究/工程控制；不取代 HGK/金融 | OPEN_OWNER_ADR |
| U-DR-02 | Hermes 的角色/目標版本 | Owner/Host Reader；v0.22.5/0.23.1 實況 | 定 AES Native-first；Hermes 只 optional UI;必須六分實測 | HOST_PENDING |
| U-DR-03 | FHS S1–S5 與七根正交 mapping/資料結構 | FHS 原 Owner + SQS Original Reader | 兩軸各自保留，禁止互換；逐 B Consumer Map | MAPPING_OWNER_REVIEW |
| U-DR-04 | FiveClocks alias/欄位 | FSDT/ECP Owner | DOC-06 canonical 為候選；R3 aliases 需 explicit mapping，未知 fail-closed | OPEN_SCHEMA_ALIAS |
| U-DR-05 | R4 SWOF §09.4 vs §3.16 官方 8 Port mapping | R3/SWOF/SQS Owner | 以 PIPD DOC-14 官方表為 only candidate；另一套禁實作 | CONFLICT_HOLD |
| U-DR-06 | MLflow/Qlib/OTel Requiredness | 原 ECP/R17 Owner | `HOLD_AFFECTED_HARD`，不可私降 OPTIONAL | REQUIREDNESS_HOLD |
| U-DR-07 | SBL `integrations/pipd/` claim vs 本地 PIPD | 真 SBL repo/HGK/Owner | 真 repo late-bind；AES Blueprint Compiler 不冒 Canonical | REPO_UNBOUND |
| U-DR-08 | `AES loop audit` FAIL_CLOSED / TRC live receipt | AES release bundle/環境 Owner | 重掛完整 release bundle 或明示無法 pass；不造 receipt | BLOCKED_PACKAGED_EVIDENCE |
| U-DR-09 | 外部工具 OpenSpec/Temporal/MLflow/DuckDB/Arrow/SQLite/pytest/Hypothesis admission | AES TRC/SBB + 原 Need/Owner | 逐一 pin/license/probe/consumer/ProviderOFF/rollback | NOT_ADMITTED |
| U-DR-10 | 真 Repo/Host/Windows/XQ/市場 rights/Broker facts | Owner/Repo/Host/Data/Broker | 全部 OUT_OF_SCOPE/HOLD；不宣 production/live | BLOCKED_OUT_OF_SCOPE |
| U-DR-11 | r4 L29 稱 FHS/GENIE bytes 可本地重算 SHA vs r4 L6349 CR19 稱 bytes 無法本地 SHA 核對 | Original Source/Attachment Owner + Original Reader | 以 CR19 為保守預設；未取得原 bytes 前不得宣稱 SHA 已核；保留矛盾 | CONFLICT_HOLD |
| U-DR-12 | SBL U04 source-writer cutover claim 是否等於 34 Legacy PI/PD 已遷 | SBL/PIPD Owner + Legacy Reader | 只承認 source-writer 文件 claim；34 Legacy 仍須 Shadow/Parity/Owner Adoption；不得提前 archive | LEGACY_SCOPE_UNVERIFIED |
