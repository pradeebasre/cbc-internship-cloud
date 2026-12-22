# day-04/cost.py  - run:  python day-04/cost.py
# Cloud cost basics: pay per hour for compute, per GB for storage and data out. Practice prices, not a real price list.
import json
p = json.load(open("data/cloud_prices.json"))
H = p["hours_per_month"]
plan = {"vms": {"small": 2, "medium": 1}, "storage_gb": 100, "egress_gb": 50, "db": 1}
vm = sum(p["vm"][s]["per_hour"] * n * H for s, n in plan["vms"].items())
st = plan["storage_gb"] * p["storage_per_gb_month"]
eg = plan["egress_gb"] * p["egress_per_gb"]
db = plan["db"] * p["db_small_per_month"]
total = vm + st + eg + db
for k, v in [("Servers", vm), ("Storage", st), ("Data out", eg), ("Database", db), ("Total per month", total)]:
    print(f"{k:16} Rs {v:,.0f}")
# saving: stop the 2 small servers at night (12 hours a day)
save = p["vm"]["small"]["per_hour"] * 2 * H / 2
print(f"Stop the 2 small servers 12 h a day: save Rs {save:,.0f} ({save / total * 100:.0f} %)")
