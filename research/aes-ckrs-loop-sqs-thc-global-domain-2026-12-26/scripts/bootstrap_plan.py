#!/usr/bin/env python3
"""Create Phase-3 GoalCard, ExecPlan, LaneMatrix, PLAN.md, TASKS.tsv, README seed."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
WORKSPACE = RUN.parents[1]
REPO = WORKSPACE / "repo" / "SQS-THC"
REL = "research/" + RUN.name
MISSION = "SQS-THC-AES-GLOBALDOMAIN-20261226"
GOAL = "goal-sqs-thc-global-domain-loop"
PLAN = "plan-sqs-thc-global-domain-loop"


def dig(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def head() -> str:
    return subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()


def main() -> int:
    base = head()
    (RUN / "control").mkdir(parents=True, exist_ok=True)
    src = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫"
    prior1 = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-2026-12-25"
    prior2 = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\research\aes-ckrs-loop-sqs-thc-upgrade-2026-12-25"
    scope = {
        "scope_id": "scope:sqs-thc-all-history-2026-12-26",
        "status": "RESOLVED",
        "authorization_basis": "USER_EXPLICIT_PHASE3_GLOBAL_DOMAIN_TABLE_RESEARCH_2026_12_26",
        "authorized_sources": [
            {"id": "R1_SQS_THC", "path": src + r"\【1】SQS-THC", "read_only": True, "role": "original_engineering_and_technical_docs"},
            {"id": "R2_DESIGN_INTENT", "path": src + r"\【2】設計原意", "read_only": True, "role": "original_design_intent_ssot_and_legacy_origins"},
            {"id": "R3_UPGRADE_PLAN", "path": src + r"\【3】升級規劃", "read_only": True, "role": "mid_to_late_upgrade_planning_and_discussions"},
            {"id": "R4_PRO_TECH_DOC", "path": src + r"\【4】專業技術文檔", "read_only": True, "role": "professional_domain_technical_corpora_taleb_aqt_twict_xqxs"},
            {"id": "R5_LEGACY_ARCHIVE", "path": src + r"\【5】舊版封存", "read_only": True, "role": "archived_design_generations_swOF_pipd_ls_and_plp"},
            {"id": "R0_PHASE1_BASELINE", "path": prior1, "read_only": True, "role": "session_phase1_prior_research_angle"},
            {"id": "R0_PHASE2_BASELINE", "path": prior2, "read_only": True, "role": "session_phase2_upgrade_research_angle"},
        ],
        "write_scope": [REL, "research/_worktrees"],
        "public_web": "ALLOWED_SUPPLEMENTARY_FOR_EXTERNAL_TOOL_SELECTION_ONLY",
        "constraints": [
            "only authorized roots and public web search/fetch for external tool selection",
            "no credentials/secrets in artifacts, logs or git",
            "SWOF/FHS remain unimplemented and unverified as a base; their requirements must be substituted by AES full-stack/full-inner-chain or verified external tools",
            "do not promote author-side design, hashes, CI, manifests or local receipts into runtime/production/host attestation/R16/R18",
            "keep original canonical financial authority: src/kernel/fsdt, R02/R09/R00/R13/R16/R18, FIN_ORDER=DENY",
        ],
    }
    (RUN / "control/scope.json").write_text(json.dumps(scope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    goal = {
        "goal_id": GOAL,
        "mission_id": MISSION,
        "objective": (
            "以本 session SQS-THC Phase 1/2 研究結果為主角度，對 source/歷史資料庫【1】～【5】"
            "全部授權資料做深度研究分析、交叉比對、鑑定評估；以用戶原始意圖、設計原意、需求、"
            "痛點、功能、定位、要求為基礎，區分「最初原始→中期升級→目前最新」並劃分適當區塊，"
            "產出完整《SQS-THC 全域產品、技術、功能、能力域及外部技術整合_總表 & 研究報告》；"
            "以 AES 全棧/全內鏈或已查核外部工具取代 SWOF/FHS 未證基座需求；完成 Goal/PLAN/TASKS、"
            "JIT+HARNESS+LOOP+動態 DAG、多子代理並行、證據/manifest/receipts，全部置於 workspace research，"
            "上傳 GitHub shw097-team/SQS-THC 並讀回驗證。"
        ),
        "constraints": [
            "指定分析範圍為 source/歷史資料庫【1】～【5】全部檔案；Phase1/Phase2 研究作為主角度與 baseline",
            "不得把 SWOF/FHS 當已實作基座；需求一律映射 AES 全棧/全內鏈或經查核外部工具",
            "Main 是唯一 canonical writer；lane 子代理只在自己 disjoint scope/worktree 寫 lanes/<lane> 輸出",
            "SWOF/FHS、作者端設計、local receipts、hash/CI/manifest 不得升格為 runtime/production/host attestation/R16/R18",
            "外部 web 查核須保存 URL/日期/限制；fresh 與 R3-secondary 分開；不得造證或升格",
            "所有本次產物放在 workspace research；push 時於 repo research 同步鏡像；憑證不入檔",
        ],
        "verification": [
            "AES 1.0.0 + AMBP r14 doctor 與 CKRS 0.7.0 tree pin VERIFIED_READBACK",
            "680 份來源（R1-R5）inventory：hash/lines/CJK/dates/generations/keyword map",
            "CKRS brief + O0-O8 dynamic DAG COMPLETE；O4 gap check 無遺漏；O6 triggered 完成",
            "3 條來源/技術 lane + 1 條 fresh verifier lane 並行、各有精確 locator/short quote/claim kind/commit",
            "Global master table（產品/技術/功能/能力域/外部技術整合）與 generation timeline 完整、可追溯",
            "SWOF/FHS→AES/外部工具 replacement matrix 完整，金融主權/FAIL-CLOSED 邊界保留",
            "canonical report 覆蓋全部 requested dimensions + strict report-audit；68? 全 680 檔附錄索引",
            "CKRS evidence ledger/coverage matrix/source manifest/reverse audit/intent quotes + verification receipts",
            "AES plan import/binding/activation/grant/verify receipts + CKRS manifest verify + AES root manifest verify",
            "GitHub push 成功且最終 remote HEAD 與 18+ 關鍵檔 SHA-256 readback 一致",
        ],
        "stop_conditions": [
            "授權來源不可讀或超出 scope",
            "CKRS/AES 必要 gate fail 且無誠實處理方式",
            "來源衝突無 Owner 裁決時保留 HOLD/CONFLICT，不捏造 closure",
            "GitHub push/readback 失敗時明示 BLOCKED_PUSH",
            "使用者取消",
        ],
        "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv",
        "scope_ref": scope["scope_id"],
        "source": "PORTABLE_GOAL",
        "native_goal_ref": "goals__create_goal:01a2ad4c-fc0f-7c12-a5b5-ef4586750678",
    }
    (RUN / "control/goal-card.json").write_text(json.dumps(goal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    wt_root = WORKSPACE / "research" / "_worktrees"
    lane_defs = [
        ("l1-professional-domain", "researcher", [f"{REL}/lanes/l1-professional-domain"], "wt-u1", "phase3/l1-professional-domain"),
        ("l2-original-design", "researcher", [f"{REL}/lanes/l2-original-design"], "wt-u2", "phase3/l2-original-design"),
        ("l3-upgrade-evolution", "researcher", [f"{REL}/lanes/l3-upgrade-evolution"], "wt-u3", "phase3/l3-upgrade-evolution"),
        ("l4-verifier", "verifier_readonly", [f"{REL}/lanes/l4-verifier"], "wt-u4", "phase3/l4-verifier"),
    ]
    lanes = [
        {"lane_id": lid, "role": role, "write_scope": scopes, "read_only": True, "canonical_writer": False,
         "worktree": str(wt_root / wt), "branch": branch, "base_commit": base, "single_lane_reason": None}
        for lid, role, scopes, wt, branch in lane_defs
    ]
    (RUN / "control/lanes.json").write_text(json.dumps({"lanes": lanes}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    defs = [
        ("T01", [], "l1-professional-domain", [f"{REL}/evidence"], "建立 source/歷史資料庫 5 roots 全部檔案 inventory（hash/lines/CJK/date/generation/keyword/duplicate）", "inventory + corpus map"),
        ("T02", [], "l2-original-design", [f"{REL}/ckrs"], "建立 CKRS brief/OutcomeContract、scope/registry 與 O0-O8 JIT dynamic DAG", "brief + jit-state + searches"),
        ("T03", ["T01"], "l1-professional-domain", [f"{REL}/lanes/l1-professional-domain"], "深讀 R4 專業技術文檔（Taleb、AQT v3.0、TW-ICT、ICT&SMC v3/v6、XQ&XS）建構專業域/能力/外部技術原始清冊", "lane report + claims"),
        ("T04", ["T01"], "l2-original-design", [f"{REL}/lanes/l2-original-design"], "深讀 R1/R2 原始工程與設計原意（SSOT、Spartoi/SEM8 遺產、SQS-THC/TW-ICT FSDT 流程）重建最初原始意圖/需求/痛點/產品域", "lane report + claims"),
        ("T05", ["T01"], "l3-upgrade-evolution", [f"{REL}/lanes/l3-upgrade-evolution"], "深讀 R3 + R5 升級規劃/舊版封存與 Phase1/2 baseline，建立原始→中期→最新 generation timeline 與 SWOF/FHS→AES 取代證據", "lane report + claims + timeline"),
        ("T06", ["T03", "T04", "T05"], "l3-upgrade-evolution", [f"{REL}/taxonomy"], "整合產品、技術、功能、能力域分類與 three-generation crosswalk（Main canonical synthesis）", "taxonomy + crosswalk"),
        ("T07", ["T03", "T04", "T05"], "l2-original-design", [f"{REL}/tools", f"{REL}/replacement"], "外部技術選型/現有輪子/開源工具清冊與 fresh web 查核；SWOF/FHS 未證需求以 AES 全棧/外部工具取代矩陣", "external stack matrix + replacement"),
        ("T08", ["T06", "T07"], "l3-upgrade-evolution", [f"{REL}/master-table", f"{REL}/deliverables"], "產生全域產品、技術、功能、能力域及外部技術整合總表（CSV/JSON/MD）與 generation/traceability matrix", "master table deliverables"),
        ("T09", ["T02", "T08"], "l3-upgrade-evolution", [f"{REL}/ckrs/research-report.md", f"{REL}/deliverables"], "撰寫 canonical 完整研究報告（覆蓋所有 dimensions、三代演進、域劃分、總表、證據與限制）", "research-report.md + deliverables"),
        ("T10", ["T08", "T09"], "l4-verifier", [f"{REL}/lanes/l4-verifier"], "fresh independent verifier 審查總表/報告/locator/claim ceiling/母數/世代與取代矩陣", "verifier report + claims"),
        ("T11", ["T09", "T10"], "l1-professional-domain", [f"{REL}/ckrs", f"{REL}/evidence"], "CKRS evidence verify/challenge、report-audit、ledger/coverage/source manifest/reverse audit/intent quotes、修正 verifier findings", "CKRS complete artifacts"),
        ("T12", ["T11"], "l4-verifier", [f"{REL}/control"], "AES plan import/binding/activation/grant/verify、CKRS/AES manifest verify、acceptance summary", "AES receipts + manifests"),
        ("T13", ["T12"], "l4-verifier", [f"{REL}/control", f"{REL}/README.md"], "同步 repo 鏡像、commit、push GitHub 並讀回最終遠端 HEAD 與關鍵檔 SHA-256", "git push + remote readback"),
    ]
    tasks = []
    for tid, deps, lane, scope_paths, expected, acceptance in defs:
        tasks.append({
            "task_id": tid, "depends_on": deps, "lane_id": lane, "write_scope": scope_paths,
            "expected": expected, "input_digest": dig(f"{PLAN}:{tid}:{expected}"),
            "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv#{tid}",
            "rollback_ref": f"git revert <commit-for-{tid}>; regenerate from control/state.db and scripts/",
        })
    plan = {
        "plan_id": PLAN, "goal_id": GOAL, "plan_version": 1, "status": "ACTIVE",
        "change_reason": "Initial Phase-3 global product/tech/function/capability domain and external integration total-table research plan",
        "tasks": tasks,
    }
    (RUN / "control/execplan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["task_id\tlane\tcanonical_writer\tdepends_on\twrite_scope\texpected\tacceptance_ref"]
    for t in tasks:
        lines.append("\t".join([t["task_id"], t["lane_id"], "Main", ",".join(t["depends_on"]) or "-", ",".join(t["write_scope"]), t["expected"], t["acceptance_ref"]]))
    (RUN / "TASKS.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (RUN / "PLAN.md").write_text(
        f"# PLAN — SQS-THC 全域產品/技術/功能/能力域與外部技術整合（Phase 3）\n\n"
        f"- Mission: `{MISSION}`\n- Goal: `{GOAL}`\n- Plan: `{PLAN}`\n- Base commit: `{base}`\n"
        + "- Created: 2026-12-26 (Asia/Taipei)\n\n"
        + "## Flow\n\n"
        + "`Goal/PLAN/TASKS → CKRS brief/O0–O8 dynamic DAG → 3 parallel source lanes (R4 professional / R1+R2 origin / R3+R5 evolution) "
        + "+ Main synthesis → global taxonomy & master tables → canonical report → fresh l4-verifier → fixes → CKRS/AES receipts → "
        + "workspace research canonical + repo mirror commit/push/readback`\n\n"
        + "## Operating rules\n\n"
        + "- Source scope is `source/歷史資料庫` 【1】–【5】 (680 files); Phase1/2 (workspace research folders) are baseline angle only.\n"
        + "- Main is the only canonical writer; `TASKS.tsv` lane is coordination/research lane; subagents write only their `lanes/<lane>/` outputs in their own worktree.\n"
        + "- `SWOF`/`FHS` are unimplemented, unverified bases; needs are replaced by AES full-stack/full-inner-chain or verified external tools.\n"
        + "- Preserve financial authority: `src/kernel/fsdt`, R02/R09/R00/R13/R16/R18; `FIN_ORDER=DENY`.\n"
        + "- All local receipts `TEST_ENV_ONLY`, `host_authenticity_verified=false`; no production/live/host attestation/R16/R18 claim.\n"
        + "- External web search evidence must record URL/date/limits and keep fresh vs R3-secondary separate.\n\n"
        + "## Exit\n\n"
        + "All T01–T13 artifacts + CKRS strict audit/manifest + AES activation/grant/verify + workspace research canonical + GitHub push/readback.\n",
        encoding="utf-8", newline="\n",
    )
    (RUN / "README.md").write_text(
        "# SQS-THC 全域產品、技術、功能、能力域及外部技術整合 — Phase 3 AES/CKRS LOOP\n\n"
        "Canonical report: `ckrs/research-report.md`\n"
        "Global master table: `deliverables/` (see `deliverables/GLOBAL_MASTER_TABLE.md` and CSV files)\n"
        "Plan: `PLAN.md`; tasks: `TASKS.tsv`; control: `control/`\n\n"
        "All local receipts are `TEST_ENV_ONLY`; not runtime/production/host attestation/R16/R18.\n",
        encoding="utf-8", newline="\n",
    )
    print(json.dumps({"ok": True, "base": base, "mission": MISSION, "goal": GOAL, "plan": PLAN, "tasks": len(tasks)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
