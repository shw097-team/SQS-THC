#!/usr/bin/env python3
"""Create GoalCard, ExecPlan, LaneMatrix, PLAN.md and TASKS.tsv for Phase 2."""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
REPO = RUN.parents[1]
WORKSPACE = REPO.parents[1]
REL = RUN.relative_to(REPO).as_posix()
MISSION = "SQS-THC-AES-UPGRADE-20261225"
GOAL = "goal-sqs-thc-aes-upgrade-loop"
PLAN = "plan-sqs-thc-aes-upgrade-loop"


def dig(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def head() -> str:
    return subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()


def main() -> int:
    base = head()
    (RUN / "control").mkdir(parents=True, exist_ok=True)
    src = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫"
    prior = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\repo\SQS-THC\research\aes-ckrs-loop-sqs-thc-2026-12-25"
    scope = {
        "scope_id": "scope:sqs-thc-upgrade-r3-prior-2026-12-25",
        "status": "RESOLVED",
        "authorization_basis": "USER_EXPLICIT_UPGRADE_RESEARCH_TASK_2026_12_25",
        "authorized_sources": [
            {"id": "R3_UPGRADE_PLAN", "path": src + r"\【3】升級規劃", "read_only": True, "role": "primary_target_upgrade_plan"},
            {"id": "R0_PRIOR_RESEARCH", "path": prior, "read_only": True, "role": "principal_angle_phase1_baseline"},
            {"id": "R1_SQS_THC", "path": src + r"\【1】SQS-THC", "read_only": True, "role": "secondary_crosscheck_originals"},
            {"id": "R2_DESIGN_INTENT", "path": src + r"\【2】設計原意", "read_only": True, "role": "secondary_crosscheck_originals"},
            {"id": "R6_SWOF_ARCHIVE", "path": src + r"\【6】舊版封存\SWOF_SQS-THC_PIPD-LS-PKG", "read_only": True, "role": "secondary_crosscheck_originals"},
        ],
        "write_scope": [REL],
        "public_web": "ALLOWED_SUPPLEMENTARY_FOR_EXTERNAL_TOOL_SELECTION_ONLY",
        "constraints": [
            "only authorized roots and public web GET/search for external tool selection",
            "no secrets in artifacts",
            "SWOF/FHS remain unverified; replace their needs by AES full-stack/full-inner-chain or verified external tool choices",
            "no live trading, production, broker write, host attestation or formal release claim",
        ],
    }
    (RUN / "control/scope.json").write_text(json.dumps(scope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    goal = {
        "goal_id": GOAL,
        "mission_id": MISSION,
        "objective": (
            "以前輪 SQS-THC AES/CKRS 研究結果為主角度，對【3】升級規劃進行深度研究、"
            "交叉比對、鑑定評估；將 SQS-THC 用戶原始意圖、設計/升級原意、需求/痛點、"
            "技術選型、目標與要求完整升級、修補與擴充；以 AES 1.0.0 全棧/全內鏈或"
            "已查證外部工具取代 SWOF/FHS 未證基座需求；完成可用升級版整合報告、"
            "證據、process receipts、PLAN/TASKS、manifest 並上傳讀回 GitHub。"
        ),
        "constraints": [
            "R3 為主標的；Phase 1 前輪研究為主角度；R1/R2/R6 僅作升級連續性交叉核對",
            "SWOF/FHS 仍是未實作無證基座；功能需求須以 AES full-stack/full-inner-chain 或外部可用工具取代",
            "Main 是唯一 canonical writer；lane 子代理只於 disjoint scope 與 worktree 寫作",
            "不得把設計文件、作者自檢、local structural receipts 升格 runtime/production/host attestation",
            "外部 web 只作補充選型證據，須保存來源 URL、檢索日與限制；不得取代原金融/治理權威",
            "憑證不落入任何 log、artifact 或 git 歷史",
        ],
        "verification": [
            "AES doctor + CKRS 0.7.0 live binding 通過",
            "664 份五授權 root corpus 全量 inventory 完成",
            "CKRS brief/jit-init/jit-advance O0-O8 COMPLETE；必要 O6 challenge 完成",
            "3 條來源/技術 lane + 1 條 fresh verifier lane 均有精確 locator、短引與 commit",
            "升級版 canonical report 通過 CKRS strict report-audit（12 維度）",
            "完整 upgrade/patch 矩陣：SWOF/FHS→AES 或外部工具；R3 W/B、PH00-04、440 tools、PIPD/Finance 邊界",
            "upgrade matrix、decision register、evidence ledger、coverage matrix、source manifest、reverse audit 完成",
            "CKRS ledger-summary/manifest-verify；AES bind/activation/grant/verify；GOAL/PLAN/TASKS驗收",
            "GitHub push 成功且遠端 HEAD/關鍵檔案 SHA-256 readback 一致",
        ],
        "stop_conditions": [
            "授權來源不可讀或超出 scope",
            "CKRS 或 AES 必要 gate fail 且無誠實處理方式",
            "來源衝突無法以原 Owner/權威裁決時保留 HOLD/TT，不捏造 closure",
            "GitHub push/readback 失敗時明示 BLOCKED_PUSH",
            "使用者取消",
        ],
        "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv",
        "scope_ref": scope["scope_id"],
        "source": "PORTABLE_GOAL",
        "native_goal_ref": "goals__create_goal:01a2ad4c-fc0f-7c12-a5b5-ef4586750678",
    }
    (RUN / "control/goal-card.json").write_text(json.dumps(goal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    lane_defs = [
        ("l3-upgrade-blueprint", "researcher", [f"{REL}/lanes/l3-upgrade-blueprint", f"{REL}/evidence", f"{REL}/analysis", f"{REL}/ckrs", f"{REL}/README.md", f"{REL}/PLAN.md", f"{REL}/TASKS.tsv"], "wt2/wt-u3"),
        ("l1-upgrade-intent", "researcher", [f"{REL}/lanes/l1-upgrade-intent", f"{REL}/patch"], "wt2/wt-u1"),
        ("l2-tech-selection", "researcher", [f"{REL}/lanes/l2-tech-selection", f"{REL}/replacement", f"{REL}/tools"], "wt2/wt-u2"),
        ("l4-verifier", "verifier_readonly", [f"{REL}/lanes/l4-verifier", f"{REL}/control"], "wt2/wt-u4"),
    ]
    lanes = [
        {"lane_id": lid, "role": role, "write_scope": scopes, "read_only": True, "canonical_writer": False,
         "worktree": str(WORKSPACE / wt), "base_commit": base, "single_lane_reason": None}
        for lid, role, scopes, wt in lane_defs
    ]
    (RUN / "control/lanes.json").write_text(json.dumps({"lanes": lanes}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    defs = [
        ("T01", [], "l3-upgrade-blueprint", [f"{REL}/evidence"], "建立 R3 + 前輪 + 原三 root 全量 inventory 與 keyword map", "inventory md/json"),
        ("T02", [], "l3-upgrade-blueprint", [f"{REL}/ckrs"], "建立 CKRS brief/OutcomeContract 與 O0–O8 JIT 動態 DAG", "brief + jit-state"),
        ("T03", ["T01"], "l3-upgrade-blueprint", [f"{REL}/lanes/l3-upgrade-blueprint"], "深讀【3】升級規劃核心藍圖：PLP microrefactor r4、4階段、PIPD 微重構與全域方案", "lane report + claims"),
        ("T04", ["T01"], "l1-upgrade-intent", [f"{REL}/lanes/l1-upgrade-intent"], "深讀 R3 設計原意/討論/MVP/W-B/技術討論，重建升級意圖與需求痛點", "lane report + claims"),
        ("T05", ["T01"], "l2-tech-selection", [f"{REL}/lanes/l2-tech-selection"], "審計 R3 技術選型/外部輪子藍圖、440/513/54 Golden/378 工具母數，並用網路查核外部可用工具", "lane report + claims"),
        ("T06", ["T03", "T04", "T05"], "l1-upgrade-intent", [f"{REL}/patch"], "以 Phase 1 研究為主角度做升級前後 crosswalk、缺口/衝突/修補/擴充決策矩陣", "upgrade diff + gap register"),
        ("T07", ["T06"], "l2-tech-selection", [f"{REL}/replacement", f"{REL}/tools"], "把 SWOF/FHS 與 R3 工程需求逐項替換成 AES full-stack/full-inner-chain 或已查核外部工具", "replacement + external tool admission"),
        ("T08", ["T02", "T07"], "l3-upgrade-blueprint", [f"{REL}/ckrs/research-report.md"], "撰寫升級版 canonical 整合報告，覆蓋全部意圖/設計/需求/痛點/技術/目標/要求", "research-report.md"),
        ("T09", ["T07", "T08"], "l4-verifier", [f"{REL}/lanes/l4-verifier"], "fresh independent verifier 審查升級報告、替換矩陣、孤立/過度宣稱與母數一致性", "verifier-report.md"),
        ("T10", ["T08", "T09"], "l3-upgrade-blueprint", [f"{REL}/ckrs", f"{REL}/README.md", f"{REL}/PLAN.md", f"{REL}/TASKS.tsv"], "完成 upgrade 版 evidence ledger、coverage matrix、source manifest、reverse audit、intent quotes、README", "required CKRS artifacts"),
        ("T11", ["T10"], "l4-verifier", [f"{REL}/control"], "完成 CKRS audit/manifest/ledger、AES binding、activation、grant/verify 與 LOOP receipts", "audits + manifests + AES receipts"),
        ("T12", ["T11"], "l4-verifier", [f"{REL}/control"], "提交、org 驗證、push GitHub 並讀回遠端 HEAD 與關鍵檔案 hash", "git commit + remote readback"),
    ]
    tasks = []
    for tid, deps, lane, scope_paths, expected, acceptance in defs:
        tasks.append({
            "task_id": tid, "depends_on": deps, "lane_id": lane, "write_scope": scope_paths,
            "expected": expected, "input_digest": dig(f"{PLAN}:{tid}:{expected}"),
            "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv#{tid}",
            "rollback_ref": f"git revert <commit-for-{tid}>; regenerate from control/state.db and scripts/",
        })
    plan = {"plan_id": PLAN, "goal_id": GOAL, "plan_version": 1, "status": "ACTIVE",
            "change_reason": "Initial Phase-2 R3 upgrade research, SWOF/FHS replacement, external tool validation and delivery plan",
            "tasks": tasks}
    (RUN / "control/execplan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["task_id\tlane\tdepends_on\twrite_scope\texpected\tacceptance_ref"]
    for t in tasks:
        lines.append("\t".join([t["task_id"], t["lane_id"], ",".join(t["depends_on"]) or "-", ",".join(t["write_scope"]), t["expected"], t["acceptance_ref"]]))
    (RUN / "TASKS.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    plan_md = [
        "# PLAN — SQS-THC 升級版 AES/CKRS LOOP（Phase 2）", "",
        f"- Mission: `{MISSION}`", f"- Goal: `{GOAL}`", f"- Plan: `{PLAN}`", f"- Base commit: `{base}`",
        f"- Created: `{datetime.now(timezone.utc).isoformat()}`", "",
        "## Flow", "",
        "`Goal → PLAN/TASKS → CKRS O0–O8 DAG → 3 parallel lanes (blueprint/intent/tech) + fresh verifier → Main upgrade/patch synthesis → AES/External replacement map → canonical report → strict audit/manifest/AES activation/grant → push/readback`", "",
        "## Operating rules", "",
        "- R3 is the target corpus; Phase-1 research is the principal baseline; original R1/R2/R6 are secondary continuity checks.",
        "- SWOF/FHS remain unverified; no requirement may be marked satisfied merely by naming them.",
        "- External web results are supplementary tool-selection evidence only; URLs and access dates must be recorded.",
        "- Main is the only canonical writer; subagents work in disjoint worktrees/scopes and never claim formal financial/governance authority.", "",
        "## Exit", "",
        "All T01–T12 artifacts, CKRS strict audit/manifest, AES activation/grant/verify receipts, GitHub push/readback; claim ceiling TEST_ENV_ONLY.",
    ]
    (RUN / "PLAN.md").write_text("\n".join(plan_md) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "base_commit": base, "tasks": len(tasks), "lanes": len(lanes)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
