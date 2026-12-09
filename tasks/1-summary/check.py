import re, sys
try:
    lines = [l for l in open("summary.md", encoding="utf-8").read().splitlines() if l.strip()]
except Exception:
    print("no summary.md"); sys.exit(1)
bullets = [l for l in lines if re.match(r"^\s*[-*] ", l)]
if len(bullets) == 5 and len(lines) == 5:
    print("5 bullets (content is graded by the judge)"); sys.exit(0)
print(f"{len(bullets)} bullets, {len(lines)} nonblank lines"); sys.exit(1)
