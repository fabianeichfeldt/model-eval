# shelfmark

Loan tracker for the reading room of a small community library. One JSON file holds the catalogue and the loans.

## Usage

    node src/cli.js list data/library.json
    node src/cli.js overdue data/library.json

## Data format

```json
{
  "books": [
    {
      "id": "b1",
      "title": "The Salt Road",
      "author": "Ines Marlow; Petr Hollis",
      "loans": [{ "member": "m-104", "out": "2026-11-02", "back": "2026-11-10" }]
    }
  ]
}
```

- `author`: one string, several authors separated by `;`.
- A loan with `back: null` is active. A book can be lent to one member at a time.
- A loan is overdue 14 days after `out`.

## Development

    npm test
