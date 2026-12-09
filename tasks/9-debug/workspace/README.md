# hourglass

Turns the volunteer shift log (CSV) of a community repair cafe into weekly hour reports per ISO-8601 week.

    node src/cli.js shifts.csv

CSV columns: `date,volunteer,hours`. Dates are calendar dates (`YYYY-MM-DD`, no time zone: treat them as UTC dates).
Hours may be written as `7.5`, `7,5` (decimal comma), `7:30` (hours:minutes) or `45m` (minutes).
Weeks follow ISO-8601: weeks start on Monday, week 1 is the week with the year's first Thursday, so the first days of
January can belong to week 52 or 53 of the previous year. Week keys look like `2027-W01`.
