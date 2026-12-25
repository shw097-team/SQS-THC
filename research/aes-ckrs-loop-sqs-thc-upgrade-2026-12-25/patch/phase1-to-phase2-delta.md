# Phase 1 → Phase 2 升級、修補、擴充 Delta

> 本檔是 Main 的整合決策附件（canonical report 附件），不是第二份 canonical report。
> 原則：**保留 Phase 1 已證的金融主權與 AES 薄控制面；補上 R3 的結構化升級資產；
> 未證者保持 HOLD；不以 R3 的作者端陳述取代原 Owner/Reader。**

## 1. 十六項 Patch / Upgrade

| ID | Phase 1 舊結論 | Phase 2 升級版本 | R3 證據/模組 | 狀態 |
|---|---|---|---|---|
| P2P-01 | 四階段/PH00 未進前輪主報告 | 單一產品主根；PH01–04；三正式候選 BL + `BL-01S-PROPOSED` Gate；PH00 Foundation Fit 非 Edition | 方案 L33-L40,L145-L160；r4 L48-L59 | 升級；Owner 未簽 |
| P2P-02 | 五窄腰 GAP-HOLD：R2 無 literal、R6 兩列法 | R3 design-level 明列五語義窄腰：Intent、Method/Analysis、Risk/NoTrade、External Execution Facts、Evidence/Reconciliation | r4 L126；4stage L63；方案 L154-L156 | 修補；仍非 Owner 核定 |
| P2P-03 | FHS 只有七個硬依賴根 | 新增正交 FHS 五 Typed Seam S1–S5；七根與五 Seam 各自保留，不做字串/同名合併 | 方案 L243-L253；r4 L130-L138；Phase1 SST_PLP L370-L382 | 擴充；mapping 需 Owner/Reader |
| P2P-04 | PH00 無 / FHS consumer 未明 | 新增 PH00 Foundation Fit（F0–F3）；以 AES Goal/Plan/Grant/Effect/Review contracts 取代 FHS S1–S5，只阻受影 B | r4 L128-L140；方案 L225-L241 | 升級；FHS 未證 |
| P2P-05 | 有 Plan/Task/Lane 但無 WnM/B 分層 | 加入 `WnM` 唯一 Wave master（全波 coverage/oracle/registry）與 `B` bounded control card；每 W 必評估 B（1/2/3–6+），不建空 B | 討論 L15-L20；方案 L365-L415；r4 L275-L295,L361-L429 | 升級；SST-CR-03/04 待決 |
| P2P-06 | Hermes/Codex 為候選 runtime | **AES 1.0.0 + Native Codex-first** 為主控制面；Hermes 只 optional UI adapter；R3 v0.22.5→v0.23.1 都是 design pin，Host 未 probe | 技術選型 L39,L57,L74；r4 L159-L174；方案 L284-L300 | 升級；需 Owner ADR |
| P2P-07 | 440/54/199 只列需求母數 | 加入 17 技術區塊、440=43+24+62+257+54、513=440+73 routes、54 Golden、378 Tool×Kind、BASE18×TOOL54=972 候選、逐列 action/狀態計數 | 技術選型 L52-L70,L1105-L1114,L1570-L1572,L2110-L2170,L2548-L2550 | 修補/擴充；不可當安裝清單 |
| P2P-08 | 199/101/42 分母未逐項解釋 R3 版本 | 199=1+39+94+16+18+12+19；101=35 Objects+28 Modules+19 Workflows+19 Grammars；42=7×6；6 WF+18 phase；34 Legacy(18PI+16PD)；37/43 WP；50 DecisionAtoms；40 findings | 方案 L183-L195；r4 L616-L864,L504-L548 | 修補；34/35 仍 HOLD |
| P2P-09 | PIPD 原文 Reader/SBL 邊界為高階描述 | R3 稱 SBL `integrations/pipd/` 為 current canonical writer；PLP/AES 為 read-through/projection；OpenSpec 只 author view；真 Repo 未綁 | r4 L147；方案 L259 | 補充 claim；需本地 repo late bind |
| P2P-10 | SWOF 八 Ports 只有概念/舊表 | R3 4stage 給全名/方向/owner/payload/effect=NONE；S1/S2 零依賴、S3/S4；r4 §09.4 另套候選 mapping 自標 UNVERIFIED，列衝突 | 4stage L991-L1004；r4 L555-L572/§09.4 | 修補；SWOF_OFF 至 CR 關閉 |
| P2P-11 | 防火/角色/工作流只列數 | 加入 6 WF/18 phases、20 Roles/21 Skills/18 BASE、7 XQ/XS effect slots、12 WorkSurfaces/五導航、9 條 ADR 邊界 | 4stage L991-L1090；r4 L142-L155 | 擴充；真 Host/Reader 未證 |
| P2P-12 | 三 lanes/JIT 只在 AES 記載 | 加入 R3 Graduated Autonomy Direct/MULTI_PROFILE_DAG/SWARM_BOUNDED、max 3 workers、max retry/effect retry=0/UNKNOWN=STOP 建議；與 AES LaneMatrix/Lease/Effect 對齊 | 4stage L1042-L1051；AES 1.0.0 | 擴充；不新增 scheduler |
| P2P-13 | 品質/驗收尚偏 qualitative | 加入 OEI、UX 三旅程、金融統計誠實性、Net Benefit、S1-S4 evidence denominator、W/B 量測契約與 Pilot | 4stage L1601-L1608；方案 L975-L983,L1210-L1260 | 擴充；屬 design proposal |
| P2P-14 | Phase 1 衝突表已多 | 新增衝突：Hermes 0.22.5/0.22.7/0.23.1 漂移；ICT 34/35；MLflow/Qlib HARD vs Eval；FiveClocks alias；r4 FHS/GENIE SHA 自相矛盾；r4 SWOF port mapping 矛盾；SBL U04 scope | 見 canonical §10 | 全部保留 HOLD/CR |
| P2P-15 | 非目標/安全邊界 | 仍保留 SQS 單一金融 Writer、R02/R09/R00/R13/R16/R18、HITL、No live/Production、無第二 kernel/scheduler/queue/Issuer/FDA，新增「不為拆分而拆交易原子效果」 | 方案 L38-L52；r4 L29；4stage L13-L18 | 不變+加強 |
| P2P-16 | Phase 1 路線圖 W0–W6 | 保留 W0–W6 研究/工程控制，另加 R3 G0–G10 plan-to-native 軸；映射為 U0–U7（本研究建議），兩軸不可當同一 W 編號 | 方案 L957-L1008,L365-L415 | 升級；全屬提案 |

