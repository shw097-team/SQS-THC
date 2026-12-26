#!/usr/bin/env python3
"""Align Phase-3 ExecPlan/LaneMatrix write scopes so every task scope is inside one disjoint lane."""

from __future__ import annotations

import json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
REL = "research/" + RUN.name

MAP = {
    "T01": ("l1-professional-domain", [f"{REL}/evidence"]),
    "T02": ("l2-original-design", [f"{REL}/ckrs"]),
    "T03": ("l1-professional-domain", [f"{REL}/lanes/l1-professional-domain"]),
    "T04": ("l2-original-design", [f"{REL}/lanes/l2-original-design"]),
    "T05": ("l3-upgrade-evolution", [f"{REL}/lanes/l3-upgrade-evolution"]),
    "T06": ("l3-upgrade-evolution", [f"{REL}/taxonomy"]),
    "T07": ("l2-original-design", [f"{REL}/tools", f"{REL}/replacement"]),
    "T08": ("l3-upgrade-evolution", [f"{REL}/deliverables"]),
    "T09": ("l2-original-design", [f"{REL}/ckrs/research-report.md"]),
    "T10": ("l4-verifier", [f"{REL}/lanes/l4-verifier"]),
    "T11": ("l2-original-design", [f"{REL}/ckrs"]),
    "T12": ("l4-verifier", [f"{REL}/control"]),
    "T13": ("l4-verifier", [f"{REL}/control", f"{REL}/README.md"]),
}

LANE_SCOPES = {
    "l1-professional-domain": [f"{REL}/lanes/l1-professional-domain", f"{REL}/evidence"],
    "l2-original-design": [f"{REL}/lanes/l2-original-design", f"{REL}/ckrs", f"{REL}/tools", f"{REL}/replacement"],
    "l3-upgrade-evolution": [f"{REL}/lanes/l3-upgrade-evolution", f"{REL}/taxonomy", f"{REL}/deliverables"],
    "l4-verifier": [f"{REL}/lanes/l4-verifier", f"{REL}/control", f"{REL}/README.md"],
}

plan = json.loads((RUN / "control" / "execplan.json").read_text(encoding="utf-8"))
for t in plan["tasks"]:
    lane, scope = MAP[t["task_id"]]
    t["lane_id"] = lane
    t["write_scope"] = scope
plan["change_reason"] = "Align Phase-3 task write scopes to four disjoint lanes after activation scope check"
(RUN / "control" / "execplan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

lines = ["task_id\tlane\tcanonical_writer\tdepends_on\twrite_scope\texpected\tacceptance_ref"]
for t in plan["tasks"]:
    lines.append("\t".join([
        t["task_id"], t["lane_id"], "Main",
        ",".join(t["depends_on"]) or "-",
        ",".join(t["write_scope"]), t["expected"], t["acceptance_ref"],
    ]))
(RUN / "TASKS.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

lanes = json.loads((RUN / "control" / "lanes.json").read_text(encoding="utf-8"))
for lane in lanes["lanes"]:
    lane["write_scope"] = LANE_SCOPES[lane["lane_id"]]
(RUN / "control" / "lanes.json").write_text(json.dumps(lanes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print({"ok": True, "lanes": list(LANE_SCOPES), "tasks": len(plan["tasks"])})
