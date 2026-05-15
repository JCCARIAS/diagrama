import tkinter as tk
from gui import CompilerGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = CompilerGUI(root)
    root.mainloop()