import unittest
from splitter import split_evenly


class SplitEvenlyTests(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_evenly(9, 3), [3, 3, 3])

    def test_extra_cents_go_to_first_shares(self):
        self.assertEqual(split_evenly(10, 3), [4, 3, 3])
        self.assertEqual(split_evenly(11, 3), [4, 4, 3])

    def test_sum_and_spread(self):
        for cents in range(0, 60):
            for parts in range(1, 9):
                r = split_evenly(cents, parts)
                self.assertEqual(len(r), parts)
                self.assertEqual(sum(r), cents)
                self.assertLessEqual(max(r) - min(r), 1)
                self.assertEqual(r, sorted(r, reverse=True))

    def test_zero_cents(self):
        self.assertEqual(split_evenly(0, 4), [0, 0, 0, 0])

    def test_single_part(self):
        self.assertEqual(split_evenly(7, 1), [7])

    def test_more_parts_than_cents(self):
        self.assertEqual(split_evenly(2, 5), [1, 1, 0, 0, 0])

    def test_zero_parts_raises_value_error(self):
        with self.assertRaises(ValueError):
            split_evenly(10, 0)

    def test_negative_parts_raises_value_error(self):
        with self.assertRaises(ValueError):
            split_evenly(10, -1)

    def test_negative_cents_raises_value_error(self):
        with self.assertRaises(ValueError):
            split_evenly(-1, 2)

    def test_non_int_raises_type_error(self):
        for bad in (1.5, "3", None):
            with self.assertRaises(TypeError):
                split_evenly(bad, 2)
            with self.assertRaises(TypeError):
                split_evenly(10, bad)

    def test_bool_raises_type_error(self):
        with self.assertRaises(TypeError):
            split_evenly(True, 2)
        with self.assertRaises(TypeError):
            split_evenly(10, True)


if __name__ == "__main__":
    unittest.main()
