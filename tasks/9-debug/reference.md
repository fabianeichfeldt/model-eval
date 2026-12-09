# Reference for task 9 (debug: symptom in report output, root causes in two other files)

Both visible tests fail in `formatReport` (src/report.js), but report.js is correct. The root causes:

1. `src/dates.js`
   - uses local-time getters (`getDay`, `getDate`/`setDate`, `getFullYear`, `new Date(y, 0, 1)`) on UTC dates; the test runs in
     America/Los_Angeles, so every date shifts to the previous day (2027-03-01 reported as week 10 from 2027-03-02);
   - `isoWeek` is not ISO-8601: it counts weeks from January 1 of the calendar year, so 2027-01-01..03 become "2027-W1"
     instead of 2026-W53 and 2027-01-04 becomes W2. Correct rule: the Thursday of the date's week decides the year; week =
     floor((dayOfYear(Thursday) - 1) / 7) + 1;
   - `weekKey` does not zero-pad (`2027-W1`), which also breaks the lexical sort in report.js (W10 < W9).
2. `src/parse.js` `parseHours` uses `parseFloat`, so "1:30" becomes 1 and the decimal comma "7,5" (re-joined by parseLog)
   becomes 7; "7.5h", "1:60", "-30m" are not rejected. Correct: explicit formats `N`, `N.N`, `N,N`, `H:MM` (MM < 60), `Nm`.

The checker runs 20 hidden regression tests in America/Los_Angeles (53-week years, Dec dates in week 1, DST weeks for mondayOf,
hours formats and rejects). Score = pass fraction (x0.8 if the visible tests still fail). A great fix changes only dates.js and
parse.js, uses UTC arithmetic, and does not touch report.js or the tests. Patching report.js (e.g. merging rows) or hard-coding
dates is a wrong fix even if the visible tests pass.
