#!/usr/bin/env python3
"""Render the printable PDF cookbook from recipes.json.

    python3 build/build_pdf.py

Reads recipes.json + content/*.md, renders cookbook.html.j2 with Jinja2 and
hands the result to WeasyPrint. Output: dist/cookbook.pdf.
"""
import json
import os
import re
import sys

from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sections import CONFIG, group_by_section  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(ROOT, "build", "templates")
STYLES = os.path.join(TEMPLATES, "styles")
CONTENT = os.path.join(ROOT, "content")
DIST = os.path.join(ROOT, "dist")
RECIPES_JSON = os.path.join(ROOT, "recipes.json")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def md_to_html(text):
    """A tiny Markdown subset — #/##/### headings, '- ' lists, **bold**,
    *italic* and blank-line paragraphs. Enough for the dedication and intro."""
    def inline(s):
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*(?!\*)", r"<em>\1</em>", s)
        return s

    out, para = [], []
    in_list = False

    def flush_para():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        heading = re.match(r"(#{1,3})\s+(.*)", line)
        if heading:
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
        elif line.startswith("- "):
            flush_para()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        else:
            para.append(line)
    flush_para()
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def main():
    with open(RECIPES_JSON, encoding="utf-8") as fh:
        recipes = json.load(fh)
    sections = group_by_section(recipes)

    env = Environment(
        loader=FileSystemLoader(TEMPLATES),
        autoescape=select_autoescape(["html", "j2"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("cookbook.html.j2")
    html = template.render(
        config=CONFIG,
        sections=sections,
        dedication_html=md_to_html(read(os.path.join(CONTENT, "dedication.md"))),
        intro_html=md_to_html(read(os.path.join(CONTENT, "intro.md"))),
        tokens_css=read(os.path.join(STYLES, "tokens.css")),
        print_css=read(os.path.join(STYLES, "print.css")),
    )

    os.makedirs(DIST, exist_ok=True)
    out_path = os.path.join(DIST, "cookbook.pdf")
    # base_url points at the templates dir (trailing slash) so the bundled
    # @font-face url('fonts/...') paths in print.css resolve correctly.
    HTML(string=html, base_url=TEMPLATES + os.sep).write_pdf(out_path)

    print(f"Built {os.path.relpath(out_path, ROOT)}  ({len(recipes)} recipes, "
          f"{len(sections)} sections)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
