# day-15/release_check.py  - run:  python day-15/release_check.py
# Before you tag v1.0: every file a reviewer expects, plus a runbook with a rollback.
import pathlib
need = ["project/PLAN.md", "project/app.py", "project/Dockerfile", "project/ci.yml", "project/SLO.md", "project/RUNBOOK.md"]
rb = pathlib.Path("project/RUNBOOK.md")
if not rb.exists():
    rb.write_text("# Runbook\n\n## Deploy\n1. Merge to main: CI tests, then builds notes-api:<sha>.\n2. Run the new image; check GET /health.\n\n"
                  "## Roll back\n1. Run the previous image tag.\n2. Check GET /health and the 5xx rate.\n\n## On call\nAlert: 5xx > 5 % for 10 minutes or p95 > 1000 ms.\n")
    print("Wrote a starter project/RUNBOOK.md: edit it in your own words")
miss = [f for f in need if not pathlib.Path(f).exists()]
for f in need: print(("OK      " if f not in miss else "MISSING ") + f)
print("Runbook has a rollback:", "Roll back" in rb.read_text())
if not miss:
    print("Ready to release! Run:\n  git tag v1.0 && git push origin v1.0")
