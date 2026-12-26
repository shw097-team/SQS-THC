#!/usr/bin/env python3
"""Bootstrap Phase-4 GoalCard, ExecPlan, LaneMatrix, PLAN.md, TASKS.tsv."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
WORKSPACE = RUN.parents[1]
REPO = WORKSPACE / "repo" / "SQS-THC"
REL = "research/" + RUN.name
MISSION = "SQS-THC-AES-OSSREUSE-20261226"
GOAL = "goal-sqs-thc-oss-reuse-loop"
PLAN = "plan-sqs-thc-oss-reuse-loop"


def dig(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main() -> int:
    base = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()
    (RUN / "control").mkdir(parents=True, exist_ok=True)
    src = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\source\歷史資料庫"
    research = r"C:\Projects\Agent_Workspace\SQS-THC_Workspace\research"
    scope = {
        "scope_id": "scope:sqs-thc-oss-reuse-2026-12-26",
        "status": "RESOLVED",
        "authorization_basis": "USER_EXPLICIT_PHASE4_EXTERNAL_ADOPTION_MINIMAL_BUILD_RESEARCH_2026_12_26",
        "authorized_sources": [
            {"id": "R1_SQS_THC", "path": src + r"\【1】SQS-THC", "read_only": True, "role": "original_engineering_docs"},
            {"id": "R2_DESIGN_INTENT", "path": src + r"\【2】設計原意", "read_only": True, "role": "original_design_intent"},
            {"id": "R3_UPGRADE_PLAN", "path": src + r"\【3】升級規劃", "read_only": True, "role": "upgrade_planning"},
            {"id": "R4_PRO_TECH_DOC", "path": src + r"\【4】專業技術文檔", "read_only": True, "role": "professional_technical_corpora"},
            {"id": "R5_LEGACY_ARCHIVE", "path": src + r"\【5】舊版封存", "read_only": True, "role": "legacy_archive"},
            {"id": "R0_PHASE1", "path": research + r"\aes-ckrs-loop-sqs-thc-2026-12-25", "read_only": True, "role": "phase1_prior_research"},
            {"id": "R0_PHASE2", "path": research + r"\aes-ckrs-loop-sqs-thc-upgrade-2026-12-25", "read_only": True, "role": "phase2_upgrade_research"},
            {"id": "R0_PHASE3", "path": research + r"\aes-ckrs-loop-sqs-thc-global-domain-2026-12-26", "read_only": True, "role": "phase3_global_domain_research"},
        ],
        "write_scope": [REL],
        "public_web": "ALLOWED_SUPPLEMENTARY_FOR_EXTERNAL_TOOL_AND_INTEGRATION_SOLUTION_EVIDENCE_ONLY",
        "constraints": [
            "only authorized roots and public web search/fetch for external adoption evidence",
            "no credentials/secrets in artifacts/logs/git",
            "SWOF/FHS remain unimplemented and unverified as base; replace their requirements by AES full-stack/full-inner-chain or verified external tools",
            "preserve financial authority: src/kernel/fsdt, R02/R09/R00/R13/R16/R18, HG-KSEOS; FIN_ORDER=DENY",
            "no author-side design/local receipt/hash/CI/web-hit promoted to runtime/production/host attestation/R16/R18",
            "every external adoption claim separates license/version/Windows/probe/consumer/ProviderOFF/exit; none installed by research",
        ],
    }
    (RUN / "control/scope.json").write_text(json.dumps(scope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    goal = {
        "goal_id": GOAL, "mission_id": MISSION,
        "objective": (
            "以本 session SQS-THC Phase1–3 研究結果（意圖/原意/需求總表與全域研究鑑定；全域產品、技術、功能、能力域"
            "及外部技術整合總表與研究報告）為主角度，重新對 source/歷史資料庫 680 檔做研究分析、交叉比對、鑑定評估；"
            "整理 SQS-THC 哪些設計/基礎設施/產品/技術/功能/能力域可大幅整合導入外部開源、插件、工具、套件與實際整合"
            "方案的原生能力、證據、設計架構，避免重造輪子，讓我方自建僅最小、最簡、最薄、最快；產出逐域導入裁決總表"
            "與完整研究報告；SWOF/FHS 未證需求以 AES 全棧/全內鏈或已查核外部工具取代；完成 Goal/PLAN/TASKS、"
            "JIT+HARNESS+LOOP+動態 DAG、多子代理並行、AES/CKRS receipts、manifest，全部置於 workspace research，"
            "push GitHub shw097-team/SQS-THC 並讀回驗證。"
        ),
        "constraints": [
            "Phase1–3 研究結果為主角度；source/歷史資料庫 680 檔為授權基礎 corpus；不得改寫來源",
            "不得把 SWOF/FHS 當已實作基座；未證需求一律以 AES 全棧/全內鏈或已查核外部工具取代",
            "外部 OSS/工具/插件/整合方案必須列版本/官方來源/授權/整合模式/負例/退場；研究不等於安裝或 Qualified",
            "Main 是唯一 canonical writer；子代理只寫自己 disjoint lane 目錄",
            "不得把作者設計、local receipts、CI、hash、web hit 升格 runtime/production/host attestation/R16/R18",
            "所有本地 receipts TEST_ENV_ONLY、host_authenticity_verified=false；credential 不入檔",
        ],
        "verification": [
            "AES 1.0.0/AMBP r14 + CKRS 0.7.0 doctor VERIFIED_READBACK",
            "680 檔 corpus inventory 沿用並驗證（R1–R5 totals/世代校正）",
            "CKRS brief/O0–O8 JIT COMPLETE；O4 report-audit；O6 verifier challenge",
            "3 條研究 lane + 1 fresh verifier lane 並行、精確 locators/claims/commit",
            "逐域導入裁決總表（採用/薄adapter/條件試點/參考/不可取代）＋最小自建邊界表",
            "SWOF/FHS→AES/外部工具取代矩陣；外部方案實際整合架構（native capability/evidence/design pattern）",
            "canonical report 覆蓋 13 dimensions + 680 檔附錄；strict report-audit ok",
            "CKRS verify/challenge/report-audit/manifests + AES activation/grant/verify + acceptance summary",
            "GitHub push 成功且最終 remote HEAD 與 key files SHA-256 readback 一致",
        ],
        "stop_conditions": ["授權來源不可讀或超 scope", "CKRS/AES gate fail 無誠實處理", "衝突無 Owner 裁決時保留 HOLD", "GitHub readback 失敗", "使用者取消"],
        "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv",
        "scope_ref": scope["scope_id"], "source": "PORTABLE_GOAL",
        "native_goal_ref": "goals__create_goal:01a2ad4c-fc0f-7c12-a5b5-ef4586750678",
    }
    (RUN / "control" / "goal-card.json").write_text(json.dumps(goal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lanes_def = [
        ("l1-external-adoption", "researcher", [
            f"{REL}/lanes/l1-external-adoption", f"{REL}/evidence", f"{REL}/ckrs",
            f"{REL}/deliverables", f"{REL}/replacement", f"{REL}/tools", f"{REL}/taxonomy",
            f"{REL}/analysis", f"{REL}/README.md", f"{REL}/PLAN.md", f"{REL}/TASKS.tsv",
        ], "phase4/l1-external-adoption"),
        ("l2-minimal-core", "researcher", [f"{REL}/lanes/l2-minimal-core", f"{REL}/minimal-core"], "phase4/l2-minimal-core"),
        ("l3-source-wheels", "researcher", [f"{REL}/lanes/l3-source-wheels", f"{REL}/source-wheels"], "phase4/l3-source-wheels"),
        ("l4-verifier", "verifier_readonly", [f"{REL}/lanes/l4-verifier", f"{REL}/control"], "phase4/l4-verifier"),
    ]
    wtroot = WORKSPACE / "research" / "_worktrees"
    lanes = [{
        "lane_id": lid, "role": role, "write_scope": scopes, "read_only": True,
        "canonical_writer": False, "worktree": str(wtroot / lid.replace("l1-external-adoption", "wt-p4-u1").replace("l2-minimal-core", "wt-p4-u2").replace("l3-source-wheels", "wt-p4-u3").replace("l4-verifier", "wt-p4-u4")),
        "branch": branch, "base_commit": base, "single_lane_reason": None,
    } for lid, role, scopes, branch in lanes_def]
    # simpler deterministic worktree mapping
    for lane in lanes:
        mp = {
            "l1-external-adoption": "wt-p4-u1", "l2-minimal-core": "wt-p4-u2",
            "l3-source-wheels": "wt-p4-u3", "l4-verifier": "wt-p4-u4",
        }
        lane["worktree"] = str(wtroot / mp[lane["lane_id"]])
    (RUN / "control" / "lanes.json").write_text(json.dumps({"lanes": lanes}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    defs = [
        ("T01", [], "l1-external-adoption", [f"{REL}/evidence"], "驗證 680 檔 corpus inventory、世代校正與 Phase1–3 baseline lineage", "inventory + baseline lineage"),
        ("T02", [], "l1-external-adoption", [f"{REL}/ckrs"], "建立 CKRS brief/OutcomeContract、scope/registry、16 query ledgers 與 O0–O8 JIT dynamic DAG", "brief+jit+searches"),
        ("T03", ["T01"], "l1-external-adoption", [f"{REL}/lanes/l1-external-adoption"], "外部開源/插件/工具/套件與實際整合方案調研：逐域找成熟 native capability/evidence/architecture，含 web 查核、整合模式與退場", "lane l1 report+claims"),
        ("T04", ["T01"], "l2-minimal-core", [f"{REL}/lanes/l2-minimal-core"], "導出 SQS-THC 不可外包的最小金融/治理/證據核心與最薄自建清單，以及可刪/可薄化/可外包邊界", "lane l2 report+claims"),
        ("T05", ["T01"], "l3-source-wheels", [f"{REL}/lanes/l3-source-wheels"], "讀 R3/R4/R5/R1/R2 與 Phase2/3 的具名輪子/工具/插件/整合方案與 440 registry，交叉比對實際可導入清單與衝突", "lane l3 report+claims"),
        ("T06", ["T03", "T04", "T05"], "l1-external-adoption", [f"{REL}/taxonomy"], "建立外部導入決策 taxonomy（DIRECT_ADOPT/THIN_ADAPTER/EVAL_PILOT/REFERENCE/DO_NOT_BUILD/MUST_SELF_KEEP）與逐域對映", "taxonomy"),
        ("T07", ["T06"], "l1-external-adoption", [f"{REL}/deliverables", f"{REL}/replacement", f"{REL}/tools"], "產出完整外部導入裁決總表、最小自建清單、SWOF/FHS→AES/外部工具矩陣、外部方案整合證據", "master table + minimal self-build + replacement"),
        ("T08", ["T02", "T07"], "l1-external-adoption", [f"{REL}/ckrs/research-report.md", f"{REL}/deliverables"], "撰寫 canonical 研究報告（13 dims、逐域裁決、實際整合藍圖、最小自建、證據/限制）及中文檔名交付", "research-report.md + deliverables"),
        ("T09", ["T07", "T08"], "l4-verifier", [f"{REL}/lanes/l4-verifier"], "fresh l4-verifier 審查報告/總表/locators/claim ceiling/外部 tool 證據/最小自建邊界/母數", "verifier report+claims"),
        ("T10", ["T08", "T09"], "l1-external-adoption", [f"{REL}/ckrs"], "CKRS evidence-verify/challenge、strict report-audit、evidence ledger/coverage/reverse audit/intent quotes/source manifest/delivery manifest", "CKRS final artifacts"),
        ("T11", ["T10"], "l4-verifier", [f"{REL}/control"], "AES plan import/binding/activation/grant/verify、loop audit 保留、AES root manifest、acceptance summary", "AES receipts/manifests"),
        ("T12", ["T11"], "l4-verifier", [f"{REL}/control", f"{REL}/README.md"], "sync repo mirror、commit、push GitHub 並讀回最終 remote HEAD 與關鍵檔 SHA-256", "push+readback"),
    ]
    tasks = []
    for tid, deps, lane, scope_paths, expected, _ in defs:
        tasks.append({
            "task_id": tid, "depends_on": deps, "lane_id": lane, "write_scope": scope_paths,
            "expected": expected, "input_digest": dig(f"{PLAN}:{tid}:{expected}"),
            "acceptance_ref": f"{REL}/analysis/acceptance-cases.tsv#{tid}",
            "rollback_ref": f"git revert <commit-for-{tid}>; regenerate from control/state.db and scripts/",
        })
    plan = {"plan_id": PLAN, "goal_id": GOAL, "plan_version": 1, "status": "ACTIVE",
            "change_reason": "Initial Phase-4 external OSS/tool adoption and minimal self-build research plan", "tasks": tasks}
    (RUN / "control" / "execplan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["task_id\tlane\tcanonical_writer\tdepends_on\twrite_scope\texpected\tacceptance_ref"]
    for t in tasks:
        lines.append("\t".join([t["task_id"], t["lane_id"], "Main", ",".join(t["depends_on"]) or "-", ",".join(t["write_scope"]), t["expected"], t["acceptance_ref"]]))
    (RUN / "TASKS.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (RUN / "PLAN.md").write_text(
        f"# PLAN — SQS-THC 外部能力最大化導入與最小自建（Phase 4）\n\n"
        f"- Mission: `{MISSION}`\n- Goal: `{GOAL}`\n- Plan: `{PLAN}`\n- Base commit: `{base}`\n"
        "- Created: 2026-12-26 (Asia/Taipei)\n\n"
        "## Flow\n\n"
        "`Goal/PLAN/TASKS → CKRS brief/O0–O8 DAG → 3 parallel lanes (external adoption / minimal financial core / source wheels) "
        "+ Main synthesis → adoption taxonomy & master table → canonical report → fresh l4-verifier → fixes → CKRS/AES receipts → "
        "workspace research canonical + repo mirror push/readback`\n\n"
        "## Rules\n\n"
        "- Phase1–3 results are principal angle; source/歷史資料庫 680 files are authorized base corpus.\n"
        "- SWOF/FHS are unverified/unimplemented bases; replace needs by AES full-stack/full-inner-chain or verified external tools.\n"
        "- Preserve protected financial core: src/kernel/fsdt, R02/R09/R00/R13/R16/R18, HG-KSEOS, FIN_ORDER=DENY.\n"
        "- Main only canonical writer; task lane column is coordination/research lane; subagents write only their lanes/<lane>/.\n"
        "- All external adoption claims distinguish official source/version/license/probe/Windows/consumer/ProviderOFF/rollback; research ≠ install/qualified.\n"
        "- All local receipts TEST_ENV_ONLY, host_authenticity_verified=false; no production/live/host/R16/R18 claim.\n\n"
        "## Exit\n\n"
        "All T01–T12 artifacts + CKRS strict audit/verify/manifests + AES activation/grant/verify + workspace research canonical + GitHub push/readback.\n",
        encoding="utf-8", newline="\n",
    )
    (RUN / "README.md").write_text(
        "# SQS-THC 外部開源／工具／整合方案最大化導入與最小自建 — Phase 4（AES/CKRS LOOP）\n\n"
        "Canonical report: `ckrs/research-report.md`\n"
        "Deliverables: `deliverables/`\n"
        "Plan/tasks/control: `PLAN.md`, `TASKS.tsv`, `control/`\n\n"
        "All local receipts are `TEST_ENV_ONLY`; not runtime/production/host attestation/R16/R18.\n",
        encoding="utf-8", newline="\n",
    )
    print({"ok": True, "base": base, "mission": MISSION, "goal": GOAL, "plan": PLAN, "tasks": len(tasks)})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
