import sys
try:
    t = open("answer.txt", encoding="utf-8").read()
except Exception:
    print("no answer.txt"); sys.exit(1)
f = "0008-pro-plan-founding-member-period" in t
dates = ("2027-03-31", "31.03.2027", "31 March 2027", "March 31, 2027", "31/03/2027")
d = any(x in t for x in dates)
print(f"file={f} date={d}")
sys.exit(0 if f and d else 1)
