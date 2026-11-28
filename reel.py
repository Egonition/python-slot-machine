import random

class Reel:
    def __init__(self, symbols):
        """
        Initializes the Reel with a set of symbols.
        The reel starts with a random symbol from the provided symbols.
        """
        self.symbols = symbols # Store the symbols dictionary
        # Initialize the current symbol to a random symbol
        self.current = random.choice(list(symbols.keys()))

    def spin(self):
        """
        Spins the reel by choosing a random symbol.
        The current symbol is updated to a random symbol.
        Returns the symbol.
        """
        self.current = random.choice(list(self.symbols.keys())) # Select a random symbol
        return self.current # Return the symbol