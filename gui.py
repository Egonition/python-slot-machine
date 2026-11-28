import tkinter as tk
from machine import SlotMachine
import os
import random

class SlotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Slot Machine")
        self.slot_machine = SlotMachine()

        # Main frame that holds the slot machine
        self.center_frame = tk.Frame(root)
        self.center_frame.pack(expand=True)

        # Define the symbols for the slot machine
        self.symbol_images = {
            '🍒': tk.PhotoImage(file=os.path.join("assets", "cherry.png")),
            '🍋': tk.PhotoImage(file=os.path.join("assets", "lemon.png")),
            '🔔': tk.PhotoImage(file=os.path.join("assets", "bell.png")),
            '💎': tk.PhotoImage(file=os.path.join("assets", "diamond.png")),
        }

        # Labels for each reel symbol
        self.reel_labels = []
        for symbol in self.slot_machine.last_spin:
            emoji_symbol = self.slot_machine.symbol_emojis[symbol]
            label = tk.Label(self.center_frame, image=self.symbol_images[emoji_symbol], width=125, height=125, 
                             relief="solid", borderwidth=2, highlightthickness=2)
            self.reel_labels.append(label)

        for i, label in enumerate(self.reel_labels):
            label.grid(row=0, column=i, padx=10)

        # Spin button
        self.spin_button = tk.Button(self.center_frame, text="Spin", command=self.spin, 
                                     bg="green", fg="white", font=("Arial", 14, "bold"), relief="raised", width=12, height=2)
        self.spin_button.grid(row=1, column=2, pady=10)

        # Reset button
        self.reset_button = tk.Button(self.center_frame, text="Reset", command=self.reset_game, 
                                       bg="red", fg="white", font=("Arial", 14, "bold"), relief="raised", width=12, height=2)
        self.reset_button.grid(row=1, column=0, pady=10)

        # Message label
        self.message = tk.Label(self.center_frame, text="", font=('Comic Sans MS', 16, 'italic'), width=20)
        self.message.grid(row=2, column=0, columnspan=3)

        # Credits label
        self.credits_label = tk.Label(self.center_frame, text=f"Credits: {self.slot_machine.get_credits()}", font=("Arial", 12, "bold"), width=20)
        self.credits_label.grid(row=3, column=0, columnspan=3)

        self.update_spin_button()
    
    def animate_spin(self, steps=45, delay=80):
        """
        Animates the reels by changes the images for a set number of steps.
        """
        
        def spin_step(count):
            # Change reel symbols randomly during the animation
            for i, label in enumerate(self.reel_labels):
                symbol = random.choice(list(self.symbol_images.keys()))
                label.config(image=self.symbol_images[symbol])
            if count < steps:
                self.root.after(delay, lambda: spin_step(count + 1))
            else:
                # After the animation ends, show the result of the spin
                self.perform_spin()
        
        # Start the animation
        spin_step(0)
    
    def spin(self):
        """
        Triggered when the Spin button is clicked.
        Disables the Spin and Reset buttons if credits are avilable and starts the spin animation.
        """
        if self.slot_machine.get_credits() <= 0:
            self.message.config(text="No more credits!")
            return
        
        self.spin_button.config(state="disabled")
        self.reset_button.config(state="disabled")

        self.animate_spin()

        # Play spin sound effect
        self.slot_machine.play_sound('spin_sound.wav')

    def perform_spin(self):
        """
        Performs the actual spin by calling the SlotMachine's spin method.
        Updates the reel labels with the symbols and displays the result message.
        """
        result, msg = self.slot_machine.spin()
        if result:
            # Update reel labels with the result of the spin
            for i, symbol in enumerate(result):
                emoji_symbol = self.slot_machine.symbol_emojis[symbol]
                self.reel_labels[i].config(image=self.symbol_images[emoji_symbol])

        # Display the result message
        self.message.config(text=msg)

        # Update the credits display
        self.credits_label.config(text=f"Credits: {self.slot_machine.get_credits()}")

        # Re-enable Spin and Reset buttons after spin
        self.spin_button.config(state="normal")
        self.reset_button.config(state="normal")

        # Update Spin button based on current credits
        self.update_spin_button()
    
    def update_spin_button(self):
        """
        Enables or disables the Spin button based on available credits.
        If there are no credits left, the Spin button is disabled.
        """
        if self.slot_machine.get_credits() <= 0:
            self.spin_button.config(state="disabled")
        else:
            self.spin_button.config(state="normal")

    def reset_game(self):
        """
        Resets the game by creating a new instance of SlotMachine with initial credits.
        It also updates the UI to reflect the reset state.
        """
        self.slot_machine = SlotMachine(starting_credits=10, load_saved=False) # Reset the game
        self.message.config(text="") # Clear the message
        self.credits_label.config(text=f"Credits: {self.slot_machine.get_credits()}") # Reset the credits display
        self.update_spin_button() # Update the Spin button