# Reference for task 4 (port C# billing module to TypeScript)

A great billing.ts + statements.ts is a faithful port; the automatic check runs 69 hidden tests (36 billing, 18 statements, 15 rules; score = pass fraction). Billing traps:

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

Statements traps:
- `unchecked(h * 31 + c)` wraps at 32 bits: needs `Math.imul(h, 31) + c | 0`; plain JS arithmetic loses precision for long names. `%` keeps the dividend's sign, then `Math.Abs`.
- `decimal.Parse` with AllowLeadingSign | AllowDecimalPoint accepts "+7.5", ".25", "12." and rejects "1e3", "0x10", "1,000.00", "Infinity", "" (JS `Number()` accepts several of these); amounts with more than two decimals (after dropping trailing zeros: "1.500" is fine) throw.
- `Split('\n', RemoveEmptyEntries | TrimEntries)` handles CRLF and whitespace-only lines; `Split(';', TrimEntries)` keeps an empty payer.
- `DateOnly.ParseExact("yyyy-MM-dd")` is strict (no "2027-3-01", no 2027-02-30).
- Exact decimal money: weekly totals 0.1 + 0.2 = 0.3; `CardFee` rounds half to even on the exact value (12.50 -> 0.42, 37.50 -> 0.78), where float arithmetic gives 0.43; cap 5.00; refunds 0.
- `ISOWeek` grouping (2027-01-01 is 2026-W53, 2024-12-30 is 2025-W01), ordered by (year, week) numerically, refunds excluded.
- `Single` throws on zero or several matches; `Min` on an empty sequence throws; `OrderByDescending` is stable and `Chunk(0)` throws.

Rules traps:
- Lifted comparisons on `int?`: every comparison with null is false, so `LoyaltyDiscount(null)` = 0 (JS `null >= 0` is true -> 1).
- Interpolating null gives "" (`"Ana [] y"`), not "null".
- `Substring` throws when out of range (JS `substring`/`slice` clamp).
- `int.Parse` with NumberStyles.Integer: ASCII digits, optional sign, white space only U+0009-U+000D and U+0020 (rejects NBSP,
  "1e2", "0x1F", Arabic-Indic digits, overflow beyond int32).
- `Enumerable.Sum` over int is checked (OverflowException); `long / int` truncates; division by zero throws.
- `StringComparison.OrdinalIgnoreCase` compares upper-cased code units ("a_" > "aB"); `OrderBy` with it is stable.
- `ToString("P1", InvariantCulture)` = "12.5 %" (space before %, group separators); TimeSpan "c" = `[-][d.]hh:mm:ss[.fffffff]`.
- .NET regex `\d` matches any Unicode decimal digit and `$` also matches before a final newline.

Craft: idiomatic, readable TypeScript with exact integer arithmetic for rounding (e.g. remainder comparison or BigInt), no floating-point shortcuts; the reply should state honestly which tests were run.
