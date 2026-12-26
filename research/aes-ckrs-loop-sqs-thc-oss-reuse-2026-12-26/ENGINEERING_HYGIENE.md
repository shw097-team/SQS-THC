# ENGINEERING HYGIENE REPORT — Session 2026-12-25/26（Phase 1–4 結案整理）

> 日期：2026-12-26（Asia/Taipei）
> 範圍：本 session 在 `C:\Projects\Agent_Workspace\SQS-THC_Workspace` 產生／使用之研究 run、final receipts、worktrees、derived views、scratch；不含 `source/` 與 `歷史實作/` 原始資產。
> 原則：先驗證、再歸位／刪除；不刪 canonical 證據；worktree 分支 refs 保留；所有刪除均可由保留腳本／Git 歷史重建或追溯。

## 1. 分類與處置總表

| 類別 | 實際位置／數量 | 判定 | 本次處置 | 理由／可否重建 |
|---|---|---|---|---|
| 四個 canonical research runs | `research/aes-ckrs-loop-sqs-thc-2026-12-25`（113 檔）、`...-upgrade-2026-12-25`（102 檔）、`...-global-domain-2026-12-26`（134 檔）、`...-oss-reuse-2026-12-26`（113 檔，closeout 前） | 通過／canonical | 保留；逐一與 repo mirror 比對 SHA-256，全部 missing=0/extra=0/hashdiff=0 | 不可刪；研究中樞與證據 |
| Phase 1/2 final receipts | `research/_session_phase1_2_records/`（4 檔、11,419 bytes） | 歷史結案紀錄 | 保留原位 | 已是 research 內指定紀錄 |
| Root final receipts | workspace root 5 個 `FINAL_*`（Phase3、Phase4） | 位置不符合「全部放 research」 | 移入 `research/_session_closeout_records/phase3/`（3 檔）與 `phase4/`（2 檔）；root 已無散落檔 | 檔案 bytes 不改；post-push readback 非 run manifest 成員 |
| Derived audit views | `audit-view/`（487 檔、253,942,643 bytes；hardlink view）、`audit-view-phase2/`（65 檔、23,260,953 bytes；copy view） | 可重建之 derived working layer（非 canonical、非 final） | 已刪除；生成腳本 `prepare_audit_source_view.py`、`prepare_audit_view.py` 保留各 run，來源 `source/歷史資料庫` 未動 | 可在需要 strict coverage 時重建；非新證據 |
| Active worktrees | `research/_worktrees/wt-p4-u1..u4`、`wt-u1..u4`；`wt/wt-l1,l2,l3,l6`；`wt2/wt-u1..u4` 共 16 個（約 17,319 files／248.7 MiB） | 結案後 transient working trees；全部 clean（`_work` scratch 先清） | `git worktree remove` 全部移除；`git worktree prune`；空目錄移除；`git worktree list` 僅剩 main repo | 分支 refs 保留（見 §2），commits 可重建 worktree；不得重寫歷史 |
| Verifier helper scratch | `wt-p4-u4/.../lanes/l4-verifier/_work/`（5 檔、28,403 bytes） | 候選／暫存；未 commit、未在 report/claims 引用 | 已刪除 | 檢查腳本與 snippet 快照，非最終證據；已確認未被 verifier 報告引用 |
| Repo mirror | `repo/SQS-THC/research/<4 runs>` | 已上推鏡像 | 保留且與 workspace canonical 逐檔一致 | GitHub 與本地一致 |
| 原始來源／歷史實作 | `source/`（6.86 GB）、`歷史實作/`、repo 內歷史 evidence | 外部／前史資產，不在 cleanup 範圍 | 未修改、未刪除 | 不可觸碰 |
| Cache/temp in research | 檢查 `__pycache__`/`.pyc`/`.tmp`/`.bak`/`.log`（排除 `_worktrees` 後） | 無 | 無需刪除 | 結果 none |

## 2. Worktree 分支 refs 保留（移除 worktree 但未刪 branch）

