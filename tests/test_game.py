import unittest
from unittest.mock import patch

from game import classify_guess, parse_guess, play_game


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


class GameFlowTests(unittest.TestCase):
    @patch("game.random.randint", return_value=42)
    def test_invalid_input_does_not_count_as_attempt(self, _mock_randint):
        inputs = iter(["abc", "101", "42"])
        messages = []

        play_game(input_fn=lambda _prompt: next(inputs), output_fn=messages.append)

        self.assertTrue(any("whole number" in message for message in messages))
        self.assertIn("Correct! You guessed the number in 1 attempt.", messages)

    @patch("game.random.randint", return_value=25)
    def test_low_and_high_hints_then_correct_guess(self, _mock_randint):
        inputs = iter(["10", "50", "25"])
        messages = []

        play_game(input_fn=lambda _prompt: next(inputs), output_fn=messages.append)

        self.assertIn("Too low. Try a higher number.", messages)
        self.assertIn("Too high. Try a lower number.", messages)
        self.assertIn("Correct! You guessed the number in 3 attempts.", messages)


    @patch("game.random.randint", return_value=73)
    def test_plural_attempt_summary(self, _mock_randint):
        inputs = iter(["10", "73"])
        messages = []

        play_game(input_fn=lambda _prompt: next(inputs), output_fn=messages.append)

        self.assertIn("Correct! You guessed the number in 2 attempts.", messages)

    @patch("game.random.randint", return_value=73)
    def test_quit_reveals_target(self, _mock_randint):
        messages = []

        play_game(input_fn=lambda _prompt: "q", output_fn=messages.append)

        self.assertIn("Game ended. The number was 73.", messages)


if __name__ == "__main__":
    unittest.main()