## 2. 十六項 Phase-1 必補資料（由 lane-l1 提煉）

1. 直接用戶 prompt 19 組（W/B、MVP、技術選型、微重構）必須成為需求來源；AI Response 只作 suggestion。
2. W 對應整波 Requirement/Oracle/Receiver；B 為 bounded施工包。
3. 雙 MVP/Standalone Gate 演化：SQS-THC MVP → Standalone Complete (BL-01S proposed) → SWOF Shared → Full。
4. FHS PH00 Foundation 是 capacity-consumer 視圖而非全產品依賴。
5. FHS S1–S5 是 interface seam，不是本地 Product Stage S1–S4。
6. Five narrow waists literal set 進入 design baseline，但 Pure Owner 未簽。
7. 17 blocks 是 technology-zone axis，不是第三母數。
8. 440/513/54/378/972 是正交 identity/fixture/candidate，不可當部署。
9. Hermes v0.22.5/0.22.7/0.23.1 版本分開 target vs actual。
10. MLflow/Qlib Hard 不可降級；TRC/ECP Owner 需 Fit/Gap。
11. SBL U04 cutover 只影響 source writer，不表示 legacy 34 已遷。
12. FiveClocks alias/版本衝突需 explicit adapter mapping。
13. R4 自我矛盾（FHS bytes SHA/port mapping）列 ConflictLedger。
14. SWOF/FHS 未實作/未批准仍在 R3 多處明示；不得因它進入「設計」而升格。
15. AES/CKRS 在 R3 為零字面；所有取代均 `INFERENCE`，需 Owner ADR。
16. 外部工具 search 只能作 support；工具 admission 仍需 AES TRC/SBB。

## 3. 不可升級掉的邊界

- `Financial Truth`：`src/kernel/fsdt` / 原 R02/R09/R00/R13/R16/R18；
- `PIPD canonical`：原 SBL `integrations/pipd/` (R3 claim，需 repo late-bind)；
- `Evidence`：source SHA/locator/claim ceiling、R16/R18 獨立權威；
- `Effect`：DEV ECP 不授 FIN_ORDER、UNKNOWN 不盲重試、GUI/Paper 非 Broker；
- `Governance`：HG-KSEOS sole governance / Owner 決策；AES 只是研究工程控制。
