"""Locate bundled assets and launch the desktop applications."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
APPLICATIONS = {"signin", "create_account", "login", "home", "calculator",
                "organizer", "photos", "camera", "browser"}


def asset(relative):
    return ROOT / relative


def launch(module):
    if module not in APPLICATIONS:
        raise ValueError("Unknown application")
    if getattr(sys, "frozen", False):
        command = [sys.executable, "--app", module]
    else:
        command = [sys.executable, "-m", f"modules.{module}"]
    subprocess.Popen(command, cwd=ROOT)


def set_icon(root):
    import tkinter as tk
    image = tk.PhotoImage(file=str(asset("ico/login_ico/icons8-login-64.png")))
    root.iconphoto(True, image)
    root._icon_image = image


def open_path(path):
    path = str(Path(path).resolve())
    if sys.platform == "win32":
        os.startfile(path)
    elif sys.platform == "darwin":
        subprocess.Popen(["open", path])
    else:
        subprocess.Popen(["xdg-open", path])
