#!/usr/bin/env python3
"""Create the goal card, ExecPlan, lane matrix and human-readable PLAN/TASKS."""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parents[1]
REPO = RUN_DIR.parents[1]
WORKSPACE = REPO.parents[1]
REL = RUN_DIR.relative_to(REPO).as_posix()
MISSION_ID = "SQS-THC-AES-LOOP-20261225"
GOAL_ID = "goal-sqs-thc-aes-ckrs-loop"
PLAN_ID = "plan-sqs-thc-aes-ckrs-loop"


def digest_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def git_head() -> str:
    return subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()


def main() -> int:
    (RUN_DIR / "control").mkdir(parents=True, exist_ok=True)
    base_commit = git_head()
    source_root = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫"
    scope = {
        "scope_id": "scope:sqs-thc-authorized-3-roots-2026-12-25",
        "status": "RESOLVED",
        "authorization_basis": "USER_EXPLICIT_AUTHORIZED_RESEARCH_TASK_2026_12_25",
        "authorized_sources": [
            {
                "id": "R6_SWOF_ARCHIVE",
                "path": source_root + r"\【6】舊版封存\SWOF_SQS-THC_PIPD-LS-PKG",
                "read_only": True,
                "role": "primary_angle_and_legacy_archive",
            },
            {
                "id": "R1_SQS_THC",
                "path": source_root + r"\【1】SQS-THC",
                "read_only": True,
                "role": "current_engineering_body_and_technical_stack",
            },
            {
                "id": "R2_DESIGN_INTENT",
                "path": source_root + r"\【2】設計原意",
                "read_only": True,
                "role": "original_intent_ssot_and_design_discussion",
            },
        ],
        "write_scope": [REL],
        "public_web": "SKIPPED_NOT_REQUIRED_BY_TASK",
        "constraints": [
            "no unrelated disks or user accounts",
            "no secret content in artifacts",
            "no live-trading, broker-write, production, release or host-attestation claim",
        ],
    }
    (RUN_DIR / "control" / "scope.json").write_text(
        json.dumps(scope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    goal_card = {
        "goal_id": GOAL_ID,
        "mission_id": MISSION_ID,
        "objective": (
            "以新版 AES 1.0.0 / AES-CKRS(CKRS 0.7.0) 的 JIT orchestration + HARNESS + LOOP + 動態 DAG，"
            "以【6】SWOF_SQS-THC_PIPD-LS-PKG 為主角度，整合【1】SQS-THC 與【2】設計原意，"
            "對 SQS-THC 的用戶原始意圖、設計/升級原意、需求/痛點、技術選型、目標與要求進行深度研究、"
            "交叉比對與鑑定評估；將 SWOF/FHS 功能需求改以 AES 全棧/全內鏈套件承接；"
            "完成整合報告、證據、過程 receipts、PLAN/TASKS、manifest，並上傳並讀回 GitHub repo。"
        ),
        "constraints": [
            "僅讀取三個明確授權的歷史資料庫來源；外部 web 非必要時不啟用",
            "SWOF 與 FHS 視為尚未實作、無證可行的基座/技術，不得宣稱其 PASS 或已落地",
            "SWOF/FHS 功能需求一律改用 AES full-stack / full-inner-chain 套件承接",
            "Main 是唯一 canonical writer；子代理只在各自 worktree 與 disjoint scope 寫作",
            "不得捏造引用、行號、實驗、驗證、獨立性、host attestation、production 或 live 授權",
            "憑證只從本機授權檔讀取，不落入任何交付物、log 或 git 歷史",
        ],
        "verification": [
            "AES doctor + CKRS 0.7.0 live binding 檢查通過",
            "CKRS brief/jit-init/jit-advance 完整，O0→O8 及必要 O1b/O3b/O6 狀態一致",
            "487 份授權來源均有 SHA-256 inventory、行數與來源分類",
            "三名並行來源 lanes 與一名獨立 verifier lane 均有可讀回產物及精確 locator",
            "canonical report 通過 CKRS report-audit（strict coverage）",
            "evidence ledger、coverage matrix、source manifest、reverse audit、intent quotes 完成",
            "CKRS ledger-summary、manifest-build、manifest-verify 通過",
            "AES PlanRevision、activation、grant、CKRS binding、closure、loop audit receipts 完成",
            "GitHub push 後以 remote ref/commit 與檔案讀回驗證",
        ],
        "stop_conditions": [
            "授權來源不可讀或超出授權範圍",
            "必要 host capability 或 worktree isolation 缺失且無合法 fallback",
            "來源衝突無法以原始權威裁決且會改變核心結論（記錄為 HOLD/TT，不捏造）",
            "GitHub push 或 readback 失敗（交付標記 BLOCKED_PUSH，不冒稱已上傳）",
            "使用者取消任務",
        ],
        "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv",
        "scope_ref": scope["scope_id"],
        "source": "PORTABLE_GOAL",
        "native_goal_ref": "goals__create_goal:01a2ad4c-fc0f-7c12-a5b5-ef4586750678",
    }
    (RUN_DIR / "control" / "goal-card.json").write_text(
        json.dumps(goal_card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    lane_defs = [
        {
            "lane_id": "l6-sw-of-archive",
            "role": "researcher",
            "write_scope": [f"{REL}/lanes/l6-sw-of-archive"],
            "read_only": True,
            "canonical_writer": False,
            "worktree": str(WORKSPACE / "wt" / "wt-l6"),
            "base_commit": base_commit,
            "single_lane_reason": None,
        },
        {
            "lane_id": "l1-sqs-thc",
            "role": "researcher",
            "write_scope": [f"{REL}/lanes/l1-sqs-thc"],
            "read_only": True,
            "canonical_writer": False,
            "worktree": str(WORKSPACE / "wt" / "wt-l1"),
            "base_commit": base_commit,
            "single_lane_reason": None,
        },
        {
            "lane_id": "l2-design-intent",
            "role": "researcher",
            "write_scope": [f"{REL}/lanes/l2-design-intent"],
            "read_only": True,
            "canonical_writer": False,
            "worktree": str(WORKSPACE / "wt" / "wt-l2"),
            "base_commit": base_commit,
            "single_lane_reason": None,
        },
        {
            "lane_id": "l3-verifier",
            "role": "verifier_readonly",
            "write_scope": [f"{REL}/lanes/l3-verifier"],
            "read_only": True,
            "canonical_writer": False,
            "worktree": str(WORKSPACE / "wt" / "wt-l3"),
            "base_commit": base_commit,
            "single_lane_reason": None,
        },
    ]
    (RUN_DIR / "control" / "lanes.json").write_text(
        json.dumps({"lanes": lane_defs}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    task_defs = [
        ("T01", [], "main", [f"{REL}/evidence"], "建立 487 份授權來源的 SHA-256、行數、標題、關鍵詞與重複群 inventory", "AES inventory md/json"),
        ("T02", [], "main", [f"{REL}/ckrs"], "建立 CKRS ResearchBrief/OutcomeContract 與 O0-O8 JIT 動態 DAG", "brief.json + jit-state.json"),
        ("T03", ["T01"], "l6-sw-of-archive", [f"{REL}/lanes/l6-sw-of-archive"], "以【6】舊版封存 SWOF_SQS-THC_PIPD-LS-PKG 為主角度完成 SWOF/FHS/原始需求深度研究 lane", "lane-report.md with locators and quotes"),
        ("T04", ["T01"], "l1-sqs-thc", [f"{REL}/lanes/l1-sqs-thc"], "完成【1】SQS-THC 現行工程/金融/技術選型/要求深度研究 lane", "lane-report.md with locators and quotes"),
        ("T05", ["T01"], "l2-design-intent", [f"{REL}/lanes/l2-design-intent"], "完成【2】設計原意、用戶原意、痛點、升級目標深度研究 lane", "lane-report.md with locators and quotes"),
        ("T06", ["T03", "T04", "T05"], "main", [f"{REL}/analysis"], "交叉比對三來源，建立意圖/需求/痛點/目標/技術選型/衝突與鑑定矩陣", "analysis/ files"),
        ("T07", ["T06"], "main", [f"{REL}/replacement"], "把 SWOF/FHS 功能需求逐項映射到 AES 1.0.0 全棧/全內鏈套件並標示取代與尚未實證之處", "replacement/ files"),
        ("T08", ["T02", "T07"], "main", [f"{REL}/ckrs/research-report.md"], "撰寫單一 canonical 深度研究整合報告（含證據、反證、限制、路線圖）", "research-report.md"),
        ("T09", ["T07", "T08"], "l3-verifier", [f"{REL}/lanes/l3-verifier"], "獨立 verifier lane 審查引用、推論、SWOF/FHS 取代、反證與 claim ceiling", "verifier-report.md"),
        ("T10", ["T08", "T09"], "main", [f"{REL}/ckrs", f"{REL}/README.md"], "完成 evidence-ledger、coverage-matrix、source-manifest、reverse-audit、intent-quotes 與 README", "required CKRS artifacts"),
        ("T11", ["T10"], "main", [f"{REL}/control", f"{REL}/ckrs"], "完成 CKRS audit/manifest、AES CKRS binding、Plan activation/grant 與 LOOP receipts", "audit, manifest, binding, loop receipts"),
        ("T12", ["T11"], "main", [f"{REL}"], "提交、org 驗證、push GitHub，並以 remote ref 與檔案讀回驗證", "git commit + remote readback"),
    ]
    tasks = []
    for tid, deps, lane, scope_paths, expected, acceptance in task_defs:
        tasks.append(
            {
                "task_id": tid,
                "depends_on": deps,
                "lane_id": lane,
                "write_scope": scope_paths,
                "expected": expected,
                "input_digest": digest_text(f"{PLAN_ID}:{tid}:{expected}"),
                "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv#{tid}",
                "rollback_ref": f"git revert <commit-for-{tid}>; regenerate from control/state.db and scripts/",
            }
        )
    execplan = {
        "plan_id": PLAN_ID,
        "goal_id": GOAL_ID,
        "plan_version": 1,
        "status": "ACTIVE",
        "change_reason": "Initial user-authorized AES/CKRS research, SWOF/FHS replacement mapping, delivery and push plan",
        "tasks": tasks,
    }
    (RUN_DIR / "control" / "execplan.json").write_text(
        json.dumps(execplan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    plan_md = [
        "# PLAN — SQS-THC AES 1.0.0 × CKRS 0.7.0 LOOP",
        "",
        f"- Mission: `{MISSION_ID}`",
        f"- Goal: `{GOAL_ID}`",
        f"- Plan: `{PLAN_ID}`",
        f"- Run dir: `{REL}`",
        f"- Base commit for lane worktrees: `{base_commit}`",
        f"- Created (UTC): `{datetime.now(timezone.utc).isoformat()}`",
        "",
        "## Flow",
        "",
        "`Goal → PLAN/TASKS → CKRS O0–O8 dynamic DAG → 3 parallel source lanes + independent verifier lane → Main cross-synthesis → AES full-stack replacement map → canonical report → evidence axes/challenge → audits/manifests/AES receipts → GitHub push/readback`",
        "",
        "## Operating rules",
        "",
        "- Main is the sole canonical writer; lane reports are inputs, not canonical truth.",
        "- Sources are read-only and every material claim must bind to a portable locator.",
        "- SWOF/FHS cannot be counted as implemented foundations; their demands are re-expressed through AES 1.0.0 / CKRS 0.7.0 capabilities.",
        "- Evidence axes are reported separately; no majority voting and no upgrade of structural PASS to semantic/host/production PASS.",
        "",
        "## Exit / acceptance",
        "",
        "- GoalCard verification list is checked in `control/acceptance-summary.json`.",
        "- CKRS report-audit strict coverage; manifest-verify; AES closure/loop audit receipts; GitHub readback.",
    ]
    (RUN_DIR / "PLAN.md").write_text("\n".join(plan_md) + "\n", encoding="utf-8", newline="\n")

    lines = ["task_id\tlane\tdepends_on\twrite_scope\texpected\tacceptance_ref"]
    for t in tasks:
        lines.append(
            "\t".join(
                [
                    t["task_id"],
                    t["lane_id"],
                    ",".join(t["depends_on"]) or "-",
                    ",".join(t["write_scope"]),
                    t["expected"],
                    t["acceptance_ref"],
                ]
            )
        )
    (RUN_DIR / "TASKS.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "base_commit": base_commit, "tasks": len(tasks), "lanes": len(lane_defs)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
