"""Welcome screen for the desktop suite."""
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk

from .paths import asset, launch


class WelcomeScreen:
    def __init__(self, root):
        self.root = root
        root.title("Welcome to DARK")
        root.geometry("996x664")
        with Image.open(asset("img/ui_wel_bg.jpg")) as image:
            self.background = ImageTk.PhotoImage(image.resize((996, 664), Image.Resampling.LANCZOS))
        tk.Label(root, image=self.background).place(x=0, y=0, relwidth=1, relheight=1)
        tk.Label(root, text="DARK", font=("Helvetica", 36, "bold"),
                 bg="white", fg="black").pack(pady=20)
        tk.Label(root, text="Dynamic Application Resource Kit",
                 font=("Helvetica", 24, "bold"), bg="white", fg="black").pack()
        tk.Label(root, text="Welcome to DARK, your collection of desktop applications.",
                 font=("Helvetica", 12), bg="white", wraplength=800).pack(pady=20)
        icon = Image.open(asset("ico/gicon.png"))
        icon.thumbnail((30, 30))
        self.google_icon = ImageTk.PhotoImage(icon)
        ttk.Button(root, text="Login with Google", image=self.google_icon, compound="left",
                   command=self.google_unavailable).pack(side="bottom", pady=10)
        ttk.Button(root, text="Sign Up with DARK", command=lambda: self.open("create_account")).pack(side="bottom", pady=10)
        ttk.Button(root, text="Sign In with DARK", command=lambda: self.open("login")).pack(side="bottom", pady=10)
        ttk.Button(root, text="Skip sign in as Guest", command=lambda: self.open("home")).pack(side="bottom", pady=10)

    def open(self, module):
        try:
            launch(module)
            self.root.destroy()
        except OSError as exc:
            messagebox.showerror("Launch failed", str(exc), parent=self.root)

    def google_unavailable(self):
        messagebox.showinfo("Google login", "Google login is temporarily unavailable.", parent=self.root)


def main():
    root = tk.Tk()
    app = WelcomeScreen(root)
    root.mainloop()


if __name__ == "__main__":
    main()
