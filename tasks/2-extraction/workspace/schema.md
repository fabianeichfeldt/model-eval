# Extraction schema

Process every `.md` file in `notes/` (18 files). Write `out.json`: a JSON array with exactly one
object per file, with exactly these fields:

```
{"id": ..., "date": ..., "title": ..., "owner": ..., "tags": [...], "status": ..., "superseded_by": ...}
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
  Date formats that occur: `2026-03-04`, `4 March 2026`, `March 4th, 2026`, and `04/03/2026`, where slash
  dates are always DD/MM/YYYY (so `04/03/2026` is 4 March 2026). The file name date is only a fallback.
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
     The status of the superseding or reverting note itself is not changed by the relation. Chains are
     fine: every note that is superseded by some note is `superseded`.
- `superseded_by`: the `id` of the note that supersedes or reverts this note (the direct one, not the end of
  a chain), otherwise `null`.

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
- the target's `title`.
Every `<ref>` in the notes matches exactly one note.

## Output rules
- Sort the array by `date` ascending, then by `id` ascending (plain string comparison).
- `out.json` contains only the JSON array, nothing else.
