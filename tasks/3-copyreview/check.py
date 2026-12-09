import re, sys
try:
    t = open("review.md", encoding="utf-8").read().lower()
except Exception:
    print("no review.md"); sys.exit(1)
tells = {
    "fast-paced": r"fast-paced|in today",
    "not-just": r"not just|it's not|negat|contrast",
    "triad": r"faster, smarter|triad|rule of three|three adjectives|list of three|three-part|series of three",
    "delve": r"delve",
    "emdash": r"dash",  # must be named as a problem, not just quoted
    "closer": r"changes everything|one-line|dramatic|closer|closing line",
}
hit = [k for k, p in tells.items() if re.search(p, t)]
print(f"{len(hit)}/6 planted tells found: {hit}")
print(f"SCORE={len(hit)/6:.3f}")
sys.exit(0 if len(hit) >= 4 else 1)  # pass = 4+ of 6; SCORE gives partial credit
