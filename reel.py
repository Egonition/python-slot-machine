import random

class Reel:
    """Represents an individual slot machine reel."""

    def __init__(self, symbols):
        self.symbols = symbols
        self.current = random.choice(list(symbols.keys()))

    def spin(self):
        """Select and return a random symbol."""
        self.current = random.choice(
            list(self.symbols.keys())
        )

        return self.current