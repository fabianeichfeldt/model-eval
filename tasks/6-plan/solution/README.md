# shelfmark

Loan tracker for the reading room of a small community library. One JSON file holds the catalogue and the loans.

## Usage

    node src/cli.js list data/library.json
    node src/cli.js overdue data/library.json
    node src/cli.js migrate old-library.json data/library.json   # convert a v1 file to format v2

`list` and `overdue` read v1 and v2 files; v1 files are migrated in memory and never rewritten.

## Data format (v2)

```json
{
  "version": 2,
  "books": [{ "id": "b1", "title": "The Salt Road", "authors": ["Ines Marlow", "Petr Hollis"], "copies": 2 }],
  "loans": [
    { "id": "L1", "bookId": "b1", "member": "m-104", "out": "2026-11-02", "due": "2026-11-16", "returned": null }
  ]
}
```

- `authors`: list of names. `copies`: how many copies the library owns (integer >= 1).
- Loans live in the top-level `loans` array with ids `L1`, `L2`, ... A loan with `returned: null` is active.
- A book can be lent as long as active loans < `copies`, and not twice to the same member.
- `due` is set at checkout to `out` + 14 days; a loan is overdue after its due date.
- Version 1 files (no `version`, one `author` string, loans nested in each book) are migrated by `src/migrate.js`.

## Development

    npm test
