import json, re, sys

EXPECTED = json.loads(r'''[
  {
    "id": "2026-01-12-print-on-demand-samples",
    "date": "2026-01-12",
    "title": "Use print-on-demand for prototype samples",
    "owner": "Ingrid Vale",
    "tags": [
      "printing",
      "prototyping"
    ],
    "status": "superseded",
    "superseded_by": "2026-05-04-pod-via-local-printer"
  },
  {
    "id": "20260119-autumn-campaign-timing",
    "date": "2026-01-19",
    "title": "Launch the Tidepool campaign in autumn",
    "owner": "Tomasz Wren",
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-02-02-leeds-warehouse",
    "date": "2026-02-04",
    "title": "Store stock at the Leeds warehouse",
    "owner": "Priya Nandakumar",
    "tags": [
      "logistics",
      "storage"
    ],
    "status": "superseded",
    "superseded_by": "2026-06-15-rotterdam-fulfilment"
  },
  {
    "id": "2026-02-16-newsletter-cadence",
    "date": "2026-02-16",
    "title": "Newsletter goes out every second Friday",
    "owner": "Tomasz Wren",
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "rulebook-two-column-layout",
    "date": "2026-03-04",
    "title": "Rulebooks use the two-column layout",
    "owner": "Ingrid Vale",
    "tags": [
      "design",
      "rules"
    ],
    "status": "superseded",
    "superseded_by": "20260702-rulebook-single-column"
  },
  {
    "id": "20260310-plastic-miniatures-line",
    "date": "2026-03-10",
    "title": "Add a plastic miniatures line",
    "owner": "Jonas Brandt",
    "tags": [
      "miniatures"
    ],
    "status": "rejected",
    "superseded_by": null
  },
  {
    "id": "2026-04-06-free-shipping-threshold",
    "date": "2026-04-06",
    "title": "Free shipping above 60 EUR",
    "owner": "Jonas Brandt",
    "tags": [
      "pricing",
      "shipping"
    ],
    "status": "reverted",
    "superseded_by": "2026-08-03-remove-free-shipping"
  },
  {
    "id": "2026-04-20-cover-art-contract",
    "date": "2026-04-27",
    "title": "Commission cover art from Studio Kelp",
    "owner": "Mina Okafor",
    "tags": [
      "art"
    ],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-05-04-pod-via-local-printer",
    "date": "2026-05-04",
    "title": "Print prototype samples at the local printer",
    "owner": "Ingrid Vale",
    "tags": [
      "printing",
      "prototyping"
    ],
    "status": "superseded",
    "superseded_by": "2026-09-14-print-in-house"
  },
  {
    "id": "return-window-30-days",
    "date": "2026-05-11",
    "title": "Returns are accepted within 30 days",
    "owner": "Priya Nandakumar",
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-06-01-convention-booth-budget",
    "date": "2026-06-08",
    "title": "Cap convention booth budget at 3000 EUR",
    "owner": "Mina Okafor",
    "tags": [
      "conventions",
      "events"
    ],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-06-15-rotterdam-fulfilment",
    "date": "2026-06-15",
    "title": "Switch to a Rotterdam fulfilment partner",
    "owner": null,
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "20260702-rulebook-single-column",
    "date": "2026-07-02",
    "title": "Rulebooks switch to a single column with sidebar",
    "owner": "Ingrid Vale",
    "tags": [
      "design",
      "rules"
    ],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-07-20-playtest-feedback-form",
    "date": "2026-07-12",
    "title": "Collect playtest feedback with one shared form",
    "owner": "Mina Okafor",
    "tags": [
      "playtesting"
    ],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-08-03-remove-free-shipping",
    "date": "2026-08-03",
    "title": "Remove the free shipping threshold",
    "owner": "Jonas Brandt",
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-09-14-print-in-house",
    "date": "2026-09-14",
    "title": "Print prototype samples in house",
    "owner": "Ingrid Vale",
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  },
  {
    "id": "2026-10-05-subscription-box-pilot",
    "date": "2026-10-05",
    "title": "Pilot a quarterly expansion box subscription",
    "owner": "Tomasz Wren",
    "tags": [
      "pricing",
      "subscriptions"
    ],
    "status": "proposed",
    "superseded_by": null
  },
  {
    "id": "20261019-q4-sync-minutes",
    "date": "2026-10-19",
    "title": "Q4 sync minutes",
    "owner": null,
    "tags": [],
    "status": "accepted",
    "superseded_by": null
  }
]''')
FIELDS = ["date", "title", "owner", "tags", "status", "superseded_by"]


def norm(field, v):
    if field == "title":
        return re.sub(r"\s+", " ", v).strip() if isinstance(v, str) else None
    if field == "tags":
        if not isinstance(v, list):
            return None
        return frozenset(str(t).strip().lower() for t in v)
    return v


def main():
    try:
        out = json.load(open("out.json"))
    except Exception as e:
        print("out.json missing or invalid: %s" % type(e).__name__)
        print("SCORE=0.000")
        return 1
    if not isinstance(out, list):
        print("out.json is not a JSON array")
        print("SCORE=0.000")
        return 1
    objs = [o for o in out if isinstance(o, dict)]
    by_id = {}
    for o in objs:
        by_id.setdefault(o.get("id"), o)
    exp_ids = [e["id"] for e in EXPECTED]
    correct = {f: 0 for f in FIELDS}
    for e in EXPECTED:
        o = by_id.get(e["id"])
        if o is None:
            continue
        for f in FIELDS:
            if f in o and norm(f, o[f]) == norm(f, e[f]):
                correct[f] += 1
    n = len(EXPECTED)
    score = sum(correct.values()) / (n * len(FIELDS))
    out_ids = [o.get("id") for o in objs]
    known_order = [i for i in out_ids if i in exp_ids]
    order_ok = known_order == [i for i in exp_ids if i in known_order] and len(out) == len(objs)
    if not order_ok:
        score *= 0.9
    extra = len([i for i in out_ids if i not in exp_ids]) + (len(out) - len(objs)) + (len(known_order) - len(set(known_order)))
    score = max(0.0, score - extra / n)
    missing = len([i for i in exp_ids if i not in by_id])
    print(" ".join("%s %d/%d" % (f, correct[f], n) for f in FIELDS))
    print("missing=%d extra=%d order_ok=%s" % (missing, extra, order_ok))
    print("SCORE=%.3f" % score)
    return 0 if score >= 0.8 else 1


try:
    sys.exit(main())
except Exception as ex:
    print("checker error: %s" % type(ex).__name__)
    print("SCORE=0.000")
    sys.exit(1)
