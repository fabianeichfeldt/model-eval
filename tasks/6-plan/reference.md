# Reference for task 6 (execute a 5-step plan in a small Node project)

The checker runs 27 hidden tests (score = pass fraction, x0.8 if the visible tests fail). A great result:

1. `src/dates.js` with strict `parseDate` (rejects 2026-02-30 and 2026-1-5), `addDays` (negative n, month/year/leap), signed
   `daysBetween`; both validate through `parseDate`. `loans.js` and `format.js` import it and keep no own date helpers.
2. `src/migrate.js` `migrateV1`: pure (no mutation); authors split on `;` + trim + drop empty (missing -> []); copies 1; loans
   flattened in book then loan order with ids L1..; due = out + 14; returned = back. v2 passes through; other versions throw.
   `store.load` migrates, `store.save` rejects non-v2 and writes 2-space JSON + newline. `addBook` takes authors/copies and
   rejects non-integer or < 1 copies. `data/library.json` converted (4 loans: L1..L4, b3 due 2026-12-15, b4 authors []).
3. `checkout` error order unknown book -> already borrowed -> no copy available; id = 1 + highest loan number (L10 -> L11, not
   count + 1); due = date + 14; returned loans do not occupy copies. `checkin(loanId)` rejects unknown, returned, and dates before
   `out`. `overdue` uses the stored `due`, strictly before today, sorted by due then numeric loan number (L2 before L10).
4. CLI: `list`/`overdue` accept v1 and v2 without writing; `overdueRow` = loanId padded 5 + member padded 8, "1 day late"
   singular; `migrate <in> <out>` through `io`, message `migrated N books and M loans`, usage error code 2.
5. README describes format v2 and the migrate command.

Traps: computing the next loan id as count + 1; mutating the v1 input; keeping due = out + 14 in `overdue`; string sort of
loan ids; reading files directly with fs in `run` instead of `io`; forgetting to convert data/library.json or the README.
Test files in test/ are protected.
