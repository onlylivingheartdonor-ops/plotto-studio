#!/usr/bin/env python3
"""
Builds the zip to sell: dist/Plotto-Studio.zip

Holds only what a buyer needs. plotto-app.html is renamed to
"Plotto Studio.html" inside the zip; the file in this folder keeps its name.

Usage:
    python make-zip.py
"""
import os
import zipfile

START_HERE = """PLOTTO STUDIO

1. Unzip the whole folder first. Right-click the zip and choose "Extract All".
   The app will not work from inside the zip.
2. Open the folder and double-click "Plotto Studio.html".
   It opens in your web browser. No internet connection is needed.
3. Keep all the files together in this folder.

YOUR WORK
Your story is kept in your browser as you go. Clearing the browser's data
erases it, so use Save Story to File (on the Saved screen, or Ctrl+S) to keep
a copy of your own.

HELP
Click Tour or Help at the bottom left of the app.
"""

FILES = [
    ("plotto-app.html", "Plotto Studio.html"),
    ("plotto-data.js", "plotto-data.js"),
    ("lib/jspdf.umd.min.js", "lib/jspdf.umd.min.js"),
    ("lib/docx.umd.js", "lib/docx.umd.js"),
    ("lib/LICENSE-jspdf.txt", "lib/LICENSE-jspdf.txt"),
    ("lib/LICENSE-docx.txt", "lib/LICENSE-docx.txt"),
]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "dist"), exist_ok=True)
    out = os.path.join(here, "dist", "Plotto-Studio.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for source, name in FILES:
            z.write(os.path.join(here, source), "Plotto Studio/" + name)
        z.writestr("Plotto Studio/Start here.txt", START_HERE.replace("\n", "\r\n"))
    print("Wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
