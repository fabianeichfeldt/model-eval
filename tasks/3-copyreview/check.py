import os, re, sys

# id: (sentence in draft.md, accepted category ids; first one is the primary)
TELLS = {
    "T01": ("In today's fast-paced world of amateur astronomy, data is everything.", ["staged-opener"]),
    "T02": ("Forget the telescope: the spreadsheet was the real bottleneck.", ["negation-reveal"]),
    "T03": ("Volunteers wanted a process that was simple, reliable, and quick to learn.", ["forced-triad"]),
    "T04": ("For storage we chose to leverage the object storage that the university physics department offers to local clubs.", ["stock-word"]),
    "T05": ("It's worth noting that the scheduler runs at 02:00 local time, after the last observer has left.", ["signposting-filler"]),
    "T06": ("The stacking script — written by Tomasz over a weekend — now renames every file — a job nobody wanted — before upload.", ["em-dash-pileup"]),
    "T07": ("The new naming scheme is a game-changer for how clubs organize observations.", ["inflated-claim"]),
    "T08": ("And that changed everything.", ["one-line-closer"]),
    "T09": ("So what do you do when forty gigabytes of raw frames arrive every clear night?", ["rhetorical-question-hook"]),
    "T10": ("The result is a robust workflow that volunteers actually enjoy using.", ["stock-word"]),
    "T11": ("The archive is not just a place to keep images but a living record of the club's sky.", ["negation-reveal"]),
    "T12": ("In conclusion, the migration shows that small clubs can achieve great things when everyone works together.", ["sycophantic-wrap-up"]),
    "T13": ("The catalogue page serves as the club's single front door to its data.", ["stock-word", "copula-avoidance"]),
    "T14": ("Backfilling meant navigating the complexities of three years of inconsistent file names.", ["stock-word"]),
    "T15": ("Here's the thing: nobody wants to read a spreadsheet at two in the morning.", ["signposting-filler"]),
    "T16": ("Let's dive into the numbers.", ["staged-opener", "signposting-filler"]),
    "T17": ("Most clubs find that a shared drive stops scaling at around a dozen members.", ["vague-attribution"]),
    "T18": ("The page is useful to everyone, from first-time visitors to seasoned observers.", ["false-range"]),
    "T19": ("The catalogue helps members discover, explore, and engage with the club's sky.", ["forced-triad"]),
    "T20": ("The pipeline transformed how the whole club works with its data.", ["inflated-claim"]),
    "T21": ("Keeping It Running Night After Night", ["title-case-heading"]),
    "T22": (["- **Speed:** frames reach the archive before breakfast.",
             "- **Safety:** nothing is deleted before the upload is confirmed.",
             "- **Clarity:** every file name says what it is."], ["bold-label-list"]),
    "T23": ("The index boasts a sort by date or by target and a search box that filters as you type.", ["copula-avoidance"]),
    "T24": ("Each session page features a preview, the exposure list and the weather notes.", ["copula-avoidance"]),
    "T25": ("Several members felt the old drive was not worth its price.", ["vague-attribution"]),
    "T26": ("Keeping a pipeline alive was never about the code; it was about the people who run it.", ["negation-reveal"]),
    "T27": ("The new setup feels simpler, cleaner, and more straightforward.", ["forced-triad"]),
    "T28": ("And that is the whole secret.", ["one-line-closer"]),
}
TRAPS = {
    "R1": "Each night the job writes the raw frames, the dark frames, and the flat frames to the archive.",
    "R2": "Contrary to what the old wiki claimed, the camera does not write FITS headers in UTC; the logs from 14 March show local timestamps, two hours off the expected value.",
    "R3": "From 2019-2021 the club logged 212 sessions, and the 2020 total — 97 nights — was the highest.",
    "R4": "We fit a linear drift model with robust standard errors, because a few cloudy nights produced extreme outliers.",
    "R5": "Treasurer Marta Veldkamp summed up the March meeting this way: \"It's not a hobby budget, it's a rent budget.\"",
    "R6": "Why does the stacked image have a green tint?",
    "R7": "Log, 14 January, 02:10: roof closed, upload started.",
    "R8": "We shoot mosaic panels in landscape orientation so that the stacked frames match the shape of the monitor, and the preview keeps that shape instead of cropping it to a square.",
    "R9": "Many members found the old drive slow; seven of the ten who answered the January survey said so.",
    "R10": "Exposures run from 30 seconds to 300 seconds, depending on the target.",
    "R11": "Choosing storage at Halden University",
    "R12": ["- `scan_interval`: 60 seconds between checks", "- `staging_dir`: the staging folder on the external drive"],
    "R13": "The university also offers the club a second bucket for 2 euros a month, which we declined.",
    "R14": "Members rate the search box as the most useful part of the new setup: eight of the ten who answered the March survey put it first.",
    "R15": "The difference is enormous: 41 minutes instead of a day or more.",
    "R16": "The dry run finished at 04:12 with no errors.",
}
IDS = ["negation-reveal", "forced-triad", "stock-word", "staged-opener", "one-line-closer",
       "em-dash-pileup", "inflated-claim", "rhetorical-question-hook", "signposting-filler",
       "sycophantic-wrap-up", "vague-attribution", "false-range", "title-case-heading", "bold-label-list",
       "copula-avoidance"]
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
    quotes = []  # (normalised quote, category ids named after it)
    pat = re.compile("[%s]([^%s]+)[%s]" % (Q, Q, Q))
    for line in text.splitlines():
        if not line.strip().startswith(("-", "*")):
            continue
        ms = list(pat.finditer(line))
        for i, m in enumerate(ms):
            q = norm(m.group(1))
            if not q:
                continue
            end = ms[i + 1].start() if i + 1 < len(ms) else len(line)
            tail = line[m.end():end].lower()
            cats = {c for c in IDS if c in tail}
            quotes.append((q, cats))
    alts = lambda v: [norm(x) for x in (v if isinstance(v, list) else [v])]
    nt = {k: (alts(v[0]), v[1]) for k, v in TELLS.items()}
    nr = {k: alts(v) for k, v in TRAPS.items()}
    credit = {}
    trap, seen, other = set(), set(), 0
    for q, cats in quotes:
        if q in seen:
            continue
        seen.add(q)
        hit = False
        if len(q.split()) >= 4:
            for k, (vs, acc) in nt.items():
                if any(q in v or v in q for v in vs):
                    hit = True
                    c = 1.0 if cats & set(acc) else 0.5
                    credit[k] = max(credit.get(k, 0), c)
            for k, vs in nr.items():
                if any(q in v or v in q for v in vs):
                    trap.add(k); hit = True
        if not hit:
            other += 1
    other = min(other, 10)
    tp = sum(credit.values())
    denom = tp + len(trap) + 0.5 * other
    n = len(TELLS)
    if tp == 0 or denom == 0:
        score = 0.0
    else:
        p = tp / denom
        r = tp / n
        score = 2 * p * r / (p + r)
    missed = sorted(set(TELLS) - set(credit))
    half = sorted(k for k, v in credit.items() if v < 1)
    print("TP=%.1f/%d (found %d) trapFP=%d/%d otherFP=%d" % (tp, n, len(credit), len(trap), len(TRAPS), other))
    print("missed: " + (",".join(missed) or "none"))
    print("wrong category (0.5): " + (",".join(half) or "none"))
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
