# Fresh Verifier Rereview — Phase 4 P1／P2 Closure

> **Lane**：`l4-verifier`（read-only rereview）  
> **Reviewed Main**：`C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-oss-reuse-2026-12-26`  
> **Verdict**：`PASS_WITH_FINDINGS`  
> **目前開啟的 P0／P1／P2**：`P0_COUNT=0`、open P1 = 0、open P2 = 0  
> **保留項目**：多個 CKRS／AES 下游收據與 GitHub readback 尚未生成（downstream pending，不算 failure）；web raw per-call payload 不可重放（已明示 limitation）。

## 1. Rereview Scope

本輪只重新核對前次 verifier 指出的問題與 Main 已宣稱修正的檔案，不重做整份 Phase 4 研究：

1. 檢查 Main `control/` 與 `control/receipts/` 的當前收據存在性，特別是 `plan-import.json`、`state.db`、`host-receipt.json`、`aes-loop-audit.json`；並讀取 `aes-loop-audit.json` 確認失敗封閉狀態沒有被改寫成 PASS。
2. 檢查 `replacement/sw-of-fhs-to-aes-phase4-matrix.md` 是否由只有 addendum 擴充為實質替代矩陣，並核對 FHS 五 Seam、七個影響根、SWOF 八 Ports、17 技術區塊、WnM／B／PH、Fail-Closed 檢查與 Phase 4 對映等實質章節。
3. 檢查 `deliverables/external_candidates.tsv` 與 `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.json` 的 61 列是否全部新增逐列 `adoption_status=HOLD_NOT_INSTALLED_NEED_FITGAP`，且 TSV／JSON 逐列一致、summary 同步、原決策母數未漂移。
4. 重讀 `ckrs/report-audit.json`、比對 `ckrs/research-report.md` SHA／bytes／lines、`evidence/locator-validation.json` 與 `ckrs/source-manifest.json`，確認 13 dimensions、strict coverage、0 invalid locator 與來源 manifest 仍成立。
5. 檢查 `tools/external-tool-evidence-phase4.md` 與 `tools/web-evidence-phase4.json` 是否如實記載 raw per-call payload 不可重放的 limitation；不把摘要觀察升格為可重放或獨立稽核證據。

本輪沒有修改 Main、來源 corpus 或其他 lane 檔案。

## 2. P0／P1／P2 Closure Table

| Finding | 前次級別 | 本輪實際核對結果 | 狀態 | 殘留／備註 |
|---|---:|---|---|---|
| P1#1：Main 缺少被宣稱保留的 AES／GitHub 收據 | P1 | 已存在：`control/receipts/plan-import.json`（10,361 bytes）、`control/state.db`（192,512 bytes）、`control/host-receipt.json`（3,709 bytes）、`control/receipts/aes-loop-audit.json`（1,148 bytes）。`aes-loop-audit.json` 內容為 `ok=false`、`status=FAIL_CLOSED`、`can_accept_mission=false`，六個檢查 DOP／RCC／TRC／JIT／EDL／FSOC 均為 false，errors 保留六項缺件，`claim_ceiling=TEST_ENV_ONLY`、`host_authenticity_verified=false`。 | **CLOSED（current scope）** | 其餘 `ckrs-v050-binding.json`、`activation.json`、grant／verify、acceptance／delivery manifest 與 GitHub readback 屬 CKRS O6–O8 與 push 後下游步驟，依本次 instruction 列為 downstream pending，**不算 failure**。 |
| P1#2：replacement 檔只有 addendum、無實質矩陣 | P1 | 檔案現為 11,745 characters、155 行；具實質章節「FHS 五 Typed Seam → AES/CKRS 內鏈」、「FHS 七個影響根 → AES full-inner-chain」、「SWOF 八 Shared Ports → AES/CKRS read-only envelope」、「17 技術區塊 → AES／已查核外部工具」、「WnM/B/PH → AES/CKRS/Native Codex」、「升級後 Fail-Closed 檢查清單」及 Phase 4 來源與總表交叉對映；含 `AES` 37 次、`FHS` 16 次、`SWOF` 34 次。 | **CLOSED** | 無阻斷殘留；保留矩陣內既有未證／不可外包邊界。 |
| P2#1：61 列缺少逐列 `HOLD_NOT_INSTALLED` 狀態欄位 | P2 | `external_candidates.tsv` 與 master JSON 均有 61 列與新欄位 `adoption_status`；兩者 status 聚合均為 61／61 `HOLD_NOT_INSTALLED_NEED_FITGAP`，且 TSV dict list 與 JSON candidate list 完全相等；`adoption_summary.json` 增列 `all_candidates_status=HOLD_NOT_INSTALLED_NEED_FITGAP`。原決策計數仍為 12／16／14／5／12／2＝61。 | **CLOSED** | 無殘留；下游若沿用 schema 應保留此欄不接受默認空值。 |
| P2#2：fresh web evidence 無原始 per-call payload／不可重放 | P2 | `tools/external-tool-evidence-phase4.md` 已新增「重放限制」段落，明示本檔是 session 搜尋摘要紀錄，壓縮後重放環境無法再次取得原始逐次 tool payload／raw replay，只作公開文件存在性補充，不作第三方 audit 或再現實驗證明；`tools/web-evidence-phase4.json` 亦含對應 `Replay limitation`。 | **CLOSED as documented limitation** | Raw per-call payload 不可重放仍是固有限制；文件已不再暗示可重放或可作獨立稽核，不列 failure。 |

