# day-03/http_codes.py  - run:  python day-03/http_codes.py
# HTTP from the server side: methods, paths and status codes in a real access log.
import re
from collections import Counter

pat = re.compile(r'^(\S+) .*"(\w+) (\S+) HTTP/1.1" (\d{3}) \d+ (\d+)ms$')
rows = [pat.match(l).groups() for l in open("data/access.log") if pat.match(l)]
codes = Counter(r[3] for r in rows)
print("Requests:", len(rows))
for c in sorted(codes): print(f"  {c}: {codes[c]}")
ok = sum(v for c, v in codes.items() if c.startswith(("2", "3")))
print(f"Success rate (2xx + 3xx): {ok / len(rows) * 100:.1f} %")
nf = Counter(r[2] for r in rows if r[3] == "404").most_common(1)[0]
print(f"Most 404s: {nf[0]} ({nf[1]})")
print("Methods:", dict(Counter(r[1] for r in rows)))
