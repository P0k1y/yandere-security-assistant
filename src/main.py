import tkinter as tk
from ui import SecurityAssistantApp


def main() -> None:
    root = tk.Tk()
    SecurityAssistantApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
