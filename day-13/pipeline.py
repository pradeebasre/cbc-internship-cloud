# day-13/pipeline.py  - run:  python day-13/pipeline.py
# The pipeline, stage by stage, on your machine: lint the Dockerfile, run the tests, check the CI file, pick the image tag.
import subprocess, sys, yaml
def stage(name, ok):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}"); return ok
lint = subprocess.run([sys.executable, "day-06/check_dockerfile.py", "project/Dockerfile"], capture_output=True, text=True).stdout
ok1 = stage("Dockerfile lint (" + lint.strip().splitlines()[-1] + ")", "Score: 6 of 6" in lint)
t = subprocess.run([sys.executable, "day-12/test_api.py"], capture_output=True, text=True).stdout
ok2 = stage("Tests (" + t.strip().splitlines()[-1] + ")", "failed: 0" in t)
wf = yaml.safe_load(open("project/ci.yml"))
ok3 = stage("CI: build waits for test", wf["jobs"]["build"].get("needs") == "test")
ver = [l.split("APP_VERSION=")[1].split()[0] for l in open("project/Dockerfile") if "APP_VERSION=" in l][0]
print(f"Image tag: notes-api:{ver}")
print("Pipeline", "GREEN: ready to build and push" if ok1 and ok2 and ok3 else "RED: fix the failed stage first")
