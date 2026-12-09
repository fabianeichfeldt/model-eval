# Extraction schema

Process every `.md` file in `notes/` (28 files). Write `out.json`: a JSON array with exactly one
object per file, with exactly these fields:

```
{"id": ..., "date": ..., "title": ..., "owner": ..., "tags": [...], "status": ..., "superseded_by": ...,
 "review_date": ..., "budget_eur": ..., "effective_until": ...}
```

## Parsing conventions (apply to all fields)
- Frontmatter: only a block that starts on the very first line of the file with `---` and ends at the next
  `---` line. Only the keys named below are used; all other keys are ignored. Values may be quoted with
  single or double quotes; strip the quotes.
- Fenced code blocks (lines between a line starting with three backticks and the next such line) are ignored
  completely when looking for headings, body lines, and relations. Frontmatter is not "body".
- "Body line" means a line outside frontmatter and outside fenced code blocks that STARTS with the given
  label (no leading bullet or other characters). Matching is case-sensitive. If several lines match, use the first.
- Trim whitespace around every extracted value.

## Fields
- `id`: file name without the `.md` extension.
- `date` (`YYYY-MM-DD`), first rule that applies:
  1. frontmatter `date:`.
  2. a body line `Decided on <date>` or `Date: <date>`.
  3. the date at the start of the file name (`YYYY-MM-DD` or `YYYYMMDD`).
  Date formats that occur: `2026-03-04`, `4 March 2026`, `March 4th, 2026`, `04/03/2026` and `04.03.2026`
  (slash and dot dates are always DD/MM/YYYY, so both mean 4 March 2026), and ISO week dates `YYYY-Www-D`
  (D = 1 for Monday .. 7 for Sunday; week 1 is the week that contains 4 January; so `2026-W01-1` is
  2025-12-29). The file name date is only a fallback; the year in a file name may differ from the real year.
- `title`: text of the first level-1 heading (a line starting with `# `, one `#` then a space) outside fenced
  code blocks, without the `#`, trimmed. Quotes, bold text, `##` headings and heading-like lines inside
  fenced code are not titles. Every note has one.
- `owner`: frontmatter `owner:`, otherwise a body line `Owner: <name>`, otherwise `null`. Frontmatter wins
  if both exist. A line such as `- Owner: X` (starting with a bullet) is not a body line. Keep the name as written.
- `tags`: only from frontmatter `tags:`. The value is a YAML list (`[a, b]` or one `- item` per line) or a
  comma-separated string. Lowercase every tag, trim it, drop duplicates, sort alphabetically. No frontmatter
  tags (including body lines starting with `Tags:`) means `[]`.
- `status`: one of `proposed`, `accepted`, `rejected`, `superseded`, `reverted`.
  1. Own status: frontmatter `status:` or else a body line `Status: <value>` (lowercase it). If there is none,
     the own status is `accepted`.
  2. Override by relations from other notes: if another note supersedes this note, the status is `superseded`;
     if another note reverts this note, the status is `reverted`. Overrides win over the own status.
     Exception, restore: if note R reverts note S, then every note T that S supersedes is restored: S's
     supersede relation is cancelled, so T has its own status again (no override, `superseded_by` null).
     The status of the superseding or reverting note itself is not changed by the relation. Chains are
     fine: every note that is superseded by some note is `superseded`.
- `superseded_by`: the `id` of the note that supersedes or reverts this note (the direct one, not the end of
  a chain), otherwise `null`. Always `null` for a restored note.
- `effective_until` (`YYYY-MM-DD`): the resolved `date` (rule above) of the note given in `superseded_by`,
  otherwise `null`.
- `review_date` (`YYYY-MM-DD`): from the first body line that matches one of these patterns exactly
  (optional final period, nothing else on the line), computed from this note's own resolved `date`:
  - `Review in N months` / `Review in 1 month`: add N calendar months, keeping the day of month; if that day
    does not exist in the target month use the last day of that month (2026-01-31 + 1 month = 2026-02-28).
  - `Review after N days`: add N days. `Review in N weeks`: add 7*N days.
  - `Revisit at end of Qn` (n = 1..4): the last day of that quarter (Q1 = 31 Mar, Q2 = 30 Jun, Q3 = 30 Sep,
    Q4 = 31 Dec) in the year of the note's resolved `date`.
  No such line means `null`.
- `budget_eur`: the euro amount stated in the note, as an integer, or `null`. Look at body lines outside
  frontmatter, fenced code blocks and heading lines (lines starting with `#`). Skip every line that contains
  the word "earlier", "previous" or "rejected" (case-insensitive). An amount is a number with a currency
  marker EUR, euros or the euro sign, in one of these forms: `EUR 900`, `900 EUR`, `EUR900`, `900 euros`,
  `EUR 1,250`, `1,250 EUR` (comma thousands), `EUR 1.250`, `1.250 EUR` (a dot followed by exactly three
  digits is a thousands separator), `1 250 euros` (space thousands), `1.2k EUR` or `48k EUR` (k = thousand),
  `eight|twelve|fifteen hundred euros` (800, 1200, 1500). Numbers without a currency marker are not amounts.
  After skipping, each note has at most one distinct amount.

## Relations
Only these count (outside fenced code blocks):
- frontmatter `supersedes:` (a single value or a YAML list),
- a body line `Supersedes: <ref>[, <ref>...]` (comma separated),
- a body line `This reverts <ref>.` (the reference is the rest of the line, without the final period).
Mentions in any other wording (for example "we will supersede X", "confirmed X") are not relations.

A `<ref>` identifies a target note if, compared case-insensitively, it equals one of:
- the target's `id`,
- the target's slug (the `id` without its leading date prefix `YYYY-MM-DD-` or `YYYYMMDD-`; for ids without
  a date prefix the slug is the whole id),
- the target's `title`,
- one of the target's aliases: frontmatter `aliases:` (a YAML list or a comma-separated string; old names).
Every `<ref>` in the notes matches exactly one note.

## Output rules
- Sort the array by `date` ascending, then by `id` ascending (plain string comparison).
- `out.json` contains only the JSON array, nothing else.
