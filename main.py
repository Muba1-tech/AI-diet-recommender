import tkinter as tk
import os
import sys

# Add project root to Python path (important for src imports)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(CURRENT_DIR)

from app.gui import DietApp


def main():
    # Ensure required folders exist
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    # Initialize Tkinter window
    root = tk.Tk()
    app = DietApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()