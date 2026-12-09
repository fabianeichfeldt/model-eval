import json, sys
try:
    data = json.load(open("out.json", encoding="utf-8"))
except Exception as e:
    print("bad/missing json:", e); sys.exit(1)
exp = [
    ("2026-11-04", "Move the main bake to a night shift (02:00-08:00)"),
    ("2026-11-09", "Sign a 12-month flour contract with the regional mill"),
    ("2026-11-21", "Retire the paper loyalty cards: use the app stamp instead"),
]
if not isinstance(data, list) or len(data) != 3:
    print("expected a list of 3"); sys.exit(1)
for o, (d, t) in zip(data, exp):
    if not isinstance(o, dict) or o.get("date") != d or str(o.get("decision", "")).strip() != t:
        print("mismatch:", o, "expected", d, t); sys.exit(1)
print("ok")