### 2.1 Report／locator／manifest 重新核對

- `ckrs/report-audit.json`：`ok=true`、`missing_dimensions=[]`、`errors=[]`、`warnings=[]`、13 個 covered dimensions、source coverage ratio `1.0`；`research-report.md` 重算 SHA-256 與 audit 的 `b0a8e62a7e605f30b0690ddc69cf782061059e48134331382a303df88b88e89a` 相符，bytes 218,648、lines 1112。
- `evidence/locator-validation.json`：`ok=true`，`locator_occurrences=60`、`valid_locator_occurrences=60`、`invalid_count=0`。
- `ckrs/source-manifest.json`：仍為 680 檔、381,159,982 bytes、2,476,689 lines、635 unique SHA、41 duplicate groups、corrected buckets 533／124／23；未見母數漂移。
- 先前已確認的 SWOF／FHS 未證、R3／R5 AES/CKRS literal 0、`src/kernel/fsdt` protected core、MLflow／Qlib `HARD_SOURCE_FITGAP_HOLD`、`FIN_ORDER=DENY` 與 fsdt skeleton float gap 均未被本輪修正反轉。

## 3. Residual Downstream Pending／Limitations

以下不是本輪 failure，而是後續流程尚未到或證據本身的上限：

1. **CKRS O6–O8／AES 後下游收據 pending**：`control/receipts/ckrs-v050-binding.json`、`control/activation.json`、grant／verify 收據、CKRS／AES acceptance summary、CKRS／AES delivery manifests 等目前未生成，需由後續 O6–O8 步驟落地；落地後應再核對 manifest 與 remote readback 的 SHA。
2. **GitHub readback pending**：`control/receipts/github-readback.json` 與最終 remote readback 需在 commit／push 後才能產生；在 push 前不得宣稱遠端已讀回。
3. **Web replay limitation**：raw per-call payload 無法重放；W4-01..03 只作公開文件存在性摘要，不作安裝、license、Host、window probe 或獨立稽核憑證。
4. **Verifier 角色限制**：本 rereview 是同控制環境 fresh verifier，不是 Owner 核准、不是外部 R16／R18、不是 Host attestation；結論只覆蓋本次可讀 Main 檔案狀態。

## 4. Final Rereview Verdict

**Verdict：`PASS_WITH_FINDINGS`。**

先前兩項 P1 與兩項 P2 均已在當前 rereview 範圍關閉：current receipts 與 `FAIL_CLOSED` loop audit 實際存在，replacement 已擴為實質矩陣，61 列 adoption status 已逐列落地且 TSV／JSON 一致，web replay limitation 已明示。剩餘的 CKRS/AES delivery 下游收據與 GitHub readback 明確列為 downstream pending，不列 failure；raw web payload 不可重放列為已揭露 limitation。無新增 P0，無目前仍需 Main 修正的 P1／P2；故以 `PASS_WITH_FINDINGS` 收斂。
