import tkinter as tk
from gui import SlotGUI

def center_window(win, width=500, height=300):
    """
    Centers the window on the screen with a specific width and height.
    The window is fixed in place and not resizable.
    """
    # Get the screen's width and height
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()

    # Calculate the position to center the window
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))

    # Apply the calculate geometry to the window
    win.geometry(f"{width}x{height}+{x}+{y}")

    # Make the windo non-resizable
    win.resizable(False, False)

if __name__ == "__main__":
    # Create the main window
    root = tk.Tk()

    # Center the window on the screen
    center_window(root, width=500, height=300)

    # Create the SlotGUI application
    app = SlotGUI(root)

    # Start the Tkinter event loop to display window and handle events
    root.mainloop()