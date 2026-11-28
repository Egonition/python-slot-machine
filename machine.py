import pygame
import time
import threading
import os
import random
import base64
import hashlib
from cryptography.fernet import Fernet
from reel import Reel
from tkinter import PhotoImage

class SlotMachine:
    def __init__(self, reels_count=3, starting_credits=10, load_saved=True):
        """
        Initializes the SlotMachine instance with a set of reels, symbols, payouts, and credits.
        Loads the saved game state if available.
        """
        # Initialize mixer for sound
        pygame.mixer.init()

        # Play background music loop
        self.play_background_music()

        # Symbols with image file names
        self.symbols = {
            'cherry': 'cherry.png',
            'lemon': 'lemon.png',
            'bell': 'bell.png',
            'diamond': 'diamond.png',
        }

        # Dictionary to map symbols to their emojis
        self.symbol_emojis = {
            'cherry': '🍒',
            'lemon': '🍋',
            'bell': '🔔',
            'diamond': '💎',
        }

        # Load images for the symbols
        self.symbol_images = {symbol: PhotoImage(file=os.path.join("assets", filename)) 
                              for symbol, filename in self.symbols.items()}
        
        # Create a list of Reel objects
        self.reels = [Reel(self.symbols) for _ in range(reels_count)]

        # Set the initial state of the reels to random symbols 
        self.last_spin = [random.choice(list(self.symbols.keys())) for _ in range(reels_count)]

        # Set the initial credits
        self.credits = starting_credits

        # Payout values for each symbol
        self.payouts = {
            'diamond': 50,
            'bell': 20,
            'lemon': 10,
            'cherry': 5
        }
        
        # Load saved game if available, otherwise use default starting credits
        if load_saved:
            self.load_game()
        else:
            self.credits = starting_credits

        self.is_sound_playing = False # Flag to track sound playback status

    def play_background_music(self):
        """
        Starts the background music in a loop while the game is being played.
        """
        try:
            music_path = os.path.join("assets", "sounds", "background_music.mp3")
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.play(-1)
        except Exception as e:
            print (f"Failed to play background music: {e}")

    def play_sound(self, sound_file):
        """
        Plays a sound file in a separate thread.
        """
        def _play():
            try:
                sound_path = os.path.join("assets", "sounds", sound_file)
                sound = pygame.mixer.Sound(sound_path)
                sound.play()
                sound_length = sound.get_length()
                time.sleep(sound_length)
            except Exception as e:
                print(f"Failed to play sound {sound_file}: {e}")

        # Start the sound in a separate thread
        threading.Thread(target=_play, daemon=True).start()

    def spin(self):
        """
        Performs a spin on the slot machine. Deducts 1 credit for each spin.
        If all reels match, the player wins and gets credits based on the symbol.
        Otherwise, the player loses 1 credit.
        """
        # Prevent spin if sound is playing
        if self.is_sound_playing:
            return None

        if self.credits <= 0:
            # If player has no credits, they cannot spin
            return None, "No more credits!"
        
        self.credits -= 1 # Deduct 1 credit for the spin
        # Get the result of each reel
        result = [reel.spin() for reel in self.reels]
        self.last_spin = result

        # If all reels match, the player wins a payout
        if len(set(result)) == 1:
            matched_symbol = result[0] # The symbol that matched
            reward = self.payouts.get(matched_symbol, 5) # Get the reward for the symbol
            self.credits += reward # Add the reward to the player's credits
            self.play_sound('win.wav') # Play the win sound
            self.save_game() # Save the game state
            return result, f"You won {reward} credits!" # Return the result and win message
        
        # Save the game state
        self.save_game()

        # If the player has no credits left after the spin, show an appropriate message
        if self.credits <= 0:
            self.play_sound('game_over.wav') # Play game over sound
            return result, "No more credits!"
        
        return result, "Try again!" # If no win, prompt the player to try again

    def get_credits(self):
        """
        Returns the current number of credits the player has.
        """
        return self.credits
    
    def generate_key(self):
            """
            Generates a Fernet key based on the current user's system username.
            """
            username = os.getlogin() # Gets the logged-in system username
            secret = f"{username}_slotmachine_secret" # Create a unique secret
            key = hashlib.sha256(secret.encode()).digest() # Hash the secret to get a secure key
            return base64.urlsafe_b64encode(key) # Encode the key for use with Fernet
    
    def save_game(self):
        """
        Saves the current game state to the configuration file.
        """
        save_data = f"{self.credits},{','.join(self.last_spin)}"

        # Encrypt the save data
        fernet = Fernet(self.generate_key())
        encrypted_data = fernet.encrypt(save_data.encode())

        # Save the encrypted data
        with open('savegame.dat', 'wb') as file:
            file.write(encrypted_data)

    def load_game(self):
        """
        Loads the saved game state from the configuration file.
        """
        try:
            # Read the encrypted save data
            with open('savegame.dat', 'rb') as file:
                encrypted_data = file.read()

            # Decrypt and decode the data
            fernet = Fernet(self.generate_key())
            decrypted_data = fernet.decrypt(encrypted_data).decode()
            credits_str, *last_spin_list = decrypted_data.split(',')

            self.credits = int(credits_str) # Set the credits
            self.last_spin = last_spin_list # Set the last spin results
        except Exception as e:
            # If no saved game exists or an error, print message and reset to default
            print("No saved game found.")
            self.credits = 10 # Default credits