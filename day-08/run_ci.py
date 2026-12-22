# day-08/run_ci.py  - run:  python day-08/run_ci.py
# Run the same steps as the GitHub Actions workflow, on your own machine, before you push.
import subprocess, sys, yaml
wf = yaml.safe_load(open("day-08/ci.yml"))
steps = wf["jobs"]["test"]["steps"]
on = wf.get(True) or wf.get("on")
print("Runs on:", ", ".join(on))
print("Steps:", len(steps))
r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "day-08", "-p", "test_*.py"], capture_output=True, text=True)
last = [l for l in r.stderr.strip().splitlines() if l][-2:]
print("Tests:", " | ".join(last))
print("CI would be", "GREEN" if r.returncode == 0 else "RED")
