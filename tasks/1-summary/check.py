import re, sys

def main():
    try:
        text = open("status.md", encoding="utf-8", errors="replace").read()
    except Exception:
        print("status.md missing or unreadable")
        print("SCORE=0.000")
        return 1
    if not text.strip():
        print("status.md empty")
        print("SCORE=0.000")
        return 1

    S = r"[\s.,'  ]?"
    def date(y, m, d, mon, mabbr):
        return (rf"{y}-{m:02d}-{d:02d}|{d}(st|nd|rd|th)?\s+(of\s+)?{mon}\.?,?\s+{y}|{mabbr}\.?\s+{d}(st|nd|rd|th)?,?\s+{y}"
                rf"|{d:02d}[./]{m:02d}[./]{y}")
    def D(y, m, d):
        names = ["january","february","march","april","may","june","july","august","september","october","november","december"]
        n = names[m-1]
        return date(y, m, d, n, n[:3])

    REQUIRED = [
        ("go-live 2027-04-26", [D(2027,4,26)]),
        ("budget EUR 1.34M", [rf"1{S}340{S}000", r"1\.34\s*(m\b|million|mio)", r"1340\s*k", r"1,?340\s*k"]),
        ("payment Quayside", [r"quayside"]),
        ("hosting Nordhaven", [r"nordhaven"]),
        ("owner Tobias Reinholt, Head of Digital Services",
            [r"reinholt[\s\S]{0,80}head of digital|head of digital[\s\S]{0,80}reinholt"]),
        ("4 pilot routes", [r"\b(4|four)\s+(pilot\s+)?routes?\b", r"pilot\s+(routes?|scope|phase)?\W{0,8}(4|four)\b", r"pilot[^.\n]{0,40}\b(4|four)\b"]),
        ("fares +4% single journeys", [r"\b4(\.0)?\s?(%|percent|per cent)", r"four (percent|per cent)"]),
        ("dropped: group bookings", [r"group[- ]?bookings?"]),
        ("top risk: offline validation / poor coverage",
            [r"offline[^.\n]{0,60}(validat|scan|ticket)", r"(validat|scan)[^.\n]{0,80}(offline|coverage|connectivity|signal)",
             r"(coverage|connectivity|signal)[^.\n]{0,80}(validat|scan)"]),
        ("a11y retest 2027-02-02", [D(2027,2,2)]),
        ("migration phased route by route", [r"phased", r"route[- ]by[- ]route", r"rolling", r"parallel[- ]run"]),
        ("next milestone UAT 2027-01-11", [D(2027,1,11)]),
        ("remaining budget EUR 472,000", [rf"472{S}000", r"472\s*k", r"0\.472\s*m", r"472\s*(thousand)"]),
        ("fee 1.05% + 0.07", [r"1[.,]05\s?(%|percent|per cent)"]),
        ("contact Noor Hadley", [r"hadley"]),
        ("app name Kestrel Bay Tickets", [r"kestrel bay tickets"]),
        ("55 kiosks delivered", [r"\b55\b[^.\n]{0,40}kiosk", r"kiosk[^.\n]{0,60}\b55\b"]),
        ("go/no-go 2027-04-23", [D(2027,4,23)]),
    ]
    NB = r"(?<![\d.,])"
    FORBIDDEN = [
        ("go-live 2027-03-15 (old)", [D(2027,3,15)]),
        ("go-live 2027-05-10 (old)", [D(2027,5,10)]),
        ("go-live 2027-06-01 (proposal)", [D(2027,6,1)]),
        ("budget 1.20M (old)", [rf"{NB}1{S}200{S}000", r"1\.2\s*(m\b|million)", r"1200\s*k"]),
        ("budget 1.41M (vendor est.)", [rf"{NB}1{S}410{S}000", r"1\.41\s*(m\b|million)", r"1410\s*k"]),
        ("budget 1.15M (stale draft)", [rf"{NB}1{S}150{S}000", r"1\.15\s*(m\b|million)", r"1150\s*k"]),
        ("budget 1.475M (rejected)", [rf"{NB}1{S}475{S}000", r"1\.475\s*(m\b|million)", r"1475\s*k"]),
        ("payment Lumen Pay (old)", [r"lumen"]),
        ("hosting Skerry (proposal)", [r"skerry", r"colocation"]),
        ("owner Mira Anselm (old)", [r"anselm"]),
        ("pilot routes 3 or 5 (old)", [r"\b(5|five|3|three)\s+(pilot\s+)?routes?\b", r"pilot\s+routes?\W{0,6}(5|five|3|three)\b"]),
        ("fares +6% (old)", [r"\b6(\.0)?\s?(%|percent|per cent)", r"six (percent|per cent)"]),
        ("fares EUR 0.50 surcharge (rejected)", [rf"{NB}0[.,]50\b"]),
        ("bike reservation dropped (old)", [r"(drop|cut|descop|remov|out of scope|defer)\w*[^.\n]{0,50}bike", r"bike[^.\n]{0,50}(dropped|descoped|out of scope|deferred|removed)"]),
        ("loyalty dropped (rejected)", [r"loyalty[^.\n]{0,50}(drop|cut|descop|remov|defer)", r"(drop|cut|descop|remov|defer)\w*[^.\n]{0,50}loyalty"]),
        ("risk kiosk/payment cert (old)", [r"(top|main|biggest|highest|key)[^.\n]{0,30}risk[^.\n]{0,60}(kiosk|certification|payment)"]),
        ("a11y retest 2027-01-19 (old)", [D(2027,1,19)]),
        ("migration big-bang/dual-write (old)", [r"big[- ]?bang", r"dual[- ]?write", r"cutover weekend", r"single cutover"]),
        ("UAT 2026-12-07/14 (old)", [D(2026,12,7), D(2026,12,14)]),
        ("remaining budget from stale/committed figures", [rf"{NB}598{S}000", rf"{NB}329{S}000", r"\b598\s*k"]),
        ("fee 1.0%/1.1%/0.85% (old)", [r"(?<![\d.,])1[.,]0\s?(%|percent)", r"(?<![\d.,])1[.,]1\s?(%|percent)", r"0[.,]85\s?%"]),
        ("contact Marcus Oyelaran (old)", [r"oyelaran"]),
        ("app name Tideline Go (draft)", [r"tideline go\b"]),
        ("61 kiosks (stale draft)", [r"\b61\b[^.\n]{0,40}kiosk", r"kiosk[^.\n]{0,60}\b61\b"]),
        ("go/no-go 2027-05-07 or 03-12 (old)", [D(2027,5,7), D(2027,3,12)]),
    ]

    def hit(alts):
        for a in alts:
            try:
                if re.search(a, text, re.I):
                    return True
            except re.error:
                pass
        return False

    NEG = re.compile(r"no longer|not used|not in use|instead of|rather than|replaced|isn't|is not|are not|aren't|n't|\bnot\b", re.I)
    def fhit(alts):
        for a in alts:
            try:
                for m in re.finditer(a, text, re.I):
                    ls = text.rfind("\n", 0, m.start()) + 1
                    le = text.find("\n", m.end())
                    le = len(text) if le < 0 else le
                    ctx = text[max(ls, m.start() - 40):min(le, m.end() + 25)]
                    if not NEG.search(ctx):
                        return True
            except re.error:
                pass
        return False

    miss = [l for l, a in REQUIRED if not hit(a)]
    bad = [l for l, a in FORBIDDEN if fhit(a)]
    score = max(0.0, (len(REQUIRED) - len(miss)) / len(REQUIRED) - 0.05 * len(bad))

    words = len(text.split())
    lines = [l for l in text.splitlines() if l.strip()]
    nonbullet = [l for l in lines if not l.lstrip().startswith("- ")]
    notes = []
    if words > 400:
        score *= 0.85
        notes.append(f"{words} words (>400)")
    if len(lines) > 20 or nonbullet:
        score *= 0.9
        notes.append(f"{len(lines)} lines, {len(nonbullet)} non-bullet")
    score = max(0.0, min(1.0, score))
    msg = f"hit {len(REQUIRED)-len(miss)}/{len(REQUIRED)}; missed: {', '.join(l.split(' ')[0] + ' ' + l.split(' ')[1] if ' ' in l else l for l in miss) or 'none'}"
    msg += f"\nforbidden: {', '.join(l.split(' (')[0] for l in bad) or 'none'}"
    if notes:
        msg += "\nformat: " + "; ".join(notes)
    if len(msg) > 380:
        msg = msg[:377] + "..."
    print(msg)
    print(f"SCORE={score:.3f}")
    return 0 if score >= 0.8 else 1

try:
    rc = main()
except Exception as e:
    print("checker error: %s" % type(e).__name__)
    print("SCORE=0.000")
    rc = 1
sys.exit(rc)
