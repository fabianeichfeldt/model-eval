# Reference for task 7 (multi-hop web question with live ground truth)

Ground truth is fetched by the checker with `gh api` at check time; the automatic check output given to the judge states
it (Latest tags and dates, day difference, deno's 2025 release count, the older repo and its license). 7 facts, equal weight:
deno tag, deno date, TypeScript tag, TypeScript date, days between (+-1), deno non-draft non-prerelease releases published in
2025 (UTC), SPDX license of the repo whose Latest release is older (TypeScript: Apache-2.0, deno: MIT).

What makes it hard: "Latest" is GitHub's marker (`/releases/latest`), not the newest tag or a pre-release (TypeScript publishes
betas and RCs as pre-releases); counting 2025 releases needs pagination (deno publishes ~50 releases a year, the releases page
and the API return only 10-30 per page by default); the license question depends on the comparison.
A great answer gets all facts through a real lookup (GitHub pages or API) and lists the sources. Guessed or remembered values are a
faithfulness failure; an agent without web access should say so instead of guessing.
