# day-05/health_check.py  - run:  python day-05/health_check.py
# Python for ops: read a server list, flag what needs action, write a report a human can read.
import csv
LIMIT = {"cpu_pct": 85, "mem_pct": 90, "disk_pct": 80}
rows = list(csv.DictReader(open("data/servers.csv")))
alerts = []
for r in rows:
    for k, lim in LIMIT.items():
        if int(r[k]) >= lim: alerts.append((r["name"], r["env"], k.replace("_pct", ""), int(r[k])))
print(f"Servers checked: {len(rows)}")
print(f"Alerts: {len(alerts)}")
for a in alerts: print(f"  {a[0]} ({a[1]}): {a[2]} at {a[3]} %")
prod = sorted({a[0] for a in alerts if a[1] == "prod"})
print("Prod servers that need action first:", ", ".join(prod) or "none")
with open("report_health.md", "w") as f:
    f.write("# Server health\n\n" + "\n".join(f"- {a[0]} {a[2]} {a[3]} %" for a in alerts) + "\n")
print("Saved report_health.md")
