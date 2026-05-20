#!/usr/bin/env python3
"""Download the cookbook's fonts from Google Fonts into build/templates/fonts/.

All three families (Playfair Display, Lora, Caveat) are licensed under the SIL
Open Font License, so the font files can be committed to the repo. Run this once
after cloning; afterwards `make build` works fully offline.

    python3 build/fetch_fonts.py
"""
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.path.join(HERE, "templates", "fonts")

CSS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Playfair+Display:wght@400;700&"
    "family=Lora:ital,wght@0,400;0,600;1,400&"
    "family=Caveat:wght@400;700&display=swap"
)

# A modern User-Agent makes Google Fonts serve compact .woff2 files split by
# character subset. WeasyPrint reads .woff2 (the `brotli` package handles
# decompression), so we keep only the `latin` subset — all we need here.
MODERN_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": MODERN_UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def main():
    os.makedirs(FONTS_DIR, exist_ok=True)
    try:
        css = fetch(CSS_URL).decode("utf-8")
    except Exception as exc:  # noqa: BLE001
        print(f"Could not reach Google Fonts: {exc}", file=sys.stderr)
        print("The PDF will fall back to system serif fonts.", file=sys.stderr)
        return 1

    # Each @font-face block is preceded by a /* subset */ comment. Keep `latin`.
    pattern = re.compile(r"/\*\s*([\w-]+)\s*\*/\s*@font-face\s*\{(.*?)\}", re.S)
    count = 0
    for subset, block in pattern.findall(css):
        if subset != "latin":
            continue
        fam = re.search(r"font-family:\s*'([^']+)'", block)
        weight = re.search(r"font-weight:\s*(\d+)", block)
        style = re.search(r"font-style:\s*(\w+)", block)
        url = re.search(r"url\(([^)]+)\)", block)
        if not (fam and url):
            continue
        fam_slug = fam.group(1).replace(" ", "")
        w = weight.group(1) if weight else "400"
        s = style.group(1) if style else "normal"
        suffix = "-italic" if s == "italic" else ""
        clean_url = url.group(1).strip("'\"")
        ext_match = re.search(r"\.(woff2|woff|ttf)", clean_url)
        ext = "." + ext_match.group(1) if ext_match else ".woff2"
        name = f"{fam_slug}-{w}{suffix}{ext}"
        data = fetch(clean_url)
        with open(os.path.join(FONTS_DIR, name), "wb") as fh:
            fh.write(data)
        print(f"  {name}  ({len(data) // 1024} KB)")
        count += 1

    if not count:
        print("No latin @font-face blocks found.", file=sys.stderr)
        return 1
    print(f"Downloaded {count} font file(s) to {FONTS_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
