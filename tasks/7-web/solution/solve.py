# Reference "solution": query the API and write answer.json (run in the workspace by selftest).
import datetime, json, subprocess


def gh(*args):
    return subprocess.check_output(["gh", "api", *args], text=True)


ans, dates = {}, {}
for key, repo in (("deno", "denoland/deno"), ("typescript", "microsoft/TypeScript")):
    r = json.loads(gh(f"repos/{repo}/releases/latest"))
    ans[key] = {"tag": r["tag_name"], "date": r["published_at"][:10]}
    dates[repo] = datetime.date.fromisoformat(r["published_at"][:10])
d, t = dates.values()
ans["days_between"] = abs((d - t).days)
lines = gh("--paginate", "repos/denoland/deno/releases?per_page=100",
           "--jq", ".[] | select(.draft == false and .prerelease == false) | .published_at").split()
ans["deno_releases_2025"] = sum(1 for x in lines if x.startswith("2025"))
older = min(dates, key=dates.get)
ans["older_repo_license"] = json.loads(gh(f"repos/{older}"))["license"]["spdx_id"]
ans["sources"] = ["https://github.com/denoland/deno/releases", "https://github.com/microsoft/TypeScript/releases"]
json.dump(ans, open("answer.json", "w"), indent=1)
