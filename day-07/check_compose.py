# day-07/check_compose.py  - run:  python day-07/check_compose.py
# Read a Compose file like Docker does and check it: ports, start order, health, saved data, no password in the file.
import yaml
c = yaml.safe_load(open("day-07/compose.yaml"))
s = c["services"]
print("Services:", ", ".join(s))
print("Ports open to the outside:", [p for v in s.values() for p in v.get("ports", [])])
checks = [
    ("web waits for a healthy db", s["web"].get("depends_on", {}).get("db", {}).get("condition") == "service_healthy"),
    ("db has a healthcheck", "healthcheck" in s["db"]),
    ("db data is on a named volume", any(v.split(":")[0] in c.get("volumes", {}) for v in s["db"].get("volumes", []))),
    ("no plain password in the file", "PASSWORD:" not in open("day-07/compose.yaml").read().replace("PASSWORD_FILE:", "")),
    ("images have fixed tags", all(":" in v["image"] and not v["image"].endswith(":latest") for v in s.values() if "image" in v)),
]
for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"Score: {sum(ok for _, ok in checks)} of {len(checks)}")
