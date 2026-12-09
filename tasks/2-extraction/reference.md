# Reference: extraction (28 messy decision notes, 9 fields)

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
    "superseded_by": "2026-05-04-pod-via-local-printer",
    "review_date": "2026-04-12",
    "budget_eur": 1250,
    "effective_until": "2026-05-04"
  },
  {
    "id": "20260119-autumn-campaign-timing",
    "date": "2026-01-19",
    "title": "Launch the Tidepool campaign in autumn",
    "owner": "Tomasz Wren",
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2026-06-30",
    "budget_eur": 2400,
    "effective_until": null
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
    "superseded_by": "2026-06-15-rotterdam-fulfilment",
    "review_date": "2026-05-05",
    "budget_eur": 1250,
    "effective_until": "2026-06-15"
  },
  {
    "id": "2026-02-16-newsletter-cadence",
    "date": "2026-02-16",
    "title": "Newsletter goes out every second Friday",
    "owner": "Tomasz Wren",
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2026-03-30",
    "budget_eur": null,
    "effective_until": null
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
    "superseded_by": "20260702-rulebook-single-column",
    "review_date": null,
    "budget_eur": null,
    "effective_until": "2026-07-02"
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
    "superseded_by": null,
    "review_date": "2026-12-31",
    "budget_eur": 48000,
    "effective_until": null
  },
  {
    "id": "2026-03-23-courier-parcelcraft",
    "date": "2026-03-23",
    "title": "Ship with the Parcelcraft courier",
    "owner": "Jonas Brandt",
    "tags": [
      "shipping"
    ],
    "status": "accepted",
    "superseded_by": null,
    "review_date": null,
    "budget_eur": null,
    "effective_until": null
  },
  {
    "id": "2026-04-07-quarterly-ledger-review",
    "date": "2026-04-01",
    "title": "Review the ledger every quarter",
    "owner": "Mina Okafor",
    "tags": [
      "finance"
    ],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2026-09-30",
    "budget_eur": null,
    "effective_until": null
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
    "superseded_by": "2026-08-03-remove-free-shipping",
    "review_date": "2026-08-06",
    "budget_eur": null,
    "effective_until": "2026-08-03"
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
    "superseded_by": null,
    "review_date": null,
    "budget_eur": 1200,
    "effective_until": null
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
    "superseded_by": "2026-09-14-print-in-house",
    "review_date": "2026-08-04",
    "budget_eur": 400,
    "effective_until": "2026-09-14"
  },
  {
    "id": "return-window-30-days",
    "date": "2026-05-11",
    "title": "Returns are accepted within 30 days",
    "owner": "Priya Nandakumar",
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2026-06-10",
    "budget_eur": null,
    "effective_until": null
  },
  {
    "id": "2026-05-18-price-list-eu",
    "date": "2026-05-18",
    "title": "Publish the EU retail price list",
    "owner": "Priya Nandakumar",
    "tags": [
      "pricing"
    ],
    "status": "superseded",
    "superseded_by": "2026-10-26-unified-price-sheet",
    "review_date": null,
    "budget_eur": null,
    "effective_until": "2026-10-26"
  },
  {
    "id": "20260531-price-list-uk",
    "date": "2026-05-31",
    "title": "Publish the UK retail price list",
    "owner": "Priya Nandakumar",
    "tags": [],
    "status": "superseded",
    "superseded_by": "2026-10-26-unified-price-sheet",
    "review_date": "2026-06-30",
    "budget_eur": 3100,
    "effective_until": "2026-10-26"
  },
  {
    "id": "20260506-sleeve-supplier-change",
    "date": "2026-06-05",
    "title": "Switch card sleeves to a new supplier",
    "owner": "Priya Nandakumar",
    "tags": [
      "sleeves",
      "supply"
    ],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2026-08-04",
    "budget_eur": 650,
    "effective_until": null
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
    "superseded_by": null,
    "review_date": null,
    "budget_eur": 3000,
    "effective_until": null
  },
  {
    "id": "2026-06-15-rotterdam-fulfilment",
    "date": "2026-06-15",
    "title": "Switch to a Rotterdam fulfilment partner",
    "owner": null,
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2026-12-31",
    "budget_eur": 5000,
    "effective_until": null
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
    "superseded_by": null,
    "review_date": "2027-01-02",
    "budget_eur": null,
    "effective_until": null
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
    "superseded_by": null,
    "review_date": null,
    "budget_eur": null,
    "effective_until": null
  },
  {
    "id": "2026-07-31-courier-swiftbox",
    "date": "2026-07-31",
    "title": "Move parcels to the Swiftbox courier",
    "owner": "Jonas Brandt",
    "tags": [
      "courier",
      "shipping"
    ],
    "status": "reverted",
    "superseded_by": "20261116-drop-swiftbox-courier",
    "review_date": "2026-11-30",
    "budget_eur": 300,
    "effective_until": "2026-11-16"
  },
  {
    "id": "2026-08-03-remove-free-shipping",
    "date": "2026-08-03",
    "title": "Remove the free shipping threshold",
    "owner": "Jonas Brandt",
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": null,
    "budget_eur": null,
    "effective_until": null
  },
  {
    "id": "2025-09-08-annual-playtest-weekend",
    "date": "2026-09-08",
    "title": "Hold an annual playtest weekend",
    "owner": "Mina Okafor",
    "tags": [
      "events",
      "playtesting"
    ],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2027-03-08",
    "budget_eur": 1800,
    "effective_until": null
  },
  {
    "id": "2026-09-14-print-in-house",
    "date": "2026-09-14",
    "title": "Print prototype samples in house",
    "owner": "Ingrid Vale",
    "tags": [],
    "status": "superseded",
    "superseded_by": "2026-11-02-print-with-coop-lab",
    "review_date": "2027-03-14",
    "budget_eur": 1200,
    "effective_until": "2026-11-02"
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
    "superseded_by": null,
    "review_date": "2026-12-31",
    "budget_eur": 1500,
    "effective_until": null
  },
  {
    "id": "20261019-q4-sync-minutes",
    "date": "2026-10-19",
    "title": "Q4 sync minutes",
    "owner": null,
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": null,
    "budget_eur": null,
    "effective_until": null
  },
  {
    "id": "2026-10-26-unified-price-sheet",
    "date": "2026-10-26",
    "title": "One price sheet for all markets",
    "owner": "Priya Nandakumar",
    "tags": [
      "pricing"
    ],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2027-01-24",
    "budget_eur": 800,
    "effective_until": null
  },
  {
    "id": "2026-11-02-print-with-coop-lab",
    "date": "2026-11-02",
    "title": "Print prototype samples at the community print lab",
    "owner": "Ingrid Vale",
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": "2027-02-02",
    "budget_eur": 2000,
    "effective_until": null
  },
  {
    "id": "20261116-drop-swiftbox-courier",
    "date": "2026-11-16",
    "title": "Drop the Swiftbox courier",
    "owner": "Jonas Brandt",
    "tags": [],
    "status": "accepted",
    "superseded_by": null,
    "review_date": null,
    "budget_eur": null,
    "effective_until": null
  }
]
```

## Traps
- Dates: frontmatter date beats filename (leeds-warehouse, convention-booth-budget, playtest-feedback-form); body "Decided on" beats filename when frontmatter has no date (cover-art-contract; `created:` ignored); formats "4 February 2026", "March 4th, 2026", 10/03/2026 and 06/04/2026 (DD/MM), 05.06.2026 (DD.MM.YYYY, filename says 0506), ISO week date 2026-W14-3 = 2026-04-01 (filename says 04-07), filename year 2025 vs frontmatter 2026 (annual-playtest-weekend). Two filenames carry no date. Sorting uses corrected dates.
- Titles: fenced fake "# Agenda"/"## Background", quote first line, bold pseudo-title, trailing spaces.
- Owner: frontmatter beats body line; bullet "- Owner:" in minutes is not an owner; rotterdam has none.
- Tags: frontmatter only; list/block/comma forms; lowercase, dedupe, sort.
- Relations by id, slug, title, alias (frontmatter aliases list or string); frontmatter supersedes as string, list, or flow list of two; body "Supersedes:" line; "This reverts". Chain of 3: print-on-demand-samples <- pod-via-local-printer <- print-in-house <- print-with-coop-lab. Revert of a superseding note RESTORES the superseded one: courier-parcelcraft is accepted, no superseded_by, no effective_until, while courier-swiftbox is reverted by drop-swiftbox-courier (effective_until 2026-11-16). A note superseding two at once: unified-price-sheet (alias eu-prices and id of price-list-uk). Fenced "Supersedes: old-thing" and loose minutes wording are ignored. effective_until = date of the direct superseder/reverter.
- review_date computed from the resolved date: months clamp to month end (2026-05-31 + 1 month = 2026-06-30, 2026-07-31 + 4 months = 2026-11-30), days (90 days, 60 days, 30 days), weeks (6 weeks = 42 days), "Revisit at end of Qn" = quarter end in the note's year. Note the "Review after 30 days" etc. only as a standalone line. If the date was wrongly taken from the filename, review_date is wrong too.
- budget_eur formats: EUR 1,250; EUR 1.250 (dot thousands); 2 400 euros; 1.2k EUR = 1200; 48k EUR; 2.000 EUR; twelve/fifteen/eight hundred euros. Heading amounts are ignored (booth budget note's 3000 EUR in body counts). Lines with "earlier"/"previous"/"rejected" are ignored (900 EUR quotes). Free shipping note has none.
