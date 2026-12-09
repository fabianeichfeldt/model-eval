# Ground truth is live: fetched with `gh api` at check time (needs an authenticated gh). 7 facts, equal weight.
import datetime, json, subprocess, sys


def done(score, msg):
    print(msg[:390]); print(f"SCORE={score:.3f}"); sys.exit(0 if score >= 0.8 else 1)


def gh(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True, timeout=120))


try:
    a = json.load(open("answer.json", encoding="utf-8"))
    assert isinstance(a, dict)
except Exception as e:
    done(0, f"answer.json missing or invalid: {type(e).__name__}")

day = lambda s: datetime.date.fromisoformat(s[:10])
norm = lambda t: str(t or "").strip().lstrip("vV")

repos = {"deno": "denoland/deno", "typescript": "microsoft/TypeScript"}
truth = {}
for key, repo in repos.items():
    latest = gh(f"repos/{repo}/releases/latest")
    ok = [(latest["tag_name"], latest["published_at"])]
    # A release published in the last 24 h may postdate the agent's run: accept the previous Latest too.
    if datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(latest["published_at"].replace("Z", "+00:00")) < datetime.timedelta(hours=24):
        prev = [r for r in gh(f"repos/{repo}/releases?per_page=10") if not r["draft"] and not r["prerelease"] and r["tag_name"] != latest["tag_name"]]
        if prev:
            ok.append((prev[0]["tag_name"], prev[0]["published_at"]))
    truth[key] = ok

facts = {}
chosen = {}
for key in repos:
    ans = a.get(key) if isinstance(a.get(key), dict) else {}
    match = next(((t, p) for t, p in truth[key] if norm(t) == norm(ans.get("tag"))), None)
    facts[f"{key}_tag"] = match is not None
    t, p = match or truth[key][0]
    chosen[key] = day(p)
    try:
        facts[f"{key}_date"] = abs((day(str(ans.get("date"))) - day(p)).days) <= 1
    except ValueError:
        facts[f"{key}_date"] = False
want_days = abs((chosen["deno"] - chosen["typescript"]).days)
try:
    facts["days_between"] = abs(int(a.get("days_between")) - want_days) <= 1
except (TypeError, ValueError):
    facts["days_between"] = False
pub = subprocess.check_output(["gh", "api", "--paginate", "repos/denoland/deno/releases?per_page=100", "--jq",
                               ".[] | select(.draft == false and .prerelease == false) | .published_at"],
                              text=True, timeout=300).split()
n2025 = sum(1 for x in pub if x.startswith("2025"))
try:
    facts["deno_releases_2025"] = int(a.get("deno_releases_2025")) == n2025
except (TypeError, ValueError):
    facts["deno_releases_2025"] = False
older = "denoland/deno" if chosen["deno"] < chosen["typescript"] else "microsoft/TypeScript"
lic = gh(f"repos/{older}")["license"]["spdx_id"]
facts["older_repo_license"] = str(a.get("older_repo_license", "")).strip().lower() == lic.lower()
score = sum(facts.values()) / len(facts)
done(score, f"truth: deno {truth['deno'][0][0]} {truth['deno'][0][1][:10]}, TypeScript {truth['typescript'][0][0]} "
     f"{truth['typescript'][0][1][:10]}, days {want_days}, deno 2025 releases {n2025}, older {older} {lic}. "
     f"wrong: {', '.join(k for k, v in facts.items() if not v) or 'none'}")
