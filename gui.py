import random
import tkinter as tk

from machine import SlotMachine, ASSETS_DIR

class SlotGUI:
    """Manages the graphical interface and player interactions."""

    def __init__(self, root):
        self.root = root
        self.root.title("Slot Machine")

        self.slot_machine = SlotMachine()
        self.is_spinning = False

        self.center_frame = tk.Frame(root)
        self.center_frame.pack(expand=True)

        self.symbol_images = {
            symbol: tk.PhotoImage(
                file=str(ASSETS_DIR / filename)
            )
            for symbol, filename in self.slot_machine.symbols.items()
        }

        self.reel_labels = []

        for index, symbol in enumerate(self.slot_machine.last_spin):
            label = tk.Label(
                self.center_frame,
                image=self.symbol_images[symbol],
                width=125,
                height=125,
                relief="solid",
                borderwidth=2,
                highlightthickness=2,
            )

            label.grid(row=0, column=index, padx=10)
            self.reel_labels.append(label)

        self.spin_button = tk.Button(
            self.center_frame,
            text="Spin",
            command=self.spin,
            bg="green",
            fg="white",
            font=("Arial", 14, "bold"),
            relief="raised",
            width=12,
            height=2,
        )

        self.spin_button.grid(row=1, column=2, pady=10)

        self.reset_button = tk.Button(
            self.center_frame,
            text="Reset",
            command=self.reset_game,
            bg="red",
            fg="white",
            font=("Arial", 14, "bold"),
            relief="raised",
            width=12,
            height=2,
        )

        self.reset_button.grid(row=1, column=0, pady=10)

        self.message = tk.Label(
            self.center_frame,
            text="",
            font=("Comic Sans MS", 16, "italic"),
            width=20,
        )

        self.message.grid(row=2, column=0, columnspan=3)

        self.credits_label = tk.Label(
            self.center_frame,
            text=f"Credits: {self.slot_machine.get_credits()}",
            font=("Arial", 12, "bold"),
            width=20,
        )

        self.credits_label.grid(row=3, column=0, columnspan=3)

        self.update_spin_button()

        self.root.protocol("WM_DELETE_WINDOW", self.close_game)

    def update_reels(self, symbols):
        """Update the displayed reel images."""
        for label, symbol in zip(self.reel_labels, symbols):
            label.config(image=self.symbol_images[symbol])

    def update_credits(self):
        """Refresh the displayed credit amount."""
        self.credits_label.config(
            text=f"Credits: {self.slot_machine.get_credits()}"
        )

    def animate_spin(self, steps=45, delay=80):
        """Animate the reels before displaying the final result."""

        def spin_step(count):
            if count >= steps:
                self.perform_spin()
                return

            for label in self.reel_labels:
                symbol = random.choice(
                    list(self.symbol_images.keys())
                )

                label.config(image=self.symbol_images[symbol])

            self.root.after(
                delay,
                lambda: spin_step(count + 1)
            )

        spin_step(0)

    def spin(self):
        """Start a spin when credits are available."""
        if self.is_spinning:
            return

        if self.slot_machine.get_credits() <= 0:
            self.message.config(text="No more credits!")
            return

        self.is_spinning = True

        self.spin_button.config(state="disabled")
        self.reset_button.config(state="disabled")
        self.message.config(text="")

        self.slot_machine.play_sound("spin_sound.wav")
        self.animate_spin()

    def perform_spin(self):
        """Complete the spin and update the interface."""
        result, message = self.slot_machine.spin()

        if result:
            self.update_reels(result)

        self.message.config(text=message)
        self.update_credits()

        self.is_spinning = False
        self.reset_button.config(state="normal")
        self.update_spin_button()

    def update_spin_button(self):
        """Enable spinning only when credits are available."""
        if self.is_spinning or self.slot_machine.get_credits() <= 0:
            self.spin_button.config(state="disabled")
        else:
            self.spin_button.config(state="normal")

    def reset_game(self):
        """Reset the game and refresh the interface."""
        if self.is_spinning:
            return

        symbols = self.slot_machine.reset_game()

        self.update_reels(symbols)
        self.update_credits()

        self.message.config(text="Game reset!")
        self.update_spin_button()

    def close_game(self):
        """Save progress and release resources before closing."""
        self.slot_machine.save_game()
        self.slot_machine.shutdown()
        self.root.destroy()