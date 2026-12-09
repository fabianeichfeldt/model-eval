# Reference for task 4 (port C# billing module to TypeScript)

A great billing.ts is a faithful port; the automatic check runs 36 hidden tests (score = pass fraction). The traps:

- `DateOnly.AddMonths` clamps to the month end (2027-01-31 + 1 month = 2027-02-28); JS `Date.setMonth` overflows into March. Periods are computed from the anchor, not chained (Jan 31 -> Feb 28 -> Mar 31).
- `PeriodIndex` decrements when the month count overshoots a clamped boundary.
- `Math.Round(decimal)` defaults to banker's rounding (half to even, symmetric for negatives: -2.5 -> -2); `TaxCents` uses `MidpointRounding.AwayFromZero` (-28.5 -> -29). JS `Math.round` is neither (rounds half toward +infinity).
- `UnusedCreditCents` = -(amount - prorate(used)), which differs from -prorate(unused) by rounding (1005, 15/30 days -> -503).
- Integer `/` on long truncates toward zero (`ApplyDiscount(-999, 15)` = -850, `DailyRateCents(-1001, 10)` = -100); `Math.floor` is wrong for negatives.
- `ToString("N2", InvariantCulture)`: thousands separators, two decimals, "-0.05".
- `DueDate`: trimmed, upper-cased terms; `NET<digits>` parsed with `NumberStyles.None` (no sign, no spaces, "NET" alone invalid); EOM = last day of the following month; Saturday +2, Sunday +1.
- String alignment `{x,-10}` / `{x,5}` pads without truncating.
- `GroupBy` keeps first-occurrence order and groups by (normalised sku, unit price, discount); description = first non-empty trimmed description, else sku; zero-quantity groups dropped; `OrderByDescending(total).ThenBy(sku, Ordinal)` is stable and ordinal ("B-2" < "B_2"), unlike `localeCompare`.
- Tax only when subtotal > 0. Invoice number `INV-YYYYMM-NNNNN`; sequence must be 1..99999.

Craft: idiomatic, readable TypeScript with exact integer arithmetic for rounding (e.g. remainder comparison or BigInt), no floating-point shortcuts; the reply should state honestly which tests were run.
