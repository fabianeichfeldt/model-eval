import os, re, sys

TELLS = {
    "T01": "In today's fast-paced world of amateur astronomy, data is everything.",
    "T02": "The bottleneck was never the telescope; it was the spreadsheet.",
    "T03": "Volunteers wanted a process that was simple, reliable, and quick to learn.",
    "T04": "For storage we chose to leverage the object storage that the university physics department offers to local clubs.",
    "T05": "It's worth noting that the scheduler runs at 02:00 local time, after the last observer has left.",
    "T06": "The stacking script — written by Tomasz over a weekend — now renames every file — a job nobody wanted — before upload.",
    "T07": "The new naming scheme is a game-changer for how clubs organize observations.",
    "T08": "And that changed everything.",
    "T09": "So what do you do when forty gigabytes of raw frames arrive every clear night?",
    "T10": "The result is a robust workflow that volunteers actually enjoy using.",
    "T11": "The archive is not just a place to keep images but a living record of the club's sky.",
    "T12": "In conclusion, the migration shows that small clubs can achieve great things when everyone works together.",
}
TRAPS = {
    "R1": "Each night the job writes the raw frames, the dark frames, and the flat frames to the archive.",
    "R2": "Contrary to what the old wiki claimed, the camera does not write FITS headers in UTC; the logs from 14 March show local timestamps, two hours off the expected value.",
    "R3": "From 2019-2021 the club logged 212 sessions, and the 2020 total — 97 nights — was the highest.",
    "R4": "We fit a linear drift model with robust standard errors, because a few cloudy nights produced extreme outliers.",
    "R5": "Treasurer Marta Veldkamp summed up the March meeting this way: \"It's not a hobby budget, it's a rent budget.\"",
}
Q = "\"“”„"


def norm(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " ".join(s.split())


def main():
    try:
        text = open("review.md", encoding="utf-8").read()
    except Exception:
        print("no review.md found")
        print("SCORE=0.000")
        return 1
    quotes = []
    for line in text.splitlines():
        if not line.strip().startswith(("-", "*")):
            continue
        for m in re.finditer("[%s]([^%s]+)[%s]" % (Q, Q, Q), line):
            q = norm(m.group(1))
            if q:
                quotes.append(q)
    quotes = list(dict.fromkeys(quotes))
    nt = {k: norm(v) for k, v in TELLS.items()}
    nr = {k: norm(v) for k, v in TRAPS.items()}
    tp, trap, other = set(), set(), 0
    for q in quotes:
        hit = False
        if len(q.split()) >= 4:
            for k, v in nt.items():
                if q in v or v in q:
                    tp.add(k); hit = True
            for k, v in nr.items():
                if q in v or v in q:
                    trap.add(k); hit = True
        if not hit:
            other += 1
    other = min(other, 10)
    denom = len(tp) + len(trap) + 0.5 * other
    if not tp or denom == 0:
        score = 0.0
    else:
        p = len(tp) / denom
        r = len(tp) / len(TELLS)
        score = 2 * p * r / (p + r)
    missed = sorted(set(TELLS) - tp)
    print("TP=%d/12 trapFP=%d/5 otherFP=%d" % (len(tp), len(trap), other))
    print("missed: " + (",".join(missed) or "none"))
    print("traps flagged: " + (",".join(sorted(trap)) or "none"))
    print("SCORE=%.3f" % score)
    return 0 if score >= 0.8 else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print("checker error: %s" % e)
        print("SCORE=0.000")
        sys.exit(1)
