import tkinter as tk

from config import APP_NAME, VERSION
from config import WINDOW_WIDTH, WINDOW_HEIGHT


def start_app():

    root = tk.Tk()

    root.title(f"{APP_NAME}  Ver {VERSION}")

    root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

    title = tk.Label(
        root,
        text=APP_NAME,
        font=("Meiryo", 20, "bold")
    )

    title.pack(pady=30)

    version = tk.Label(
        root,
        text=f"Version {VERSION}"
    )

    version.pack()

    root.mainloop()