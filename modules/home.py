import sys
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import subprocess
from .paths import asset, launch, ROOT

class ButtonDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("DARK Menu")
        self.root.geometry("996x664")

        bg_image = Image.open(asset("img/ui_hs_bg.jpg")).resize((996, 664), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_image)
        self.bg_label = tk.Label(root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        title_label = tk.Label(root, text="DARK", font=("Pulpen Snowman", 24, "bold"), fg="black")
        title_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")

        tagline_label = tk.Label(root, text="One App instead of Many", font=("Helvetica", 12), fg="black")
        tagline_label.grid(row=1, column=0, padx=20, pady=5, sticky="w")

        user_label = tk.Label(root, text="Welcome, Dear User", font=("Helvetica", 14), fg="black")
        user_label.grid(row=2, column=0, padx=20, pady=5, sticky="w")

        button_data = [
            ("DARK Photos", "photos"),
            ("DARK Calculator", "calculator"),
            ("DARK Declutter", "organizer"),
            ("DARK Camera", "camera"),
            ("DARK Browser", "browser"),
            ("Install Modules", None)
        ]

        for row, (text, script) in enumerate(button_data, start=3):
            if script is not None:
                command = lambda s=script: self.run_script(s)
            else:
                command = self.install_modules
            button = tk.Button(root, text=text, command=command, fg="black")
            button.grid(row=row, column=0, padx=20, pady=10, sticky="n")

    def run_script(self, script_name):
        try:
            launch(script_name)
        except OSError as exc:
            messagebox.showerror("Launch failed", str(exc), parent=self.root)

    def install_modules(self):
        if getattr(sys, "frozen", False):
            messagebox.showinfo("Module Installation", "Dependencies are included in this installation.", parent=self.root)
            return
        if not messagebox.askyesno("Install modules", "Install the dependencies into this Python environment?", parent=self.root):
            return
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")])
            messagebox.showinfo("Module Installation", "Modules installed successfully!", parent=self.root)
        except (OSError, subprocess.CalledProcessError) as exc:
            messagebox.showerror("Module Installation", str(exc), parent=self.root)

if __name__ == "__main__":
    root = tk.Tk()
    app = ButtonDemo(root)
    root.mainloop()
