# Cross-Source Synthesis — Phase 4

## 1. 主軸

SQS-THC 的原始意圖（R1/R2）與升級討論（R3/R5）在「**不重造外部現成輪子、降低治理／工程摩擦、以薄契約整合成熟能力**」上高度一致；差別在於 R1/R2 已寫下 FSDT/五窄腰/R00–R19 的保護邊界，R3/R5 進一步把「外部最大化」具體化為 440/513/54/378 的技術選型與最小 self-build 討論。Phase4 把兩者交叉成「商品能力外部採用、authority 邊界自守」的 adoption 矩陣。

## 2. 三個世代的主要命題

- **G0 最初原始**（R4 專業文獻 + R1 工程 + R2 設計意圖）：金融主權、五 Kernel、R00–R19、single-workstation/local-first；專業文獻提供生存論、研究方法與工具限制，但與 SWOF/FHS 無歷史 lineage。
- **G1 中期升級**（R3 PLP/技術選型 + R5 舊版封存）：提出 440 技術身份、513 admission、54 Golden、378 Tool×Kind、17 技術區塊；核心技術取捨順序 `Original/BASE → Native → Qualified OSS → thin adapter → Need/FitGap → new service`。MLflow/Qlib 的 ECP HARD 與 DOC17 RESEARCH_ONLY 衝突明確留 HOLD。
- **G2 目前最新**（R3 r4 / R5 L0–L2 / R5 SST 11-21）：Hermes 目標由 v0.22.5→v0.23.1→v0.23.2；SST 設計命題是三 OFF baseline 仍可用；但全部 `AUTHOR_DESIGN_ONLY`、reader UNBOUND、Host PENDING、Repo UNBOUND、Supersession Pending，不能當已核准／已實作。

## 3. Phase4 的增量

1. **把重用原則變成 61 行可審 adoption decisions**：每列區分「借用 native 能力／架構證據」與「protected boundary/負例」，再對映 14 domains、17 zones、10 blueprints、8 minimal invariants。
2. **母數可對帳**：63 個 l1 U1 觀測列 vs 61 個 A 採用裁決列，證明不是漏列也不是相加；SWNDF 保留 MUST_SELF_KEEP 而非外部安裝候選。
3. **外部 web 誠實分層**：本輪 fresh 3 組（OpenSpec、DuckDB/SQLite、pytest/Hypothesis）；MLflow/Hermes 未回傳只沿用 Phase2/3 baseline；所有工具仍 HOLD_NOT_INSTALLED。
4. **最小自建落到 8 元件**：M-01..M-08 可壓成 6 logical ports，資料流單向，禁止第二 control plane/DB/scheduler/UI framework；MVP 走 M0–M6。
5. **失敗封閉完整保留**：AES loop audit FAIL_CLOSED、CKRS overall research_status BLOCKED、fsdt skeleton implementation gap、多項 HOLD/衝突都不因漂亮報告而消失。

## 4. 交接工程團隊

先讀 `deliverables/EXTERNAL_ADOPTION_MASTER_TABLE.md` 與 `taxonomy/adoption_taxonomy.md`，再讀 `deliverables/minimal_self_build.tsv`；任何實施票必須引用 `external_candidates.tsv` 的候選 id + source_ref、補齊 Need/FitGap/pin/license/probe/consumer/ProviderOFF/rollback，並保持 `src/kernel/fsdt`、R09/R00/R13/R16/R18、HGK 與 `FIN_ORDER=DENY` 不變。