# Intent Quotes（R3 用戶升級原話＋設計自限；精確 locator）

> 短引只為方便閱讀與定位；每條仍應回原檔上下文。位置為 R3 source root 的相對路徑
> 加行號（R3_UPGRADE_PLAN）。L1 lane 已抽 19 組直接需求引句（`lanes/l1-upgrade-intent/lane-report.md` §5、
> `lanes/l1-upgrade-intent/claims.json` 的 U1-C01..U1-C19）；本檔只列核心代表句。

## 1. 升級範圍：PLP 施工規劃，不是重蓋 SQS 內部基建

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L20`
  > 「注意，本次討論都是在討論PLP產出與執行的規劃，並非在升級「**SWOF_SQS-THC**」內部基礎設施。」

## 2. WnM→B 批次：減輕 Agent 負擔與 Token、避免過度治理

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L17`
  > 「目前規劃的「PLP_W0 ~ PLP_Wn」的波次實作執行控制包…是否該包會過於龐大?是否要進一步在W波次之下，再規畫各波次的「B 批次」…達成AGENT…以較輕的負擔和TOKEN讀取所需的「PLP_Wn_Bm」各執行控制小包?」
- 同檔 `L18`
  > 「是否每個W波次一律直接都要進「B批次」，但可在分批次的評估中彈性調整，若該波次較小較簡單，那就分2批次執行即可，若該波次較大較複雜，那就可以分較多批次…避免「過度治理、過度工程」化的風險…」
- 同檔 `L749`
  > 「所以最終產出並可執行的是「**SST-P1**\_PLP-W0-B0 ~**SST-P1**\_PLP-Wn-Bm 可執行定案版」，而不會再產出各波次的PLP，各波次變成以藍圖大框架存在，僅產出各波次的WM=Wave Master文檔包，實際波次的實作施工/檢測/驗收控制內容已經由各批次的執行小包填滿?」

## 3. MVP 不可過度縮水/延後；要比對 FHS 適配

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1289`
  > 「…是否縮水太過度?或是延後太多項目?是否有和目前FHS匹配?」

## 4. 全 AI Native E2E、自主閉環、單人 Owner、不過度治理

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_MVP_討論.md:L1882`
  > 「MVP版的能力，必須可以支援進行無工程/金融/當沖背景單人用戶，以全AI的方式進行「Native E2E 自主執行閉環、無人值守高自動化執行(單指分析部分，不包含交易)、單人OWNER、快速開發/迭代、不過度治理、不過度工程化」，並讓AI進行全週期「自探索、自設計、自實作、自排錯、自檢測、自研究、自修補、自迭代、自驗收、自交付」的Native E2E 自主執行閉環，單人用戶只負責關鍵和最少的最終/關鍵人工介入和裁決。」
- 同檔 `L1881`：以 HG-KSEOS／SBL／Fabric 作工程基座，要求全 AI Native E2E、無人值守、單人 Owner、快速開發迭代、不過度治理/工程化。

## 5. 最大化外部輪子、避免自造，但不可刪過頭

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SQS_PLP_技術選型／外部輪子_討論.md:L1355`
  > 「…你前輪「…外部技術差異鑑定與最大化重用工程方案」，是否對「最高價值的「刪除自製工作」清單」，有刪除過多自製工作的風險，導致設計原意、功能、需求、目標被壓縮、簡化、壓平?或是其實是適度剛好的刪除量?你必須明確逐項檢查和確認。」

## 6. Hermes v0.23.1 對齊與網路查核

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/討論/SWOF_SQS-THC_PLP_微重構升級_討論.md:L2503`
  > 「目前SWOF決定使用「Hermes v0.23.1」，並在已具備的功能範圍內，盡量使用 Profiles、Kanban、Delegation、Kanban Swarm 與原生 Runtime，這樣的話，整個**SWOF_SQS-THC的微重構升級和相關藍圖、規劃、技術選型，是否也要對應做調整?」
- 同檔 `L2510`：要求針對 2026-11-01 後網路最新資料，做技術社群共識/不過度工程之工程評估。

## 7. 設計自限（不可升格 Owner/runtime/release）

- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L11-L17`
  > 「claim_ceiling: AUTHOR_DESIGN_ONLY」「original_reader_ack: NOT_OBSERVED」「native_host: NOT_PROBED」「independent_checker: NOT_RUN」「release: NOT_GRANTED」「financial_order: DENY_UNLESS_SEPARATE_ORIGINAL_AUTHORIZATION」
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【2】設計原意_討論/SWOF_SQS-THC_PLP_微重構升級_方案_2026-11-15_r1.md:L7-L16`
  > 「status: AUTHOR_DESIGN_ONLY」「native_host_qualification: NOT_OBSERVED」「original_reader_acceptance: NOT_OBSERVED」「independent_checker: NOT_RUN」「release: NOT_GRANTED」
- `R3_UPGRADE_PLAN/【2】PLP_微重構升級/【1】藍圖/SWOF_SQS-THC_PLP_微重構升級_藍圖_r4.md:L126`
  > 「語義五窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation。」
