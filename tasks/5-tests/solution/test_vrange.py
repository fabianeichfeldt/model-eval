import unittest

from vrange import compare, max_satisfying, parse_version, satisfies


class ParseVersion(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(parse_version("1.2.3"), (1, 2, 3, ()))

    def test_prerelease_identifiers(self):
        self.assertEqual(parse_version("1.2.3-alpha.10"), (1, 2, 3, ("alpha", 10)))

    def test_build_dropped_and_v_prefix(self):
        self.assertEqual(parse_version(" v1.2.3+build.7 "), (1, 2, 3, ()))

    def test_invalid(self):
        for s in ["1.2", "01.2.3", "1.02.3", "1.2.03", "1.2.3-", "1.2.3-a..b", "x1.2.3", ""]:
            with self.assertRaises(ValueError, msg=s):
                parse_version(s)


class Compare(unittest.TestCase):
    def test_numeric_parts(self):
        self.assertEqual(compare("1.10.0", "1.9.0"), 1)
        self.assertEqual(compare("1.2.3", "1.2.4"), -1)
        self.assertEqual(compare("v1.2.3", "1.2.3"), 0)

    def test_release_above_prerelease(self):
        self.assertEqual(compare("1.0.0-rc.1", "1.0.0"), -1)
        self.assertEqual(compare("1.0.0", "1.0.0-rc.1"), 1)

    def test_prerelease_numeric(self):
        self.assertEqual(compare("1.0.0-alpha.2", "1.0.0-alpha.10"), -1)

    def test_numeric_below_alnum(self):
        self.assertEqual(compare("1.0.0-1", "1.0.0-alpha"), -1)
        self.assertEqual(compare("1.0.0-alpha", "1.0.0-1"), 1)

    def test_ascii_order(self):
        self.assertEqual(compare("1.0.0-Beta", "1.0.0-alpha"), -1)
        self.assertEqual(compare("1.0.0-alpha", "1.0.0-beta"), -1)

    def test_shorter_is_lower(self):
        self.assertEqual(compare("1.0.0-alpha", "1.0.0-alpha.1"), -1)
        self.assertEqual(compare("1.0.0-alpha.1", "1.0.0-alpha"), 1)

    def test_build_ignored(self):
        self.assertEqual(compare("1.0.0+a", "1.0.0+b"), 0)
        self.assertEqual(compare("1.0.0+b", "1.0.0"), 0)


class Satisfies(unittest.TestCase):
    def test_exact(self):
        self.assertTrue(satisfies("1.2.3", "1.2.3"))
        self.assertTrue(satisfies("1.2.3", "=1.2.3"))
        self.assertFalse(satisfies("1.2.4", "1.2.3"))
        self.assertFalse(satisfies("1.2.4", "=1.2.3"))

    def test_bounds(self):
        self.assertFalse(satisfies("2.0.0", "<2.0.0"))
        self.assertTrue(satisfies("2.0.0", "<=2.0.0"))
        self.assertFalse(satisfies("1.0.0", ">1.0.0"))
        self.assertTrue(satisfies("1.0.0", ">=1.0.0"))

    def test_and_set(self):
        self.assertTrue(satisfies("1.5.0", ">=1.2.0 <2.0.0"))
        self.assertFalse(satisfies("2.5.0", ">=1.2.0 <2.0.0"))

    def test_or_sets(self):
        self.assertTrue(satisfies("3.1.0", "<2.0.0 || >=3.0.0"))
        self.assertTrue(satisfies("1.0.0", "<2.0.0 || >=3.0.0"))
        self.assertFalse(satisfies("2.5.0", "<2.0.0 || >=3.0.0"))

    def test_space_after_operator(self):
        self.assertTrue(satisfies("1.2.3", ">= 1.2.3"))
        self.assertFalse(satisfies("1.2.2", ">= 1.2.3"))

    def test_caret_major(self):
        self.assertTrue(satisfies("1.9.9", "^1.2.3"))
        self.assertFalse(satisfies("2.0.0", "^1.2.3"))
        self.assertFalse(satisfies("1.2.2", "^1.2.3"))

    def test_caret_zero_major(self):
        self.assertTrue(satisfies("0.2.9", "^0.2.3"))
        self.assertFalse(satisfies("0.3.0", "^0.2.3"))

    def test_caret_zero_minor(self):
        self.assertTrue(satisfies("0.0.3", "^0.0.3"))
        self.assertFalse(satisfies("0.0.4", "^0.0.3"))

    def test_tilde(self):
        self.assertTrue(satisfies("1.2.9", "~1.2.3"))
        self.assertFalse(satisfies("1.3.0", "~1.2.3"))

    def test_star_and_empty(self):
        self.assertTrue(satisfies("5.0.0", "*"))
        self.assertTrue(satisfies("5.0.0", ""))
        self.assertFalse(satisfies("5.0.0-rc.1", "*"))

    def test_prerelease_excluded_by_default(self):
        self.assertFalse(satisfies("1.3.0-beta", ">=1.2.0"))

    def test_prerelease_needs_same_tuple(self):
        self.assertTrue(satisfies("1.2.3-beta.2", ">=1.2.3-beta.1"))
        self.assertFalse(satisfies("1.2.4-beta", ">=1.2.3-beta.1"))

    def test_v_prefix(self):
        self.assertTrue(satisfies("v1.2.3", "^1.0.0"))

    def test_invalid(self):
        for r in [">=", "1.2", ">=1.2.3 <", "^"]:
            with self.assertRaises(ValueError, msg=r):
                satisfies("1.2.3", r)
        with self.assertRaises(ValueError):
            satisfies("1.2", "*")


class MoreRules(unittest.TestCase):
    def test_surrounding_whitespace(self):
        self.assertEqual(parse_version(" 1.2.3\t"), (1, 2, 3, ()))

    def test_hyphen_in_prerelease_identifier(self):
        self.assertEqual(parse_version("1.0.0-rc-1"), (1, 0, 0, ("rc-1",)))

    def test_empty_build_identifiers_invalid(self):
        for s in ["1.2.3+", "1.2.3+a..b"]:
            with self.assertRaises(ValueError, msg=s):
                parse_version(s)

    def test_prerelease_rule_is_per_set(self):
        self.assertFalse(satisfies("1.2.3-beta.2", ">=1.0.0 || =1.2.3-beta.9"))
        self.assertTrue(satisfies("1.2.3-beta.2", ">=1.0.0 || >=1.2.3-beta.1 <1.3.0"))

    def test_caret_and_tilde_keep_prerelease_floor(self):
        self.assertTrue(satisfies("1.2.3-beta.3", "^1.2.3-beta.2"))
        self.assertTrue(satisfies("1.2.3-beta.3", "~1.2.3-beta.2"))
        self.assertFalse(satisfies("1.2.3-beta.1", "^1.2.3-beta.2"))


class MaxSatisfying(unittest.TestCase):
    def test_returns_original_string(self):
        self.assertEqual(max_satisfying([" 1.1.0", "v1.2.0"], "*"), "v1.2.0")

    def test_highest_by_precedence(self):
        self.assertEqual(max_satisfying(["1.2.3", "1.10.0", "1.9.0", "2.0.0"], "^1.0.0"), "1.10.0")

    def test_skips_invalid_and_prereleases(self):
        self.assertEqual(max_satisfying(["bad", "1.0.0", "1.1.0-rc.1"], ">=1.0.0"), "1.0.0")

    def test_none(self):
        self.assertIsNone(max_satisfying(["0.1.0"], "^1.0.0"))

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            max_satisfying(["1.0.0"], ">=")
