import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import SlotMachine


class TestSlotMachine(unittest.TestCase):

    def setUp(self):
        # Create an isolated directory for test save files.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.save_file = Path(self.temp_dir.name) / "savegame.dat"
        self.key_file = Path(self.temp_dir.name) / "savegame.key"

        # Redirect save files away from the actual application.
        save_patch = patch("machine.SAVE_FILE", self.save_file)
        key_patch = patch("machine.KEY_FILE", self.key_file)

        save_patch.start()
        key_patch.start()

        self.addCleanup(save_patch.stop)
        self.addCleanup(key_patch.stop)

        # Disable audio during testing.
        audio_patch = patch.object(
            SlotMachine,
            "initialize_audio"
        )

        audio_patch.start()
        self.addCleanup(audio_patch.stop)

        self.machine = SlotMachine(load_saved=False)

    def test_initial_credits(self):
        self.assertEqual(self.machine.get_credits(), 10)

    def test_initial_reel_count(self):
        self.assertEqual(len(self.machine.reels), 3)

    def test_initial_symbols_are_valid(self):
        for symbol in self.machine.last_spin:
            self.assertIn(symbol, self.machine.symbols)

    def test_losing_spin_deducts_credit(self):
        with patch(
            "reel.Reel.spin",
            side_effect=["cherry", "lemon", "bell"]
        ):
            result, message = self.machine.spin()

        self.assertEqual(self.machine.get_credits(), 9)
        self.assertEqual(result, ["cherry", "lemon", "bell"])
        self.assertEqual(message, "Try again!")

    def test_diamond_payout(self):
        with patch("reel.Reel.spin", return_value="diamond"):
            result, message = self.machine.spin()

        self.assertEqual(self.machine.get_credits(), 59)
        self.assertEqual(message, "You won 50 credits!")

    def test_bell_payout(self):
        with patch("reel.Reel.spin", return_value="bell"):
            self.machine.spin()

        self.assertEqual(self.machine.get_credits(), 29)

    def test_lemon_payout(self):
        with patch("reel.Reel.spin", return_value="lemon"):
            self.machine.spin()

        self.assertEqual(self.machine.get_credits(), 19)

    def test_cherry_payout(self):
        with patch("reel.Reel.spin", return_value="cherry"):
            self.machine.spin()

        self.assertEqual(self.machine.get_credits(), 14)

    def test_spin_without_credits(self):
        self.machine.credits = 0

        result, message = self.machine.spin()

        self.assertIsNone(result)
        self.assertEqual(message, "No more credits!")
        self.assertEqual(self.machine.get_credits(), 0)

    def test_last_credit_losing_spin(self):
        self.machine.credits = 1

        with patch(
            "reel.Reel.spin",
            side_effect=["cherry", "lemon", "bell"]
        ):
            result, message = self.machine.spin()

        self.assertEqual(self.machine.get_credits(), 0)
        self.assertEqual(message, "No more credits!")

    def test_reset_restores_credits(self):
        self.machine.credits = 25

        self.machine.reset_game()

        self.assertEqual(self.machine.get_credits(), 10)

    def test_reset_returns_valid_symbols(self):
        symbols = self.machine.reset_game()

        self.assertEqual(len(symbols), 3)

        for symbol in symbols:
            self.assertIn(symbol, self.machine.symbols)

    def test_encryption_key_is_created(self):
        self.machine.generate_key()

        self.assertTrue(self.key_file.exists())

    def test_encryption_key_is_reused(self):
        first_key = self.machine.generate_key()
        second_key = self.machine.generate_key()

        self.assertEqual(first_key, second_key)

    def test_save_file_is_created(self):
        self.machine.save_game()

        self.assertTrue(self.save_file.exists())

    def test_save_and_load_game(self):
        self.machine.credits = 35
        self.machine.last_spin = [
            "diamond",
            "bell",
            "cherry",
        ]

        self.machine.save_game()

        loaded_machine = SlotMachine()

        self.assertEqual(loaded_machine.get_credits(), 35)

        self.assertEqual(
            loaded_machine.last_spin,
            ["diamond", "bell", "cherry"]
        )

        self.assertEqual(
            [reel.current for reel in loaded_machine.reels],
            ["diamond", "bell", "cherry"]
        )

    def test_reset_is_saved(self):
        self.machine.credits = 50
        self.machine.reset_game()

        loaded_machine = SlotMachine()

        self.assertEqual(loaded_machine.get_credits(), 10)
        self.assertEqual(
            loaded_machine.last_spin,
            self.machine.last_spin
        )

    def test_corrupted_save_file(self):
        self.save_file.write_bytes(b"invalid save data")

        with patch("builtins.print"):
            loaded_machine = SlotMachine()

        self.assertEqual(loaded_machine.get_credits(), 10)

    def test_negative_saved_credits(self):
        self.machine.credits = -10
        self.machine.save_game()

        with patch("builtins.print"):
            loaded_machine = SlotMachine()

        self.assertEqual(loaded_machine.get_credits(), 10)

    def test_invalid_saved_symbols(self):
        self.machine.last_spin = [
            "invalid",
            "bell",
            "cherry",
        ]

        self.machine.save_game()

        with patch("builtins.print"):
            loaded_machine = SlotMachine()

        for symbol in loaded_machine.last_spin:
            self.assertIn(symbol, loaded_machine.symbols)

    def test_invalid_saved_reel_count(self):
        self.machine.last_spin = ["cherry"]

        self.machine.save_game()

        with patch("builtins.print"):
            loaded_machine = SlotMachine()

        self.assertEqual(len(loaded_machine.last_spin), 3)


if __name__ == "__main__":
    unittest.main()
