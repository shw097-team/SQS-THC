# Coverage Outline — Phase 3（SQS-THC 全域域與外部技術整合）

Date: 2026-12-26（Asia/Taipei）；scope: `scope:sqs-thc-all-history-2026-12-26`
Canonical report target: `ckrs/research-report.md`

## 1. Requested dimensions（13）

`original_intent, design_intent, requirements, pain_points, functions, positioning, goals, comparison, counterevidence, tradeoffs, recommendation, evidence, limitations`

## 2. Source roots and planned use

| Root | Files | Period (effective date) | Planned use |
|---|---:|---|---|
| `R4_PRO_TECH_DOC` | 117 | 2026-07 | 最初原始專業技術資料：Taleb 13、AQT v3.0 22、TW-ICT 68（ICT&SMC v3/v6、台股當沖 v3、市場資訊&趨勢 v2、TW-ICT v3）、XQ&XS 14 |
| `R1_SQS_THC` | 102 | 2026-07~08 | 最初原始工程文檔：SQS-THC 工程本體、TW-ICT FSDT-Stack、ECP、TW-ICT 專業文檔包 |
| `R2_DESIGN_INTENT` | 314 | 2018-2026-08（多為 2026-08） | 最初原始設計原意：SSOT/實作前開發文檔、RBWI、P0-CIP、設計討論、HC-Spartoi/Spartoi-AgentOS/TISAQ/SEM8 舊祖源 |
| `R3_UPGRADE_PLAN` | 65 | 2026-08~11 | 中期→目前升級規劃：SWOF 升級整合、Taleb/外部整合、MS-CEP/SWN-AQTDT、4階段、PLP 微重構 r4、技術選型、全域能力域鑑定報告 |
| `R5_LEGACY_ARCHIVE` | 82 | 2026-08/10/11 | 舊版封存：SWOF_SQS-THC_PIPD-LS-PKG 71（10/15–10/21，含 11/21 SST_PLP r2）、SWOF_SQS-THC_PLP 11（11/13–11/17，最新 PLP 域/需求/技術選型基座藍圖） |
| `R0_PHASE1/2` | prior | 2026-12-25 | 主角度 baseline：Phase1 原意/域重建、Phase2 升級版研究、SWOF/FHS→AES 取代矩陣、外部 web 查核 |

Totals: 680 files / 381,159,982 bytes / 2,476,689 lines / 24,174,972 CJK chars；
635 unique SHA-256 / 41 duplicate groups。

## 3. Generation scheme（待 lane l3 驗證）

- **G0 最初原始**：2026-07~08（專業域文獻 R4、SQS-THC/TW-ICT 工程 R1、設計原意/SSOT/RBWI/Spartoi 祖源 R2）。
- **G1 中期升級**：2026-09~10（R3 早期 SWOF×Taleb×AQT×外部輪子整合、4階段前身、R5 PIPD-LS 10/15–10/21）。
- **G2 目前最新**：2026-11（R3 11-05/06/15 PLP、r4、技術選型、能力域鑑定報告；R5 11-13~17 PLP r2、SST_PLP 11-21 r2）。
- 2026-12-25 Phase1/2 是本研究 session 的治理/升級 baseline，不是來源 corpus 的 11 月前文件。

## 4. Planned deliverable domains

1. 產品域（Product / Positioning / FUO / PH00–PH04 / Product Root）
2. 需求與意圖域（Original Intent / Design Intent / Requirements / Pain Points / Goals）
3. 金融契約與方法域（FSDT、Rights/Rule/PIT/FiveClocks、ICT/SMC、Scenario/R09/NoTrade、Paper/Replay、Evidence）
4. 交易/執行與券商域（FDA/XQ/XS 效果槽、Broker BoR、R13/R00/R16/R18 邊界）
5. 資料與知識域（Data/Context/Universe、市場資訊、Knowledge/Provenance、FAR/AMSE/TrialRegistry、SWNDF）
6. 研究方法與分析域（Taleb 尾部/遍歷性、AQT 方法、統計/特徵/回測、Numerics、Experiment）
7. 專業角色與治理域（HG-KSEOS、SBL/PIPD/ECP/TQAEP、Owner/Reader/Review、Decision/Conflict/CR）
8. 工程執行與控制域（工程 Blueprint、WnM/B、Harness、Native Agent Host、Coding Executor、Skills/TDD、CI）
9. 工程平台與資料技術域（Python/Pydantic/Schema、Local State/SQLite、DuckDB/Parquet/Arrow、OpenSpec、MLflow/Qlib 等）
10. UX / WorkSurface / Output 域（Hermes UI、XQ/XS、Chart/Notebook、Report/Handoff）
11. SRE / Security / Supply / Release 域（SBOM/SLSA/Sigstore、OTel/trace、DR/Rollback、Legacy 遷移）
12. 外部技術整合域（外部輪子/OSS/工具、AES 全棧/全內鏈取代 SWOF/FHS、Fit/Gap/TRC/ProviderOFF）

## 5. Counterevidence and limits to preserve

- R3/R5/R1/R2/R4 為 author-side design/research 文件，不是 runtime/production/host attestation/R16/R18/Owner approval。
- R3 65 檔有無 AES/CKRS/PA-ASES literal 待複核；AES/CKRS 取代屬 Phase2/3 推論不是來源決議。
- R5 的 11-21 SST_PLP r2 日期晚於 R3 r4（11-15），兩者屬不同來源/軸，不得互相覆寫；列世代/權威 HOLD。
- 440/513/54/378/199/101/42/18/34 等正交母數不得相加或當安裝數。
- 外部 web 查核只有本 session 真正 web_search 命中者可稱 fresh；其餘標 R3-secondary 或未查核。
