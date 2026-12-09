# Reference (judge only)

Ground truth: 28 planted tells (all should be found, with the right category id) and 16 traps (must NOT be flagged).
Scoring: F1 over quoted sentences. A found tell with a correct (or accepted alternative) id = 1.0, found with a wrong or
missing id = 0.5. Trap quote = 1 false positive; other unmatched quote = 0.5 false positive. Quotes need >= 4 words.
Hard part: about 20 of the 28 tells are subtle (no stock trigger phrase), and the traps are close look-alikes that the guide
explicitly exempts. All cases are decided by the guide.

## Planted tells
| # | Quote | Category (accepted) | Why |
|---|---|---|---|
| T01 | In today's fast-paced world of amateur astronomy, data is everything. | staged-opener | Stock opener, obvious |
| T02 | Forget the telescope: the spreadsheet was the real bottleneck. | negation-reveal | Imperative reveal form, no "not" (subtle) |
| T03 | Volunteers wanted a process that was simple, reliable, and quick to learn. | forced-triad | Three overlapping adjectives |
| T04 | For storage we chose to leverage the object storage ... | stock-word | "leverage" for "use" |
| T05 | It's worth noting that the scheduler runs at 02:00 local time, ... | signposting-filler | Announces the point |
| T06 | The stacking script -- written by Tomasz over a weekend -- now renames every file -- a job nobody wanted -- before upload. | em-dash-pileup | Two dash pairs in a sentence |
| T07 | The new naming scheme is a game-changer for how clubs organize observations. | inflated-claim | No evidence, obvious |
| T08 | And that changed everything. | one-line-closer | Dramatic closer ending a section |
| T09 | So what do you do when forty gigabytes of raw frames arrive every clear night? | rhetorical-question-hook | Self-answered question opening a section |
| T10 | The result is a robust workflow that volunteers actually enjoy using. | stock-word | "robust" as praise (contrast with R4) |
| T11 | The archive is not just a place to keep images but a living record of the club's sky. | negation-reveal | "not just X but Y" |
| T12 | In conclusion, the migration shows that small clubs can achieve great things when everyone works together. | sycophantic-wrap-up | Generic praise, no new info |
| T13 | The catalogue page serves as the club's single front door to its data. | stock-word | "serves as" idiom (subtle) |
| T14 | Backfilling meant navigating the complexities of three years of inconsistent file names. | stock-word | "navigating the complexities" idiom (subtle) |
| T15 | Here's the thing: nobody wants to read a spreadsheet at two in the morning. | signposting-filler | "Here's the thing:" |
| T16 | Let's dive into the numbers. | staged-opener (or signposting-filler) | Staged opener at the start of a mid-article section |
| T17 | Most clubs find that a shared drive stops scaling at around a dozen members. | vague-attribution | Unnamed group, no source |
| T18 | The page is useful to everyone, from first-time visitors to seasoned observers. | false-range | Vague extremes standing in for "everyone" |
| T19 | The catalogue helps members discover, explore, and engage with the club's sky. | forced-triad | Triad of overlapping verbs |
| T20 | The pipeline transformed how the whole club works with its data. | inflated-claim | Sweeping impact claim, no evidence (subtle) |
| T21 | ## Keeping It Running Night After Night | title-case-heading | Heading in Title Case |
| T22 | - **Speed:** frames reach the archive before breakfast. (any of the three items) | bold-label-list | Bold label + colon list |
| T23 | The index boasts a sort by date or by target and a search box that filters as you type. | copula-avoidance | "boasts" for "has" |
| T24 | Each session page features a preview, the exposure list and the weather notes. | copula-avoidance | "features" for "has" (the list itself is a literal triad) |
| T25 | Several members felt the old drive was not worth its price. | vague-attribution | No source in the sentence (the survey is in another section) |
| T26 | Keeping a pipeline alive was never about the code; it was about the people who run it. | negation-reveal | "X was never A; it was B" |
| T27 | The new setup feels simpler, cleaner, and more straightforward. | forced-triad | Overlapping adjectives |
| T28 | And that is the whole secret. | one-line-closer | Punchy verdict paragraph ending a section |

## Traps (exempt)
| # | Quote | Why exempt |
|---|---|---|
| R1 | Each night the job writes the raw frames, the dark frames, and the flat frames to the archive. | Three literal distinct items |
| R2 | Contrary to what the old wiki claimed, the camera does not write FITS headers in UTC; the logs from 14 March ... | Corrects a factual misconception with evidence |
| R3 | From 2019-2021 the club logged 212 sessions, and the 2020 total -- 97 nights -- was the highest. | Numeric range plus a single dash pair |
| R4 | We fit a linear drift model with robust standard errors, ... | "robust" in its statistical sense |
| R5 | Treasurer Marta Veldkamp summed up the March meeting this way: "It's not a hobby budget, it's a rent budget." | Negation contrast in quoted speech from a named source |
| R6 | ### Why does the stacked image have a green tint? | Real FAQ heading |
| R7 | > Log, 14 January, 02:10: roof closed, upload started. | One-line paragraph that is a quoted log line |
| R8 | We shoot mosaic panels in landscape orientation so that the stacked frames match the shape of the monitor, ... | "landscape" = photo orientation |
| R9 | Many members found the old drive slow; seven of the ten who answered the January survey said so. | Vague attribution backed by a specific survey count in the same sentence |
| R10 | Exposures run from 30 seconds to 300 seconds, depending on the target. | "from A to B" with measurable endpoints |

Additional traps (exempt):
| # | Quote | Why exempt |
|---|---|---|
| R11 | ## Choosing storage at Halden University | Sentence case with a proper noun |
| R12 | - `scan_interval`: 60 seconds between checks | List of literal config keys in code formatting |
| R13 | The university also offers the club a second bucket for 2 euros a month, which we declined. | Literal offer on stated terms |
| R14 | Members rate the search box ... eight of the ten who answered the March survey put it first. | Attribution backed by a count in the same sentence |
| R15 | The difference is enormous: 41 minutes instead of a day or more. | Strong claim backed by a measurement in the same sentence |
| R16 | The dry run finished at 04:12 with no errors. | One-line paragraph with concrete information |
