"""Launch the desktop CRM application."""

import ttkbootstrap as ttk

from login import LoginWindow


def main():
    root = ttk.Window(themename="flatly")
    LoginWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
