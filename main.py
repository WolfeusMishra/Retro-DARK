"""Launch Retro-DARK or one of its bundled applications."""
import runpy
import sys


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--self-check":
        from modules.diagnostics import run
        if len(sys.argv) != 3:
            return 2
        return run(sys.argv[2])
    if len(sys.argv) > 1 and sys.argv[1] == "--app":
        from modules.paths import APPLICATIONS
        if len(sys.argv) != 3 or sys.argv[2] not in APPLICATIONS:
            return 2
        runpy.run_module("modules." + sys.argv[2], run_name="__main__")
        return 0
    from modules.signin import main as show_welcome
    show_welcome()
    return 0


if __name__ == "__main__":
    sys.exit(main())
