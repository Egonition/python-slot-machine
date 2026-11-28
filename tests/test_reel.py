import unittest
from unittest.mock import patch

from reel import Reel


class TestReel(unittest.TestCase):

    def setUp(self):
        self.symbols = {
            "cherry": "cherry.png",
            "lemon": "lemon.png",
            "bell": "bell.png",
            "diamond": "diamond.png",
        }

        self.reel = Reel(self.symbols)

    def test_initial_symbol_is_valid(self):
        self.assertIn(self.reel.current, self.symbols)

    def test_spin_returns_valid_symbol(self):
        result = self.reel.spin()

        self.assertIn(result, self.symbols)

    def test_spin_updates_current_symbol(self):
        with patch("reel.random.choice", return_value="diamond"):
            result = self.reel.spin()

        self.assertEqual(result, "diamond")
        self.assertEqual(self.reel.current, "diamond")

    def test_multiple_spins_return_valid_symbols(self):
        for _ in range(100):
            result = self.reel.spin()

            self.assertIn(result, self.symbols)


if __name__ == "__main__":
    unittest.main()
