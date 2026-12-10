import unittest

from game import classify_guess, parse_guess


class GuessLogicTests(unittest.TestCase):
    def test_guess_below_target(self):
        self.assertEqual(classify_guess(25, 50), "low")

    def test_guess_above_target(self):
        self.assertEqual(classify_guess(75, 50), "high")

    def test_correct_guess(self):
        self.assertEqual(classify_guess(50, 50), "correct")

    def test_out_of_range_guess_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_guess(0, 50)

    def test_out_of_range_target_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_guess(50, 101)

    def test_parse_valid_integer(self):
        self.assertEqual(parse_guess(" 42 "), 42)

    def test_parse_invalid_and_out_of_range_values(self):
        for value in ("abc", "", "0", "101", "3.5"):
            with self.subTest(value=value):
                self.assertIsNone(parse_guess(value))


if __name__ == "__main__":
    unittest.main()
