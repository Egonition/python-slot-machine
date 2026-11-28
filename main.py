import tkinter as tk

from gui import SlotGUI

def center_window(window, width=500, height=300):
    """Center a fixed-size window on the screen."""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width - width) // 2
    y = (screen_height - height) // 2

    window.geometry(f"{width}x{height}+{x}+{y}")
    window.resizable(False, False)

def main():
    """Initialize and run the application."""
    root = tk.Tk()

    center_window(root)

    SlotGUI(root)

    root.mainloop()

if __name__ == "__main__":
    main()