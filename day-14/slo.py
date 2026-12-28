# day-14/slo.py  - run:  python day-14/slo.py
# Monitoring: from raw logs to an SLO. Error rate, p95 latency, the error budget and one alert rule.
import os, re, statistics
pat = re.compile(r'"\w+ (\S+) HTTP/1.1" (\d{3}) \d+ (\d+)ms$')
rows = [(m.group(1), int(m.group(2)), int(m.group(3))) for m in map(pat.search, open("data/access.log")) if m]
n = len(rows); errs = sum(1 for r in rows if r[1] >= 500)
lat = sorted(r[2] for r in rows)
p95 = lat[int(0.95 * n) - 1]
print(f"Requests: {n} | 5xx errors: {errs} ({errs / n * 100:.1f} %)")
print(f"Latency: median {statistics.median(lat):.0f} ms, p95 {p95} ms")
SLO = 99.0
avail = (n - errs) / n * 100
budget = n * (100 - SLO) / 100
print(f"Availability {avail:.1f} % vs SLO {SLO} %: budget {budget:.0f} errors, used {errs} ({errs / budget * 100:.0f} %)")
worst = max(sorted({p for p, _, _ in rows}), key=lambda p: sum(1 for r in rows if r[0] == p and r[1] >= 500))
print("Path with the most 5xx:", worst)
print("Alert rule: page the on-call person when 5xx > 5 % for 10 minutes or p95 > 1000 ms")
os.makedirs("project", exist_ok=True)
with open("project/SLO.md", "w") as f:
    f.write(f"# SLO\n\n- Target availability {SLO} %\n- Now {avail:.1f} %\n- p95 {p95} ms\n- Worst path {worst}\n")
print("Saved project/SLO.md")
