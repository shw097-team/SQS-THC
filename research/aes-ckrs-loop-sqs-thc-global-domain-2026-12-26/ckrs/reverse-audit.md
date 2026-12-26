# Reverse Audit / 反證與聲稱上限（Phase 3）

## 1. Claim-ceiling 反查

| 可能被過度宣稱的主張 | 反證 | 處置 |
|---|---|---|
| 「R4 專業文獻已是 SQS 的正式產品/技術選型」 | R4 全文 SWOF/FHS/SQS-THC/GENIE/OpenSpec/AQTDT = 0；各冊自標 S4/S5/STATIC，無 runtime/NRTV/replacement | 只作 G0 method/reference；須 Owner CR 才能成 SQS 規格 |
| 「R5 SST 11-21 已取代 r4 / 全部舊冊」 | R5 SST `AUTHOR_DESIGN_ONLY`、`original_reader: UNBOUND`、`host_state: HOST_PENDING`、`repo_binding: REPO_UNBOUND`、Q01–Q03 pending、H01–H12 hold、`SUPERSESSION_PENDING`；只取代自身 r1 作者正文 | 不採；三世代並列，CR 保留 |
| 「R3/R5 已採用 AES/CKRS」 | R3 65 檔、R5 82 檔對 `AES`/`CKRS`/`PA-ASES` literal 均 0 | 標 Phase2/3 推論；非來源決議 |
| 「SWOF/FHS 已是可行基座/已實作」 | 4stage FHS `effect_permission=NONE`/`PROPOSED_NOT_OWNER_RATIFIED`；R5 L1/SST `SWOF_ABI_UNBOUND`；R5 SST 三 OFF 仍可用設計命題 | 未實作/無證；只 read-only 候選；三 OFF baseline |
| 「199/440/513 等於服務/安裝數」 | 來源自述不同 namespace 母數；440 中 HARD 18/OPTIONAL 209 等；54 Golden 全 `EXPECTED_NOT_OBSERVED`；378 = 54×7 | 拒絕相加/安裝；保留逐 ID 表 |
| 「SQS-THC 已 runtime/paper/production」 | R1/R2 自標 runtime/Paper/Shadow NOT_RUN、live BLOCKED；R3/R5 全 `AUTHOR_DESIGN_ONLY` | 只到文件級 L1/L2 與 local L3 receipts |
| 「AES loop audit PASS」 | 本 session 重跑 `aes loop audit` 仍 `FAIL_CLOSED`（DOP/RCC/TRC/JIT/EDL/FSOC 缺件） | 保留失敗；不補造 |
| 「CKRS report-audit coverage 1.0 = 全語義深讀」 | coverage 只按檔名/路徑文字出現；680 檔有 381MB；本次為全量 metadata+3 lanes 抽讀 | 標 heuristic；不作語義完整率 |
| 「206 claims 全 VERIFIED」 | 只有 2 material claims claim-level `VERIFIED`；整體 `research_status=BLOCKED`（coverage channels 空）；其餘為文件 claims/推論 | 分開呈現；不升格 |
| 「R4 TW-ICT v3.0 是 Phase2 最新決議」 | R4 全屬 2026-07-24~29 原始/專業語料；TW-ICT v3.0 DOC-13 無藍圖待 ADR ratify；Phase2 研究在 12-25 | 只作 G0 lineage；不當最新決議 |
| 「AES/CKRS 取代金融/HGK/R16/R18」 | 5 Kernel/FSDT、R09/R00/R13/R16/R18、HGK/Publisher、`FIN_ORDER=DENY` 保留 | 拒絕；AES 只研究/工程控制/證據 |

## 2. 已跑的實證反查

- `C-P3-01` challenge query `release: GRANTED` → `RESISTED`、3 candidates、0 match。
- `C-P3-02` challenge query `HOST_INSTALLED: YES` → `RESISTED`、3 candidates、0 match。
- 兩者均為 3 個不同來源檔的 local line scan，不證明全 680 檔不存在其他反例。

## 3. Open HOLD / Conflict

1. 世代正式 supersession 範圍未定：r4 11-15 / R5 L0-L2 11-17 / R5 SST 11-21；無 Owner/Reader。
2. 日期衝突：14 檔 effective_date 污染；校正提問/回答 11-13/16 vs 封面 11-17。
3. ICT Object 34/35：35 分母宣稱 vs R4 表列 34；34 upstream+1 owner pending。
4. 80 vs 83 B 字面；24 WnM／可變 B；PH00/Proposed 名稱。
5. 兩套 SWOF 8 Port 命名；FHS 五 Seam vs 七根為正交軸、無映射。
6. FiveClocks alias 兩套欄位（r4 L5739 vs canonical FSDT DOC-06）。
7. MLflow/Qlib ECP HARD vs DOC17 RESEARCH_ONLY：`HARD_SOURCE_FITGAP_HOLD`。
8. 重複 SHA 群 41（R3 12 群 26 路徑）；多個快照 267/274/284/306/310/92 不可互減。
9. R1/R2 內 Rxx 角色兩套名稱；SBL/PIPD/Single Financial Writer literal 缺口。
10. R5 SST 自述 Q01–Q03/H01–H12/SUPERSESSION_PENDING，未關。

## 4. Verifier

- `lanes/l4-verifier/verifier-report.md` / `claims.json`：fresh 同模型內部 verifier，
  非外部 R16/R18、非人類簽章、非 host attestation；其 findings 修補記錄見
  `lanes/l4-verifier/` 與 Main 回報。
