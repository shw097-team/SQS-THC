# Reverse Audit / 反證與聲稱上限（Phase 2 升級版）

## 1. Claim-ceiling 反查

| 可能被過度宣稱的主張 | 反證 | 處置 |
|---|---|---|
| 「SWOF/FHS 已是可行基座/已實作」 | R3 4stage L23-L31：FHS `effect_permission=NONE`/導航、`source_state=PROPOSED_NOT_OWNER_RATIFIED`、SWOF W1–W5 尚未派發；R3 r4 L11-L18 `AUTHOR_DESIGN_ONLY`、`native_host NOT_PROBED` | 拒絕；只以 design obligation / 未證基座處理，需求改由 AES 全棧/全內鏈或有據外部工具承擔 |
| 「AES/CKRS 已被 R3 三來源採納」 | R3 65 檔關鍵詞 `AES=0`、`CKRS=0`、`PA-ASES=0`、`七根=0` | 明確標為 Phase 2 INFERENCE/CROSSWALK，需 Owner CR；不得說成 R3 決議 |
| 「R3 r4 方案已通過 Owner/Reader/Checker/Release」 | r4 L11-L18 `claim_ceiling: AUTHOR_DESIGN_ONLY`、`original_reader_ack: NOT_OBSERVED`、`original_t4_t5: HOLD`、`native_host: NOT_PROBED`、`independent_checker: NOT_RUN`、`release: NOT_GRANTED`、`financial_order: DENY_UNLESS_SEPARATE_ORIGINAL_AUTHORIZATION`；scheme L7-L16 同級自限；4stage L6-L7 `FAIL-CLOSED / HOST_PENDING / OWNER_PENDING / INDEPENDENT_CHECKER_PENDING` | claim-level VERIFIED 僅證明「文件自限」；不得升格為任何核准/runtime |
| 「SQS-THC 已經 runtime/paper/shadow/live」 | Phase 1 所讀 R1 DOC-00/12 為 `runtime/paper/shadow NOT_RUN`、live `BLOCKED`、NRTV `NOT_RUN`；本輪無任何 runtime 測試 | 只到文件/設計與 local research receipts，不作 runtime/live 宣稱 |
| 「AES loop audit PASS」 | packaged runtime 在本 session 重跑如實保存（`control/receipts/aes-loop-audit.json`）；Phase 1 為 `FAIL_CLOSED`（TRC/JIT/EDL/FSOC evidence 缺） | 保留失敗/缺口，不假造 TRC/JIT/EDL/FSOC 證據；改以 CKRS O0–O8 可執行研究 DAG + AES local receipts 呈報 |
| 「664 檔全部語義深讀」 | 281,383,013 bytes / 2,001,566 lines；本次是全量 metadata/hash/keyword inventory + 12 ledgers + 3 深讀 lanes + verifier 抽樣 | 明確標示非逐行語義覆蓋；heuristic coverage 1.0 不是 reading proof |
| 「CKRS 兩個 material claims VERIFIED 等於全部主張已驗證」 | `ckrs/verification/verification-summary.json` 的 2 個 claim 各自 claim-level `VERIFIED`，但頂層 `research_status=BLOCKED`、`status_reason=NO_BOOKABLE_EVIDENCE`（coverage 通道空） | 只呈報兩個 claim 的 provenance/independence/quote-bound/challenge 四軸，不擴大解讀 |
| 「AES 取代全部 SQS-THC」 | SQS 金融唯一 writer `src/kernel/fsdt`；原 R02/R09/R00/R13/R16/R18；PIT/Rights/RuleSnapshot；`FIN_ORDER=DENY` | 拒絕；AES 只取代 SWOF/FHS 工程基座/控制面需求，金融真相與 HGK/原 Reader 保留 |
| 「AES/CKRS 已 qualification 外部工具」 | 本 session `web_search` 只回傳 OpenSpec/Temporal/MLflow 3 主題；其餘為 R3-secondary official URL；`GAP-WEB-01` | 不宣稱工具已安裝、license-cleared、SBOM/CVE 合格或 Windows/runtime qualified |
| 「同一模型多角色/verifier 等於獨立審查」 | `l4-verifier` 是同模型內部 verifier lane；AES local receipts `TEST_ENV_ONLY`、`host_authenticity_verified=false` | 只稱內部 verifier；非外部 R16/R18、非人類簽章、非 host attestation |
| 「WnM→B 是第二 scheduler/第二 PIPD」 | R3 方案與 r4 要求 B 為 bounded 執行包、W 為唯一聚合主包；不建第二 Compiler/Issuer/Checker/scheduler | 在 AES 中對應 PlanRevision/phase + bounded task + LaneLease/Grant + CKRS dynamic DAG slice；Native Codex 仍唯一 scheduler |

