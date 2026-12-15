#!/usr/bin/env python3
"""
Bundles plotto-data.js + the CDN-hosted jsPDF/docx libraries + plotto-app.html
into a single standalone plotto-studio-vNN-bundled.html.

Use this only when you need a true single-file deliverable (e.g. to send to
a playtester, or to archive a release). For day-to-day editing, just work
in plotto-app.html and plotto-data.js directly -- no need to run this.

Requires internet access (to fetch the CDN library files once).

Usage:
    python3 build-bundle.py [output_filename.html]
"""
import re
import sys
import urllib.request

JSPDF_URL = "https://cdnjs.cloudflare.com/ajax/libs/jspdf/4.2.1/jspdf.umd.min.js"
DOCX_URL = "https://cdn.jsdelivr.net/npm/docx@9.7.1/build/index.umd.js"

def fetch(url):
    print(f"Fetching {url} ...")
    with urllib.request.urlopen(url) as resp:
        return resp.read().decode("utf-8")

def main():
    out_name = sys.argv[1] if len(sys.argv) > 1 else "plotto-studio-bundled.html"

    with open("plotto-app.html", encoding="utf-8") as f:
        html = f.read()
    with open("plotto-data.js", encoding="utf-8") as f:
        data_js = f.read()

    jspdf_js = fetch(JSPDF_URL)
    docx_js = fetch(DOCX_URL)

    # Replace the three <script src="..."> tags with inlined <script> blocks.
    html = html.replace(
        '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/4.2.1/jspdf.umd.min.js"></script>',
        f"<script>\n{jspdf_js}\n</script>",
    )
    html = html.replace(
        '<script src="https://cdn.jsdelivr.net/npm/docx@9.7.1/build/index.umd.js"></script>',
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
