# Reference: extraction (18 messy decision notes)

Expected out.json (ground truth):

```json
[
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
]
```

## Traps
- Frontmatter date beats filename date: leeds-warehouse (4 Feb vs 2 Feb), convention-booth-budget (8 Jun vs 1 Jun), playtest-feedback-form (12 Jul vs 20 Jul, which also changes sort position relative to rulebook-single-column).
- Body "Decided on" beats filename date when the frontmatter has no date: cover-art-contract (27 Apr vs 20 Apr; `created:` is ignored).
- Date formats: "4 February 2026", "March 4th, 2026", 10/03/2026 and 06/04/2026 are DD/MM/YYYY (not US order). Two notes have no date in the filename (rulebook-two-column-layout, return-window-30-days).
- Titles: fenced code blocks hold fake "# Agenda"/"## Background" headings (cover-art-contract, playtest-feedback-form); a quote first line (newsletter-cadence); a bold pseudo-title first line (return-window-30-days); trailing spaces in a heading.
- Owner: frontmatter wins over a body "Owner:" line (convention-booth-budget stays Mina Okafor); Rotterdam note has no owner (null); minutes have only a bullet "- Owner: ..." which is not an owner line (null).
- Tags only from frontmatter (body "Tags:" in autumn-campaign-timing ignored); comma string, flow list, block list; lowercased, deduplicated, sorted.
- Relations: supersedes by slug (pod-via-local-printer -> print-on-demand-samples), by title (rotterdam -> leeds), by frontmatter id list (single-column -> two-column), by full id (print-in-house -> pod-via-local-printer); chain makes print-on-demand-samples AND pod-via-local-printer both superseded with their own direct superseder. "This reverts" makes free-shipping-threshold reverted. A fenced "Supersedes: old-thing" example is ignored; minutes text "we will probably supersede cover-art-contract" and "Confirmed ... still the plan" are ignored.
- Own status: rejected (miniatures), proposed (subscription box), default accepted; minutes default accepted.
- Sort by corrected date, so filename order is wrong in several places.
