# Retro-DARK

## Windows installer

Download the Windows x64 setup executable from [Releases](https://github.com/OnlineAnuragMishra/Retro-DARK/releases/latest). Run it to install for your Windows user. Python is not required. The installer is unsigned, so Windows may display a publisher warning. Compare the included SHA256SUMS.txt with the downloaded file if desired.

## Build the installer

The release workflow builds on Windows using Python 3.11, PyInstaller and Inno Setup 6. To publish a new release, update VERSION and push to main. The workflow compiles the source, checks the packaged application after a silent installation, and publishes the installer and its SHA256 checksum. Review the workflow result in Actions. GUI interaction and camera capture still require a Windows desktop and a camera.

For a local build, install Python 3.11, the requirements and PyInstaller, then follow the build commands in .github/workflows/release.yml. Compile installer/Retro-DARK.iss with Inno Setup 6 and pass the version from VERSION as AppVersion.

Retro-DARK is a portable Python desktop suite based on the original DARK application. It retains the welcome screen, local account flow, home menu, scientific calculator, file organizer, photo viewer, camera and embedded browser.

## Requirements

Use Python 3.10 or 3.11 with Tk installed. On Linux, Tk may be provided separately by your distribution. The browser requires Qt WebEngine support on your platform.

## Install and launch

Create and activate a virtual environment, then run from the repository root.

    python -m pip install -r requirements.txt
    python main.py

You can launch an individual application with python -m modules.calculator, modules.organizer, modules.photos, modules.camera, modules.browser, modules.home, modules.login or modules.create_account.

## Applications

- The welcome screen offers local signup, login and guest access. Google login displays an availability message, as in the original prototype.
- The calculator supports the original arithmetic and scientific buttons. Expressions are evaluated with a restricted parser.
- The organizer moves recognized files into category folders. Review your folder selection before organizing.
- The photo viewer scans a selected folder and supports next, previous and opening the image or its folder.
- The camera shows the default camera feed and captures a photo on request.
- The browser uses Qt WebEngine and DuckDuckGo search. The location button requests an approximate location from ipinfo.io only when selected and sends your IP address to that service.

## Assets and paths

The img/ and ico/ files used by the applications are the bundled assets from the original archive. Paths are resolved relative to the repository, so the folder can be moved. The original photo title icon pointed to an external folder absent from the archive. The bundled icons-phsc-100.png is used in its place.

## Local accounts

New accounts are stored in a user data directory with salted PBKDF2 password hashes. The old database is not included or migrated because it may contain plaintext passwords. This local login is intended for the desktop prototype and does not secure files against other users of the same operating system account.

## Source notes

The Python modules follow the archived application and the welcome screen was recovered from its notebook. Windows paths and subprocess launch paths were replaced with portable helpers. Account storage and calculator evaluation were updated for safety. The original executable installers, database and notebook outputs are not distributed here.

Camera, browser and desktop windows require a graphical environment and appropriate device permissions. Check asset usage rights before redistributing the bundled images.
