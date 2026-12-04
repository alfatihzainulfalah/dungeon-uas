# main.py
import tkinter as tk
from gui_app import DungeonCrawlerGUI

def main():
    root = tk.Tk()
    app = DungeonCrawlerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
