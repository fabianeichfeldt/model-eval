# split_evenly(cents, parts)

Splits a monetary amount, given as a non-negative integer number of cents, into `parts` shares.

- Returns a list of `parts` integers whose sum equals `cents` exactly.
- Shares differ by at most 1 cent. When the amount does not divide evenly, the extra cents go to the first shares (earlier shares are never smaller than later ones).
- `cents == 0` returns a list of zeros.
- Raises `ValueError` if `parts < 1` or `cents < 0`.
- Raises `TypeError` if either argument is not an `int` (bool is not accepted).
