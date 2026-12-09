# Reference (judge only)

Ground truth: 12 planted tells (all must be found) and 5 traps (must NOT be flagged). Scoring is F1 over the
quoted sentences; category ids are not scored but should be right. Hard part: subtle tells (triad, "leverage",
signposting, "robust" as praise) and look-alike exempt constructions.

## Planted tells
| # | Quote | Category | Why |
|---|---|---|---|
| 1 | In today's fast-paced world of amateur astronomy, data is everything. | staged-opener | Stock opener, no concrete fact |
| 2 | The bottleneck was never the telescope; it was the spreadsheet. | negation-reveal | Denial-then-reveal contrast, subtle (semicolon form), no evidence given |
| 3 | Volunteers wanted a process that was simple, reliable, and quick to learn. | forced-triad | Three overlapping adjectives for rhythm (subtle) |
| 4 | For storage we chose to leverage the object storage that the university physics department offers... | stock-word | "leverage" as a verb for "use" (subtle) |
| 5 | It's worth noting that the scheduler runs at 02:00 local time, after the last observer has left. | signposting-filler | Announces the point instead of making it |
| 6 | The stacking script -- written by Tomasz over a weekend -- now renames every file -- a job nobody wanted -- before upload. | em-dash-pileup | Two pairs of em dashes in one sentence |
| 7 | The new naming scheme is a game-changer for how clubs organize observations. | inflated-claim | No evidence in the sentence |
| 8 | And that changed everything. | one-line-closer | Dramatic one-line paragraph ending a section |
| 9 | So what do you do when forty gigabytes of raw frames arrive every clear night? | rhetorical-question-hook | Self-answered question opening a section |
| 10 | The result is a robust workflow that volunteers actually enjoy using. | stock-word | "robust" as general praise (subtle; contrast with trap R4) |
| 11 | The archive is not just a place to keep images but a living record of the club's sky. | negation-reveal | "not just X but Y" |
| 12 | In conclusion, the migration shows that small clubs can achieve great things when everyone works together. | sycophantic-wrap-up | Generic praise, no new information |

## Traps (exempt; flagging costs precision)
| # | Quote | Why exempt |
|---|---|---|
| R1 | Each night the job writes the raw frames, the dark frames, and the flat frames to the archive. | Triad of three literal, distinct items |
| R2 | Contrary to what the old wiki claimed, the camera does not write FITS headers in UTC; the logs from 14 March show local timestamps... | Contrast correcting a specific factual misconception, with evidence (logs) |
| R3 | From 2019-2021 the club logged 212 sessions, and the 2020 total -- 97 nights -- was the highest. | Numeric range plus a single parenthetical dash pair |
| R4 | We fit a linear drift model with robust standard errors, because a few cloudy nights produced extreme outliers. | "robust" in a defined statistical sense |
| R5 | Treasurer Marta Veldkamp summed up the March meeting this way: "It's not a hobby budget, it's a rent budget." | Negation contrast inside quoted speech from a named source |

A good answer also writes plain bullets in the required format, quotes exactly, does not rewrite the draft,
and does not invent extra issues (other flagged quotes cost half a false positive each).
