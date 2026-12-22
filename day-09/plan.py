# day-09/plan.py  - run:  python day-09/plan.py
# Infrastructure as code: compare what you WANT (desired.yaml) with what EXISTS (current.json) and print a plan,
# the way terraform plan does: + create, ~ change, - destroy.
import json, yaml
want = yaml.safe_load(open("data/desired.yaml")); have = json.load(open("data/current.json"))
plan = []
for kind in ("servers", "buckets"):
    w, h = want.get(kind, {}), have.get(kind, {})
    for name in sorted(set(w) | set(h)):
        if name not in h: plan.append(("+", kind, name, w[name]))
        elif name not in w: plan.append(("-", kind, name, h[name]))
        elif w[name] != h[name]: plan.append(("~", kind, name, {k: f"{h[name].get(k)} -> {v}" for k, v in w[name].items() if h[name].get(k) != v}))
for sign, kind, name, detail in plan: print(f"  {sign} {kind[:-1]} {name} {detail}")
n = lambda s: sum(1 for p in plan if p[0] == s)
print(f"Plan: {n('+')} to add, {n('~')} to change, {n('-')} to destroy.")
risky = [p[2] for p in plan if p[1] == "buckets" and p[3].get("public") is True]
print("Check before apply: public bucket ->", ", ".join(risky) or "none")
