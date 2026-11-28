import random
from pathlib import Path

import pygame
from cryptography.fernet import Fernet, InvalidToken

from reel import Reel


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
SOUNDS_DIR = ASSETS_DIR / "sounds"
SAVE_FILE = BASE_DIR / "savegame.dat"
KEY_FILE = BASE_DIR / "savegame.key"


class SlotMachine:
    """Manages slot machine logic, audio, credits, and game persistence."""

    def __init__(self, reels_count=3, starting_credits=10, load_saved=True):
        self.starting_credits = starting_credits
        self.credits = starting_credits

        self.symbols = {
            "cherry": "cherry.png",
            "lemon": "lemon.png",
            "bell": "bell.png",
            "diamond": "diamond.png",
        }

        self.symbol_emojis = {
            "cherry": "🍒",
            "lemon": "🍋",
            "bell": "🔔",
            "diamond": "💎",
        }

        self.payouts = {
            "diamond": 50,
            "bell": 20,
            "lemon": 10,
            "cherry": 5,
        }

        self.reels = [
            Reel(self.symbols) for _ in range(reels_count)
        ]

        self.last_spin = [
            reel.current for reel in self.reels
        ]

        self.audio_enabled = False
        self.initialize_audio()

        if load_saved:
            self.load_game()

    def initialize_audio(self):
        """Initialize audio without preventing the game from running."""
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            self.audio_enabled = True
            self.play_background_music()

        except pygame.error as error:
            print(f"Audio unavailable: {error}")

    def play_background_music(self):
        """Play background music continuously."""
        if not self.audio_enabled:
            return

        try:
            music_path = SOUNDS_DIR / "background_music.mp3"

            pygame.mixer.music.load(str(music_path))
            pygame.mixer.music.play(-1)

        except (pygame.error, OSError) as error:
            print(f"Failed to play background music: {error}")

    def play_sound(self, sound_file):
        """Play a sound effect without blocking the interface."""
        if not self.audio_enabled:
            return

        try:
            sound_path = SOUNDS_DIR / sound_file

            sound = pygame.mixer.Sound(str(sound_path))
            sound.play()

        except (pygame.error, OSError) as error:
            print(f"Failed to play sound {sound_file}: {error}")

    def spin(self):
        """Spin the reels, calculate payouts, and save the game."""
        if self.credits <= 0:
            return None, "No more credits!"

        self.credits -= 1

        result = [reel.spin() for reel in self.reels]
        self.last_spin = result

        if len(set(result)) == 1:
            matched_symbol = result[0]
            reward = self.payouts[matched_symbol]

            self.credits += reward
            self.play_sound("win.wav")

            message = f"You won {reward} credits!"

        elif self.credits <= 0:
            self.play_sound("game_over.wav")
            message = "No more credits!"

        else:
            message = "Try again!"

        self.save_game()

        return result, message

    def get_credits(self):
        """Return the current number of credits."""
        return self.credits

    def reset_game(self):
        """Reset credits and reels, then save the new game state."""
        self.credits = self.starting_credits

        self.last_spin = [
            reel.spin() for reel in self.reels
        ]

        self.save_game()

        return self.last_spin

    def generate_key(self):
        """Load an existing encryption key or generate a new one."""
        if KEY_FILE.exists():
            return KEY_FILE.read_bytes()

        key = Fernet.generate_key()
        KEY_FILE.write_bytes(key)

        return key

    def save_game(self):
        """Encrypt and save the current game state."""
        try:
            save_data = (
                f"{self.credits},{','.join(self.last_spin)}"
            )

            fernet = Fernet(self.generate_key())
            encrypted_data = fernet.encrypt(save_data.encode())

            temporary_file = SAVE_FILE.with_suffix(".tmp")
            temporary_file.write_bytes(encrypted_data)
            temporary_file.replace(SAVE_FILE)

        except (OSError, ValueError) as error:
            print(f"Failed to save game: {error}")

    def load_game(self):
        """Load, decrypt, and validate saved game data."""
        if not SAVE_FILE.exists():
            return

        try:
            encrypted_data = SAVE_FILE.read_bytes()

            fernet = Fernet(self.generate_key())
            decrypted_data = fernet.decrypt(
                encrypted_data
            ).decode()

            credits_str, *saved_symbols = decrypted_data.split(",")

            credits = int(credits_str)

            if credits < 0:
                raise ValueError("Invalid credit amount.")

            if len(saved_symbols) != len(self.reels):
                raise ValueError("Invalid number of saved reels.")

            if any(
                symbol not in self.symbols
                for symbol in saved_symbols
            ):
                raise ValueError("Invalid saved reel symbol.")

            self.credits = credits
            self.last_spin = saved_symbols

            for reel, symbol in zip(self.reels, saved_symbols):
                reel.current = symbol

        except (OSError, InvalidToken, ValueError) as error:
            print(f"Unable to load saved game: {error}")

    def shutdown(self):
        """Release audio resources when the application closes."""
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.quit()
