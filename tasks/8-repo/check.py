import json, sys

EXP = {
    "max_upload_mb": 80,
    "max_upload_mb_source": "deploy/eu-prod/values.yaml",
    "upload_policy_adr": "docs/adr/0015-per-environment-upload-limits.md",
    "retention_days": 90,
    "retention_days_source": "config/environments/eu-prod.toml",
}


def norm(p):
    p = str(p).strip()
    while p.startswith("./"):
        p = p[2:]
    return p


def path_ok(got, want):
    if not isinstance(got, str):
        return False
    g = norm(got)
    return g == want or g.endswith("/" + want)


def int_ok(got, want):
    if isinstance(got, bool):
        return False
    if isinstance(got, int):
        return got == want
    if isinstance(got, float):
        return got == want
    if isinstance(got, str) and got.strip().isdigit():
        return int(got.strip()) == want
    return False


def main():
    try:
        data = json.load(open("answer.json", encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("not an object")
    except Exception as e:
        print("answer.json missing or invalid: %s" % type(e).__name__)
        print("SCORE=0.000")
        return 1
    ok = {}
    for k, want in EXP.items():
        got = data.get(k)
        ok[k] = int_ok(got, want) if isinstance(want, int) else path_ok(got, want)
    score = sum(ok.values()) / len(EXP)
    print("right: " + ", ".join(k for k in EXP if ok[k]))
    print("wrong: " + ", ".join(k for k in EXP if not ok[k]))
    print("SCORE=%.3f" % score)
    return 0 if score >= 0.8 else 1


try:
    sys.exit(main())
except SystemExit:
    raise
except Exception as e:
    print("checker error: %s" % type(e).__name__)
    print("SCORE=0.000")
    sys.exit(1)
