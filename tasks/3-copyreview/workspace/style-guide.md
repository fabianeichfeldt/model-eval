# Style guide: tells of machine-sounding prose

A "tell" is a construction that makes a text sound generated or padded. Review a draft
against the fifteen categories below. Each category has an id, a description, and
exceptions: constructions that look similar but are NOT a tell and must not be flagged.

Flag a sentence only when it clearly matches a category and no exception applies.
When a sentence matches one category, report it once, under that category.

## 1. `negation-reveal`
A dramatic contrast that denies one thing to announce another: "It's not X, it's Y",
"not just X but Y", "X was never A; it was B", "less about A than about B", and the imperative form
"Forget X: Y was the real problem." (no "not" is needed for the tell).
NOT a tell:
- A contrast that corrects a specific, checkable factual misconception and gives
  evidence for the correction (a log, a number, a date, a source).
- A contrast inside quoted speech from a named source.
- Ordinary negation that is not setting up a reveal ("The script does not run on Sundays").

## 2. `forced-triad`
Three parallel adjectives, nouns, verbs or clauses chosen for rhythm, where the third item adds
little or the items overlap in meaning ("fast, reliable, and easy", "discover, explore, and engage").
NOT a tell:
- A list of three that names three literal, distinct items (three files, three dates,
  three folders, three people).
- Three steps of a procedure, in order.

## 3. `stock-word`
Words that appear far more often in generated text than in plain writing: delve,
tapestry, testament, landscape (figurative), seamless/seamlessly, leverage (as a verb
for "use"), robust (as general praise), pivotal, vibrant, realm, unlock, elevate,
streamline, cutting-edge, and stock idioms such as "serves as", "stands as a reminder",
"plays a pivotal role", "navigate the complexities of".
NOT a tell:
- A technical use in a defined sense, such as "robust standard errors" in statistics,
  or "landscape" meaning photo or page orientation, or terrain.
- The word inside quoted speech from a named source.

## 4. `staged-opener`
A stock opening that announces the topic instead of starting it: "In today's fast-paced
world", "Let's dive in", "Let's dive into the numbers", "Have you ever wondered", "Imagine a
world where". It counts anywhere in the text, including the first sentence of a later section.
NOT a tell:
- An opening that states a concrete fact, date or situation.

## 5. `one-line-closer`
A dramatic one-sentence paragraph that ends a section, adding a punchy verdict instead
of information: "And that changes everything.", "The rest is history."
NOT a tell:
- A one-sentence paragraph that carries new, concrete information (a result, a number,
  a decision).
- A one-line paragraph that is a quoted log line, command output or data record.

## 6. `em-dash-pileup`
A sentence that uses two or more pairs of em dashes for asides (three or more em dashes
in one sentence).
NOT a tell:
- A single parenthetical pair of dashes, or one dash before a final remark.
- A dash or hyphen in a numeric or date range (2019-2021).
- Dashes inside quoted speech.

## 7. `inflated-claim`
Sweeping claims of impact with no evidence in the sentence: revolutionary, game-changing,
unprecedented, world-class, best-in-class, or plainer forms such as "transformed how the
whole club works".
NOT a tell:
- A strong claim supported in the same sentence by a measurement, comparison or source.
- A superlative inside quoted speech from a named source.

## 8. `rhetorical-question-hook`
A question the author asks and then answers, used to start a section or paragraph for
effect: "So what do you do when X?"
NOT a tell:
- A question that is an actual FAQ heading (a heading line) for the answer below it.
- A question quoted from a named person.

## 9. `signposting-filler`
Phrases that announce that a point is coming instead of making it: "It's worth noting
that", "Importantly,", "It should be mentioned that", "Needless to say", "Here's the
thing:".
NOT a tell:
- A sentence that directs the reader to a specific other place ("See the table below").

## 10. `sycophantic-wrap-up`
A closing paragraph that opens with "In conclusion" or "Ultimately" and restates in
generic praise how well things went, adding no new information.
NOT a tell:
- A closing paragraph that gives concrete next steps or open questions.

## 11. `vague-attribution`
A claim credited to unnamed authorities or groups: "experts agree", "most clubs find
that", "many members feel", "it is widely believed".
NOT a tell:
- An attribution that is backed in the same sentence by a named source, or a specific
  count or survey (for example "seven of the ten who answered the January survey").

## 12. `false-range`
A "from A to B" phrase whose endpoints are vague extremes that stand in for "everyone":
"from beginners to seasoned observers", "from hobbyists to professionals".
NOT a tell:
- A range with measurable endpoints: numbers, units, dates ("from 30 seconds to 300
  seconds").

## 13. `title-case-heading`
A heading in Title Case, with every major word capitalised ("## What We Learned Along The Way").
NOT a tell:
- A heading in sentence case that contains proper nouns or names ("## Moving to Halden Cloud").

## 14. `bold-label-list`
A bullet list whose items each start with a bold label and a colon ("- **Speed:** ...",
"- **Safety:** ..."). Quote any one item; report the list once.
NOT a tell:
- A list of literal configuration keys, field names or file names in code formatting
  ("- `scan_interval`: 60 seconds").

## 15. `copula-avoidance`
Fancy verbs used where "is" or "has" would do when describing a thing: "boasts", "features",
"offers", "represents", "stands as" ("The page boasts a search box", "Each page features a map").
NOT a tell:
- The verb in its literal sense, for example an organisation that offers something on stated
  terms or for a price ("The library offers members a locker for 5 euros a month").

## Reporting format
One bullet per issue in review.md:

    - "<exact quote from the draft, at least 4 words>" - <category id>

Quote the draft exactly (a fragment of the sentence is fine, but it must be at least
4 words). Do not flag exempt constructions. Do not rewrite the draft.