## 2. 實際執行的反查（非 vacuous）

1. `C-P2-01-r3-author-design-only`：`evidence-challenge` query `release: GRANTED` 對
   3 個不同檔案（r4 L11 / scheme L8 / 4stage L6）逐行 literal 掃描，結果
   `RESISTED`、0 match；receipt `ckrs/verification/p2-release-ceiling/challenge-query-fbf72339bf05ee7e.json`。
2. `C-P2-02-five-narrow-waists-listed`：`evidence-challenge` query
   `五對五是微服務拓撲` 對 3 個不同檔案（r4 L126 / scheme L156 / 4stage L63）掃描，
   結果 `RESISTED`、0 match；receipt
   `ckrs/verification/p2-five-narrow-waists/challenge-query-a3bc7b12f3d1ae06.json`。
3. 兩個 challenge 的 `tested_candidates=3`、`vacuous=false`、`challenge_executed=true`。
   這只是局部 literal 反查，不證明 664 檔全語料不存在任何反例。

## 3. 開放衝突與 Owner/TT 決策（保留 HOLD）

1. C-P2-01/02 只證明 R3 自限與五窄腰有列；五窄腰 exact schema / Stage acceptance
   仍待原 DOC-03 Owner 確認。
2. FiveClocks alias 兩套欄位（R3 r4 `event_at/observed_at/available_at/known_at/
   decision_as_of` vs Phase 1 FSDT DOC-06 `event_time/observed_at/
   technical_ready_at/authorized_available_at/decision_time`）未關閉，AES adapter
   必須 explicit mapping，不得猜。
3. FHS 五 Typed Seam（S1–S5）與 Phase 1 七根（startup/build/CI/profile/runtime/
   GENIE/DEV-admission）是正交軸，不得同名互換；同一 S1/S2 也不同於產品 Stage。
4. FHS 五 Seam 與 SWOF 八 Ports 的 payload/owner/rights/Consumer ACK 尚未有真
   repo/host late binding；命名不一致（r4 §3.16 vs §09.4 UNVERIFIED_PORT_MAPPING）保留。
5. MLflow/Qlib ECP HARD vs TOOL54 EVAL_ONLY、`BASE18×TOOL54=972` 候選組合、ICT 34/35
   缺口、SST-CR-01..18 未決，全部保留，不私降/不補空。
6. SBL `integrations/pipd/` 只是 R3 文件 claim，本地未綁 SBL repo；SBL U04 cutover
   範圍有限，不代表 34 Legacy 已遷。
7. AES packaged runtime `loop audit` 缺件如何 remediate 需正式 Owner/工程處置；
   不得以本研究 local receipts 假稱 PASS。
8. 外部工具 fresh web 覆蓋不完整（僅 3 主題），其餘為 R3-secondary；`GAP-WEB-01` 保留。

## 4. Verifier 與收斂

- Fresh `l4-verifier` 報告：`lanes/l4-verifier/verifier-report.md`（同模型內部
  verifier，非同組織/不同模型獨立認證）。
- P0/P1 findings 之處置與本 reverse audit 的更新記於
  `lanes/l4-verifier/verifier-report.md` 與 `patch/decision-register.md`；
  未關閉項目不得在後續報告中被寫成 PASS。
