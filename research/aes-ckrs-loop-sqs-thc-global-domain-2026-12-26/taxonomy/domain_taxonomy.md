# Global Domain Taxonomy（Phase 3）

## 1. 目的

將 680 檔（R1–R5）重疊但不同世代的語彙正規化為可比較的域，同時**不壓平**原始
ID/namespace/Requiredness/owner。本 taxonomy 是研究分類透鏡，不是新增 PrimaryKind。

## 2. 採用的四種正交透鏡

1. **七 PrimaryKinds (199)**：PRODUCT 1 / CAPABILITY 39 / ARTIFACT 94 /
   COMPOSITION 16 / LIFECYCLE 18 / PLATFORM 12 / RUNTIME_UNIT 19。
2. **R1/R2 原始 12 能力域**（lane l2 §4.1）：Product/Authority、FSDT Kernel、
   Time/PIT/Rights、Context/Evidence/ICT-Scenario、RBWI/Finance Workflow/HITL、
   Independent Validation/Risk/Survival、Decision/Execution/BoR/Reconcile、
   Research/Backtest/Validation/Paper-Shadow、Knowledge/RAG/Replay/AIKD/NRTV、
   AgentOS/Harness/Roles/Skills、CFSES/Tools/Providers/Repo Delivery、
   Reporting/Operator Surface/UI。
3. **R3/R5 G1/G2 六 macro 域**（lane l3 §3.1）：產品域、功能域、能力域、
   方法/金融域、技術/整合域、治理/證據域。
4. **17 技術區塊 / 440 具名技術 / 外部輪子**：用於外部技術整合與 TRC/TR17
   Fit-Gap/Requiredness 對照；不是 17 個服務。

## 3. Phase-3 Master Domain Set（用於總表與報告）

| Master 域 | 對應 12 原始域 | 對應 6 macro 域 | 主要 ID／證據 |
|---|---|---|---|
| D-01 Product/Identity/Authority/Control Plane | 域1 | 產品/治理 | P-01..P-08；CAPA-001/002 |
| D-02 FSDT Financial Contract Kernel | 域2 | 方法/金融 | T-02；CAPA-003/004/005 |
| D-03 Time/PIT/FiveClocks/Market/Rights | 域3 | 方法/金融 | F-02..F-04；CAPA-005 |
| D-04 Context/Evidence/Universe/Candidate/ICT-SMC/Scenario | 域4 | 功能/方法 | F-05..F-07；CAPA-006..012 |
| D-05 RBWI/Finance Workflow/HITL/PhaseGraph | 域5 | 功能/方法 | F-08/F-14；CAPA-014/019 |
| D-06 Independent Validation/Portfolio Risk/Survival | 域6 | 能力/治理 | F-08；CAPA-013；R09/Taleb |
| D-07 Decision/Execution/BoR/Reconcile | 域7 | 功能/技術 | F-09/F-11/F-15；CAPA-015..018/032/033 |
| D-08 Research/Backtest/Experiment/Validation/Paper-Shadow | 域8 | 功能/整合 | F-13；CAPA-025/026/034/035/036 |
| D-09 Knowledge/RAG/Memory/Replay/AIKD/NRTV | 域9 | 能力/治理 | F-10；CAPA-023/024/030 |
| D-10 AgentOS/Harness/Roles/Skills/Prompts | 域10 | 技術/整合 | T-05/T-14；CAPA-020 |
| D-11 CFSES/Tools/Providers/Repository Delivery/Supply | 域11 | 技術/整合 | 17區/440/513/54/378；CAPA-021/022 |
| D-12 Reporting/Operator Surface/UI | 域12 | 產品/功能 | F-01/F-10/F-15；UX V01–V12/12 WorkSurface |
| D-13 Governance/Evidence/Claim Ceiling/Owner Checker | 跨域（新增） | 治理/證據 | QA/TT/Q/H/CR、Owner Truth Matrix |
| D-14 External Integration/Method Ecosystem/AES-CKRS | 跨域（新增） | 技術/整合 | SWOF/FHS→AES、外部輪子、CKRS evidence plane |

## 4. 命名空間防衝突

- 金融流程 `WF-01..06`／週日相位 `W0–W8/D0–D8` ≠ 工程 `PH00–PH04`／`24 WnM`／可變 `B`。
- `SWOF Shared Port SW-01..08` ≠ `R01..R19` 角色 ≠ `R1..R5` 語料 root。
- `FHS S1–S5 Typed Seam` ≠ `本地 S1–S4 階段` ≠ `R3 4-stage`；也不等於 Phase1 `FHS 七根`
  （影響域：startup/build/CI/profile/runtime/GENIE/DEV-admission）。
- `199/231/101/42/440/513/54/378/18/34/50/37/43/24` 全部是不同母數，禁止相加。
- `AES 1.0.0`、`CKRS 0.7.0`、`PA-ASES/Blueprint Compiler/FDE Stack` 是 Phase1-3 控制/證據
  工具，不是來源 corpus 的歷史產品或服務數。

## 5. 世代軸與命名

- `G0_INITIAL_ORIGIN`：R4 專業文獻（117）+ R1（102）+ R2（314）= 533 檔（人工日期校正後）。
- `G1_MID_UPGRADE`：R3（55）+ R5（69）= 124 檔（2026-09～10）。
- `G2_CURRENT_LATEST`：R3（10）+ R5（13）= 23 檔（2026-11）。
- 世代規則：frontmatter version/date > 封面日期/訊息時間 > filename / inventory heuristic；
  詳 `evidence/generation-corrections.md`。所有文件仍是作者端設計，非 Owner 核准。
