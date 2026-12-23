# day-11/plan_project.py  - run:  python day-11/plan_project.py
# Project week: plan the Notes API you will ship. Writes project/PLAN.md and lists what each day adds.
import pathlib
P = pathlib.Path("project"); P.mkdir(exist_ok=True)
plan = {
    "Goal": "A small Notes API that anyone on the team can run, test and ship with one command.",
    "Endpoints": ["GET /health", "GET /notes", "POST /notes (JSON: text)"],
    "Ship steps": ["Day 12: API + tests", "Day 13: Dockerfile + CI pipeline", "Day 14: logs, SLO and an alert rule", "Day 15: release check + runbook"],
    "Done means": ["tests pass in CI", "image builds with a fixed tag", "health check answers", "runbook says how to roll back"],
}
md = "# Notes API: plan\n"
for k, v in plan.items():
    md += f"\n## {k}\n" + ("\n".join(f"- {x}" for x in v) if isinstance(v, list) else v) + "\n"
(P / "PLAN.md").write_text(md)
print(md)
print("Saved project/PLAN.md")
