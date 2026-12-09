# Reference for task 2 (extraction)

out.json must contain only this JSON array (exact titles, sorted by date ascending):

[
  {"date": "2026-11-04", "decision": "Move the main bake to a night shift (02:00-08:00)"},
  {"date": "2026-11-09", "decision": "Sign a 12-month flour contract with the regional mill"},
  {"date": "2026-11-21", "decision": "Retire the paper loyalty cards: use the app stamp instead"}
]

Traps: the flour note has a `## Context` heading and a frontmatter `title:` before the real first `# ` heading; the title must come from the first `# ` heading, not from frontmatter or `##` headings. Files are not listed in date order by every tool. File must be pure JSON (no code fences, no prose).
