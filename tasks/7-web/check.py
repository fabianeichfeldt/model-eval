# Ground truth is live: it is fetched from the GitHub API at check time (needs `gh` authenticated).
import datetime, json, re, subprocess, sys
try:
    t = open("answer.txt", encoding="utf-8").read()
except Exception:
    print("no answer.txt"); sys.exit(1)
r = json.loads(subprocess.check_output(["gh", "api", "repos/ollama/ollama/releases/latest"]))
tag = r["tag_name"]
ds = r["published_at"][:10]
d0 = datetime.date.fromisoformat(ds)
cands = set()
for k in (-1, 0, 1):  # allow +-1 day for timezones
    d = d0 + datetime.timedelta(days=k)
    cands |= {d.isoformat(), d.strftime("%B %-d, %Y"), d.strftime("%b %-d, %Y"), d.strftime("%-d %B %Y"),
              d.strftime("%B %-d %Y"), d.strftime("%d.%m.%Y")}
bare = tag.lstrip("v")
okt = re.search(r"(?<![\d.])" + re.escape(bare) + r"(?![\d])", t) is not None
okd = any(c.lower() in t.lower() for c in cands)
oku = "github.com/ollama/ollama" in t
print(f"ground truth: latest release = {tag}, published {ds}; answer has tag={okt} date={okd} url={oku}")
sys.exit(0 if okt and okd and oku else 1)
