"""Noninteractive checks for source and frozen distributions."""
import importlib
import json
from pathlib import Path
import tempfile
import traceback

from .paths import APPLICATIONS, asset

ASSETS = (
    "img/ui_wel_bg.jpg", "img/ui_hs_bg.jpg", "img/ui_br_bg.jpg", "img/ui_bg.png",
    "img/default_placeholder.png", "ico/gicon.png", "ico/icons-phsc-100.png",
    "ico/icons8-internet-100.png", "ico/login_ico/icons8-login-64.png",
)


def run(report_path):
    report = {"ok": False, "checks": []}
    try:
        import tkinter
        tkinter.Tcl()
        report["checks"].append("Tcl/Tk runtime available")
        for name in sorted(APPLICATIONS):
            importlib.import_module("modules." + name)
        report["checks"].append("All application modules imported")
        from PIL import Image
        for path in ASSETS:
            with Image.open(asset(path)) as image:
                image.verify()
        report["checks"].append("All bundled images opened")
        from .calculator_math import calculate
        if calculate("sqrt(9) + 2 * 4") != 11:
            raise RuntimeError("Calculator returned an unexpected result")
        try:
            calculate("__import__('os')")
        except ValueError:
            pass
        else:
            raise RuntimeError("Calculator accepted an unsupported expression")
        report["checks"].append("Calculator evaluation and restrictions checked")
        from . import accounts
        with tempfile.TemporaryDirectory() as temp:
            original = accounts.database_path
            accounts.database_path = lambda: Path(temp) / "accounts.db"
            try:
                accounts.create("Smoke Check", "check-user", "temporary-check-password")
                if not accounts.verify("check-user", "temporary-check-password"):
                    raise RuntimeError("Account verification failed")
                if accounts.verify("check-user", "wrong-password"):
                    raise RuntimeError("Account accepted an incorrect password")
            finally:
                accounts.database_path = original
        report["checks"].append("Temporary account creation and verification checked")
        report["ok"] = True
    except Exception:
        report["error"] = traceback.format_exc()
    try:
        Path(report_path).write_text(json.dumps(report, indent=2), encoding="utf-8")
    except OSError:
        return 2
    return 0 if report["ok"] else 1
