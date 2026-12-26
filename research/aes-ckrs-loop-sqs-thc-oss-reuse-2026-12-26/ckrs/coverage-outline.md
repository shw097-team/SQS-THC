# Coverage Outline — Phase 4（外部能力最大化導入與最小自建）

Date: 2026-12-26（Asia/Taipei）；scope: `scope:sqs-thc-oss-reuse-2026-12-26`
Canonical report: `ckrs/research-report.md`

## 1. Requested dimensions（13）

`original_intent, design_intent, requirements, pain_points, functions, positioning, goals, comparison, counterevidence, tradeoffs, recommendation, evidence, limitations`

## 2. Source use

- R1–R5 680 檔（source/歷史資料庫）：原意/需求/金融核心/專業方法語料/升級與 archive。
- R0 Phase1/2/3（workspace research 前輪成果）：意圖/原意/需求總表、全域域總表、SWOF/FHS→AES 矩陣、外部技術 registry/web evidence。
- Fresh Phase4 web search（2026-12-26）：平台回傳 3 組 — OpenSpec v2.4.0/v2.4.2（Dec 11/21 2026）、DuckDB Parquet／SQLite FTS5/WAL 官方 docs、pytest+Hypothesis（Hypothesis 6.179.0）官方 docs；MLflow/Hermes v0.23.2 查詢達額度未回傳，沿用 Phase2/3 baseline。

## 3. Planned adoption decision taxonomy

`REUSE_EXISTING_NATIVE` / `DIRECT_ADOPT_NATIVE` / `ADOPT_THIN_ADAPTER` / `CONDITIONAL_PILOT` /
`REFERENCE_ONLY` / `DO_NOT_BUILD` / `MUST_SELF_KEEP`（七模式；見 `taxonomy/adoption_taxonomy.md`）

## 4. Planned output blocks

1. 外部 adoption 總表（逐域 30+ candidate solutions × mode × native capability/evidence/architecture × thin glue × boundary）
2. 最小自建邊界（Must-Self-Keep vs OutSourceable vs Delete/Defer）
3. 14 域（D-01..D-14）× 17 技術區塊 × 5 PrimaryKinds 的 adoption mapping
4. 外部實際整合方案 blueprints（AES/CKRS control、local-first data、schema/spec view、test/verification、OTel evidence、conditional MLflow/Qlib、GitHub CI/SBOM、FDA/XQ adapter、MCP typed tool）
5. 來源 wheel evidence（R3/R4/R5/R1/R2 + 440 registry）
6. SWOF/FHS→AES/外部工具取代矩陣
7. 反證/衝突/HOLD/claim ceilings
8. 63 U1 survey 觀測列 vs 61 A 導入裁決列之母數對帳（不同分析單位，禁止相加）

## 5. Preserve

- `src/kernel/fsdt` 唯一金融 Writer；R02/R09/R00/R13/R16/R18；HG-KSEOS；`FIN_ORDER=DENY`。
- R3/R5 無 AES/CKRS/PA-ASES 字面（0）；AES/CKRS 為 Phase1–4 推論，不是來源決議。
- 所有 external candidate 未經 license/version/Windows/probe/consumer/ProviderOFF/rollback 前不得宣 installed/qualified。
- SWOF/FHS 未實作/無證；三 OFF baseline 保留。
