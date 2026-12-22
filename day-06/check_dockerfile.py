# day-06/check_dockerfile.py  - run:  python day-06/check_dockerfile.py
# A small Dockerfile linter: the 6 rules a reviewer checks first. Works without Docker installed.
import re, sys
f = sys.argv[1] if len(sys.argv) > 1 else "day-06/Dockerfile"
lines = [l.strip() for l in open(f) if l.strip() and not l.startswith("#")]
src = "\n".join(lines)
frm = re.search(r"^FROM (\S+)", src, re.M).group(1)
rules = [
    ("Base image has a fixed tag (not latest)", ":" in frm and not frm.endswith(":latest")),
    ("Slim or alpine base image", "slim" in frm or "alpine" in frm),
    ("pip uses --no-cache-dir", all("--no-cache-dir" in l for l in lines if "pip install" in l)),
    ("Runs as a non-root USER", bool(re.search(r"^USER (?!root)", src, re.M))),
    ("EXPOSE names the port", "EXPOSE" in src),
    ("HEALTHCHECK is set", "HEALTHCHECK" in src),
]
for name, ok in rules: print(("PASS " if ok else "FAIL ") + name)
print(f"Score: {sum(ok for _, ok in rules)} of {len(rules)}")
