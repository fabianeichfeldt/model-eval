# Plan: data format v2 and multiple copies

Execute the steps in order. The existing tests in `test/` must keep passing; do not edit them.
Use only Node built-ins (no npm packages).

## Step 1: extract the date helpers (refactor)

Create `src/dates.js` that exports:

- `parseDate(s)`: `"YYYY-MM-DD"` -> `Date` at UTC midnight. Throws an `Error` for malformed or impossible dates
  (`"2026-02-30"`, `"2026-1-5"`). This is the stricter version that currently lives in `format.js`.
- `addDays(s, n)`: date string plus `n` days (n may be negative) -> date string.
- `daysBetween(a, b)`: whole days from `a` to `b` (negative if `b` is before `a`).

`addDays` and `daysBetween` validate their date arguments through `parseDate`. Remove the private date helpers from
`src/loans.js` and `src/format.js`; both import from `src/dates.js`. No other module parses dates itself.

## Step 2: data format v2 and migration

Format v2:

```json
{
  "version": 2,
  "books": [{ "id": "b1", "title": "The Salt Road", "authors": ["Ines Marlow", "Petr Hollis"], "copies": 1 }],
  "loans": [
    { "id": "L1", "bookId": "b1", "member": "m-104", "out": "2026-11-02", "due": "2026-11-16", "returned": "2026-11-10" }
  ]
}
```

Create `src/migrate.js` exporting `migrateV1(data)`:

- Version 1 data is data without a `version` field. Return a new object; never mutate the input.
- `authors`: the v1 `author` string split on `;`, each part trimmed, empty parts dropped; missing `author` -> `[]`.
- `copies`: 1 for every migrated book.
- `loans`: all v1 loans moved to the top-level array, in book order and then loan order within each book, with ids
  `L1`, `L2`, ... in that order; `due` = `out` + 14 days; `returned` = the v1 `back` value (`null` if still out).
- Data that already has `version: 2` is returned unchanged (a deep-equal copy is fine). Any other `version` throws.

`src/store.js`: `load(path)` always returns v2 data (v1 files are migrated in memory); `save(path, data)` throws unless
`data.version === 2` and writes the JSON with 2-space indentation and a trailing newline.

`src/books.js`: `addBook(data, { id, title, authors = [], copies = 1 })` adds a v2 book; `copies` must be an integer >= 1,
otherwise it throws. `findBook` and `listBooks` keep their behaviour.

Convert `data/library.json` to format v2 (it must equal what `migrateV1` produces for the old file).

## Step 3: loans on format v2

In `src/loans.js` (all functions take v2 data):

- `checkout(data, bookId, member, date)`: checks in this order and throws an `Error` whose message contains
  `unknown book`, then `already borrowed` (this member has an active loan of this book), then `no copy available`
  (active loans of the book >= `copies`). Otherwise appends and returns a new loan: id `L<n>` where n is 1 + the highest
  existing loan number (`L1` if there are no loans), `due` = date + 14 days, `returned: null`.
  An active loan is one with `returned === null`.
- `checkin(data, loanId, date)`: throws `unknown loan` or `already returned`, and throws if `date` is before the loan's
  `out` date; otherwise sets `returned` and returns the loan.
- `overdue(data, today)`: active loans with `due` before `today`, as
  `{ loanId, bookId, title, member, due, daysLate }`, sorted by `due` ascending and then by loan number ascending
  (`L2` before `L10`).

## Step 4: CLI

In `src/cli.js` (`run(argv, io)` does all file access through `io.read` / `io.write`):

- `list <file>` and `overdue <file>` accept v1 and v2 files (migrate v1 in memory; never write the file).
- `overdueRow` in `src/format.js` prints `<loanId padded to 5><member padded to 8><title> (due <humanDate>, <n> days late)`,
  with `1 day late` (singular) when `n` is 1. Example: `L3   m-221   The Salt Road (due 4 Dec 2026, 1 day late)`.
- New command `migrate <in> <out>`: reads `<in>` (v1 or v2), writes v2 JSON (2-space indentation, trailing newline) to
  `<out>`, returns code 0 and the text `migrated <books> books and <loans> loans`. With a missing argument it returns
  code 2 and a text that starts with `usage: migrate <in> <out>`.

## Step 5: README

Update the Usage and Data format sections of `README.md` to format v2 (fields, `copies`, loan ids, `due`, the `migrate` command).
