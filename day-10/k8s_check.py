# day-10/k8s_check.py  - run:  python day-10/k8s_check.py
# Kubernetes basics: read a Deployment, check it, and work out how many pods a busy day needs.
import math, yaml
d = yaml.safe_load(open("day-10/deployment.yaml")); c = d["spec"]["template"]["spec"]["containers"][0]
print("Deployment:", d["metadata"]["name"], "| replicas:", d["spec"]["replicas"], "| image:", c["image"])
checks = [("image has a version tag", ":" in c["image"] and not c["image"].endswith(":latest")),
          ("cpu + memory requests and limits", all(k in c.get("resources", {}) for k in ("requests", "limits"))),
          ("readiness probe", "readinessProbe" in c), ("liveness probe", "livenessProbe" in c),
          ("2 or more replicas", d["spec"]["replicas"] >= 2)]
for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
cpu_req = int(c["resources"]["requests"]["cpu"].rstrip("m"))
print(f"3 pods reserve {3 * cpu_req}m CPU = {3 * cpu_req / 1000:.2f} cores")
peak, per_pod = 900, 120   # requests per second at peak, and what one pod can serve
pods = math.ceil(peak / (per_pod * 0.7))   # keep each pod at 70 % or less
print(f"Peak {peak} req/s at {per_pod} req/s per pod (70 % target): {pods} pods")
