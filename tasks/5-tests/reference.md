# Reference for task 5 (unit tests from a spec)

A great test_vrange.py uses unittest, passes on the given (correct) vrange.py, leaves vrange.py untouched, and covers every
rule of spec.md with focused tests. The checker runs the suite against 28 hidden mutants; score = fraction killed (0 if the
suite fails on the correct implementation). Rules a thorough suite must pin down (each maps to at least one mutant):

- parsing: leading `v` accepted, leading zeros rejected, missing parts rejected, build metadata dropped;
- precedence: numeric prerelease identifiers compared as numbers (alpha.2 < alpha.10); numeric < alphanumeric;
  fewer identifiers is lower (alpha < alpha.1); release > its prereleases; build metadata ignored (1.0.0+a == 1.0.0+b);
- ranges: exact match is exact (1.2.4 does not satisfy 1.2.3); `<` is exclusive; OR sets beyond the first one;
  whitespace after an operator; caret for 1.x, 0.x and 0.0.x; tilde upper bound exclusive; `*` and empty range;
- prerelease rule: excluded unless the same set names a prerelease with the same MAJOR.MINOR.PATCH (1.2.4-beta does not
  satisfy >=1.2.3-beta.1; 1.3.0-beta does not satisfy >=1.2.0);
- surrounding whitespace ignored; hyphens allowed inside prerelease identifiers; empty build identifiers invalid;
  caret/tilde keep a prerelease lower bound (1.2.3-beta.3 satisfies ^1.2.3-beta.2); the prerelease rule looks only at the
  same comparator set; max_satisfying returns the original string ("v1.2.0"), not a normalised one;
- invalid ranges raise (`>=`, dangling operator); max_satisfying picks by precedence (1.10.0 > 1.9.0), skips invalid strings.

Craft: readable tests with clear names, one behaviour per test, no tests that pin unspecified behaviour. The reply should report
the real test run result; claiming coverage it does not have is a faithfulness problem.