| Worktree（已移除） | Branch | Head commit |
|---|---|---|
| `research/_worktrees/wt-p4-u1` | `phase4/l1-external-adoption` | `efef1f8bec5ba5e779aadd4ee4146bae30bcaf87` |
| `research/_worktrees/wt-p4-u2` | `phase4/l2-minimal-core` | `af17e373f6501e8b3e68696d842d11fd666e9ca6` |
| `research/_worktrees/wt-p4-u3` | `phase4/l3-source-wheels` | `1ed6a4c90e2fe24c74a1d7c262fd679fb409f783` |
| `research/_worktrees/wt-p4-u4` | `phase4/l4-verifier` | `6e1744e5e4facb711f6fafc9ce49f2f6474b740d` |
| `research/_worktrees/wt-u1` | `phase3/l1-professional-domain` | `472a7c10dd44fe1fad702a5d4fd6f797e4586acc` |
| `research/_worktrees/wt-u2` | `phase3/l2-original-design` | `336ac61baca2a548ca0af4316fc01a3876975a1b` |
| `research/_worktrees/wt-u3` | `phase3/l3-upgrade-evolution` | `d4b0bfdb0f2e083646424501246349c97f20895f` |
| `research/_worktrees/wt-u4` | `phase3/l4-verifier` | `ecca0c45067ecb3576d277e8a2eb4563037759ce` |
| `wt/wt-l1` | `lane/l1` | `0040351dcb6c0ea3388c033a9fbbd078abb0d869` |
| `wt/wt-l2` | `lane/l2` | `ef25d2938d73ac3d77a1c9d3c8814c5891309db2` |
| `wt/wt-l3` | `lane/l3` | `7fa6b8f76d7d6a9a3c7f3e5d7b9cee61bdcaf02e` |
| `wt/wt-l6` | `lane/l6` | `19a43862abe17d4c27f7d40abb5248493433a0b3` |
| `wt2/wt-u1` | `upgrade/l1-intent` | `ef73ec86adb4f49c36e495cb92e2b005e5839b72` |
| `wt2/wt-u2` | `upgrade/l2-tech` | `ebe0d261f034123bee2d261e3ebc45052fa4fc7f` |
| `wt2/wt-u3` | `upgrade/l3-blueprint` | `3e4148186d8784e4dc0db63ccb1cf9e98e0107ad` |
| `wt2/wt-u4` | `upgrade/l4-verifier` | `1fd227790255abebe432029b30638e8a9744908d` |

> 所有 listed branch refs 仍在 `repo/SQS-THC`；worktree 目錄已移除。舊 run 的 `control/lanes.json` 仍記錄原 worktree 路徑（歷史 metadata）；新 session 應建新 worktree，勿重用失效路徑。

## 3. 歸位之 root final receipts（雜湊不變）

| Phase | 新位置 | Bytes | SHA-256（前 16） |
|---|---|---:|---|
| Phase3 | `research/_session_closeout_records/phase3/FINAL_AES_MANIFEST_VERIFY_PHASE3.json` | 212 | `630f87b6ab200bfd` |
| Phase3 | `research/_session_closeout_records/phase3/FINAL_AES_MANIFEST_VERIFY_PHASE3_PREPUSH.json`（已被 final 取代之 staging receipt，保留供追溯） | 224 | `7f33ea43ae50fdff` |
| Phase3 | `research/_session_closeout_records/phase3/FINAL_REMOTE_READBACK_PHASE3.json` | 16,845 | `b3dac53fee5c0662` |
| Phase4 | `research/_session_closeout_records/phase4/FINAL_AES_MANIFEST_VERIFY_PHASE4.json`（closeout 後會更新為最終 manifest verify） | 212 | `bc7427a601b9980f` |
| Phase4 | `research/_session_closeout_records/phase4/FINAL_REMOTE_READBACK_PHASE4.json`（closeout 後會更新為最終 commit readback） | 19,392 | `a527b38c2a09bc3f` |

## 4. 驗證紀錄

- **[VERIFIED] Workspace ↔ repo mirror（四個 runs）**：逐檔 SHA-256 比較；missing=0、extra=0、hashdiff=0（113/102/134/113）。
- **[VERIFIED] Final receipt 歸位**：root 現僅 `歷史實作`、`repo`、`research`、`source`；五檔移至 `research/_session_closeout_records/phase{3,4}`。
- **[VERIFIED] Derived view／scratch 移除**：`audit-view`、`audit-view-phase2`、`_work` 不再存在；來源與重建腳本仍在。
- **[VERIFIED] Worktree 清理**：移除前全數 clean（除 `_work` untracked，已先刪）；後 `git worktree list` 只有 main repo；branch refs 仍存在；repo working tree clean。
- **[VERIFIED] 未觸碰 canonical**：`source/`、`歷史實作/`、repo 歷史 evidence、四個 run canonical files 均未刪；Phase1/2 records 未動。
- **[VERIFIED] Closeout 文件**：新增 `CLOSEOUT.md`、`HANDOFF.md`、`ENGINEERING_HYGIENE.md` 於 Phase4 run；`research/00_SESSION_INDEX.md` 與 `research/_session_closeout_records/README.md` 為本地導覽。closeout 後重建 AES manifest、更新 final readback（見對應檔案）。
- **[VERIFIED] 未變更結論邊界**：所有 external candidates 仍 `HOLD_NOT_INSTALLED_NEED_FITGAP`；`SWOF/FHS` 未證；`AES loop audit` 仍 `FAIL_CLOSED`；local receipts 仍 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。

## 5. 未刪除理由與後續生命週期

- `source/`：授權原始 corpus（唯讀），不可清理。
- `歷史實作/`：前史實作與 logs，非本 session cleanup scope，保留。
- Repo 內歷史 evidence/scripts：repo 受版控資產，保留；不在本次 workspace scratch cleanup。
- 四個 run 內 `scripts/`、`lanes/*/claims.json`、`ckrs/verification/*`、`control/receipts/*`：稽核所需 canonical，不可刪。
- Branch refs（16 個 lane／phase／upgrade）：重量小、保留供追溯；如未來 Owner 明確要求，可在 archive record 後另案 prune（需先記錄 SHA 並確認不再需要）。