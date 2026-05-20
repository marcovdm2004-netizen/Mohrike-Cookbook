# Our Kitchen — a personal cookbook

A personalised cookbook, built from a single source of truth so it can grow
over time. One file of recipes produces **two** things:

- **`dist/cookbook.pdf`** — a printable A5 cookbook (cover, dedication, intro,
  table of contents, section dividers, full recipes, blank pages at the back).
- **`randomizer.html`** — a single self-contained page for the phone, with a
  meal randomizer, browse-by-chapter, search and a per-recipe view.

Both read from the same `recipes.json`, so a recipe added once shows up in
both places after a rebuild.

## Repo layout

```
.
├── recipes.json              # ← the single source of truth (58 recipes)
├── content/
│   ├── dedication.md         # the dedication page (edit this by hand)
│   └── intro.md              # the "how to use this book" page
├── build/
│   ├── build_pdf.py          # recipes.json → dist/cookbook.pdf
│   ├── build_html.py         # recipes.json → randomizer.html
│   ├── fetch_fonts.py        # one-time: downloads the bundled fonts
│   ├── sections.py           # section names, order & book-level settings
│   └── templates/
│       ├── cookbook.html.j2  # the full PDF document
│       ├── recipe_card.html.j2  # one recipe — reused by both outputs
│       ├── randomizer.html.j2   # the randomizer shell + app code
│       ├── fonts/            # bundled .woff2 fonts (committed)
│       └── styles/
│           ├── tokens.css    # colours, type, spacing — shared
│           ├── print.css     # PDF-only (page size, page breaks)
│           └── screen.css    # randomizer-only (mobile-first)
├── randomizer.html           # generated — committed so it can be opened
├── dist/cookbook.pdf         # generated
└── Makefile
```

## Prerequisites

Python 3 with two packages:

```sh
make install        # = pip3 install weasyprint jinja2
```

WeasyPrint also needs its system libraries (Pango, cairo, etc.). On Debian/
Ubuntu: `sudo apt install libpango-1.0-0 libpangoft2-1.0-0`. On macOS:
`brew install pango`.

The three fonts (Playfair Display, Lora, Caveat — all SIL Open Font License)
are committed under `build/templates/fonts/`, so the build works offline. To
refresh them: `make fonts`.

## Building

```sh
make build      # regenerate both outputs
make pdf        # just the PDF
make html       # just the randomizer
make clean      # delete the generated files
```

## Adding a new recipe

1. Open **`recipes.json`** and add an object to the array. Copy an existing
   recipe and edit it — every field below is required:

   ```json
   {
     "id": "kebab-case-unique-id",
     "title": "Recipe Title",
     "section": "dinner",
     "meal_type": ["dinner"],
     "tags": ["high-protein", "quick"],
     "servings": 4,
     "prep_minutes": 15,
     "cook_minutes": 25,
     "summary": "One warm sentence about the dish.",
     "ingredients": [
       { "qty": "500", "unit": "g", "item": "lean beef mince" },
       { "qty": "1", "unit": "", "item": "onion, diced" }
     ],
     "instructions": [
       "First step.",
       "Second step."
     ],
     "nutrition_per_serving": {
       "kcal": 420, "protein_g": 35, "carbs_g": 30,
       "fat_g": 16, "fibre_g": 5, "sugar_g": 7
     },
     "marco_note": "A short, warm note — or null for no note.",
     "image": null
   }
   ```

   - **`section`** must be one of: `sa_classics`, `breakfast`, `lunch`,
     `dinner`, `snacks_smoothies`, `treats_desserts`.
   - **`meal_type`** drives the randomizer's "By meal" filter. Values:
     `breakfast`, `lunch`, `dinner`, `snack`, `dessert` (a recipe can have
     more than one).
   - Use **metric** units. `qty` and `unit` are both strings; `unit` may be
     `""` for whole items.
   - `marco_note` is optional — use `null` if there's no note.
   - `image` is `null` for now. To add a photo later, drop the file in and
     set `"image": "path/to/photo.jpg"`; both outputs will pick it up.

2. Rebuild:

   ```sh
   make build
   ```

That's it — the recipe appears in the PDF (in its section, in the table of
contents) and in the randomizer (browse, search, random).

## Personalising it

- **`[HER NAME]`** appears on the cover, the dedication, and the randomizer.
  Find-and-replace it across `content/dedication.md`, `recipes.json` (some
  Marco notes use it) and `build/sections.py` when you're ready.
- **`[DEDICATION GOES HERE]`** in `content/dedication.md` is the dedication
  letter — write it by hand, then rebuild.
- Book title, subtitle, page size and the number of blank back-pages live in
  `CONFIG` at the top of **`build/sections.py`**. Page size defaults to A5.

## A note on the numbers

Every nutrition value is a careful estimate, not a lab measurement. The
cookbook's intro page says so once, which is the honest thing to do.
