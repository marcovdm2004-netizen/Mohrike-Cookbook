#!/usr/bin/env python3
"""Bake recipes.json into the single-file interactive randomizer.

    python3 build/build_html.py

Renders each recipe with the shared recipe_card.html.j2 template, then injects
the recipe data + pre-rendered cards + CSS into randomizer.html.j2. Output:
randomizer.html at the repo root — a single self-contained file that works
offline (open it straight from the filesystem on a phone).
"""
import json
import os
import sys

from jinja2 import Environment, FileSystemLoader, select_autoescape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sections import CONFIG, SECTIONS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(ROOT, "build", "templates")
STYLES = os.path.join(TEMPLATES, "styles")
RECIPES_JSON = os.path.join(ROOT, "recipes.json")
OUT = os.path.join(ROOT, "randomizer.html")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def js_json(obj):
    """JSON safe to embed inside a <script> tag (no stray </script> or tags)."""
    text = json.dumps(obj, ensure_ascii=False)
    return text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def main():
    with open(RECIPES_JSON, encoding="utf-8") as fh:
        recipes = json.load(fh)

    env = Environment(
        loader=FileSystemLoader(TEMPLATES),
        autoescape=select_autoescape(["html", "j2"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    card_template = env.get_template("recipe_card.html.j2")
    cards = {r["id"]: card_template.render(r=r) for r in recipes}

    shell = env.get_template("randomizer.html.j2")
    html = shell.render(
        config=CONFIG,
        recipes_json=js_json(recipes),
        cards_json=js_json(cards),
        sections_json=js_json(SECTIONS),
        config_json=js_json(CONFIG),
        tokens_css=read(os.path.join(STYLES, "tokens.css")),
        screen_css=read(os.path.join(STYLES, "screen.css")),
    )

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)

    print(f"Built {os.path.relpath(OUT, ROOT)}  ({len(recipes)} recipes, "
          f"{len(html) // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
