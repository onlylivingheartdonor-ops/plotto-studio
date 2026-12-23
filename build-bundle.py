#!/usr/bin/env python3
"""
Bundles plotto-data.js + the jsPDF/docx libraries in lib/ + plotto-app.html
into a single standalone plotto-studio-vNN-bundled.html.

Use this only when you need a true single-file deliverable (e.g. to send to
a playtester, or to archive a release). For day-to-day editing, just work
in plotto-app.html and plotto-data.js directly -- no need to run this.

Usage:
    python3 build-bundle.py [output_filename.html]
"""
import re
import sys

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("</script", "<\\/script")

def main():
    out_name = sys.argv[1] if len(sys.argv) > 1 else "plotto-studio-bundled.html"

    with open("plotto-app.html", encoding="utf-8") as f:
        html = f.read()
    with open("plotto-data.js", encoding="utf-8") as f:
        data_js = f.read()

    jspdf_js = read("lib/jspdf.umd.min.js")
    docx_js = read("lib/docx.umd.js")

    # Replace the three <script src="..."> tags with inlined <script> blocks.
    html = html.replace(
        '<script src="lib/jspdf.umd.min.js"></script>',
        f"<script>\n{jspdf_js}\n</script>",
    )
    html = html.replace(
        '<script src="lib/docx.umd.js"></script>',
        f"<script>\n{docx_js}\n</script>",
    )
    html = html.replace(
        '<script src="plotto-data.js"></script>',
        f"<script>\n{data_js}\n</script>",
    )

    with open(out_name, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Wrote {out_name} ({len(html)} bytes)")

if __name__ == "__main__":
    main()
