"""Shared cookbook configuration.

Both build scripts (build_pdf.py and build_html.py) import from here so the
section names, ordering and book-level settings stay in one place.
"""

# Book-level settings — tweak these freely.
CONFIG = {
    "book_title": "Our Kitchen",
    "book_subtitle": "a cookbook for [HER NAME]",
    "author_line": "recipes & notes from Marco",
    "page_size": "148mm 210mm",   # A5. Try "152mm 229mm" for US Digest, etc.
    "blank_recipe_pages": 5,      # ruled "add your own recipe" pages at the back
    "quick_minutes": 15,          # prep+cook at or under this counts as "quick"
}

# Section order, display names and the short blurb shown on each divider page.
# The "key" must match the `section` field in recipes.json.
SECTIONS = [
    {
        "key": "sa_classics",
        "name": "South African Classics",
        "blurb": "The flavours of home, made a little lighter — bobotie, "
                 "bunny chow and the curries that taste like a Sunday.",
    },
    {
        "key": "breakfast",
        "name": "Breakfast & Brunch",
        "blurb": "Slow mornings and fast ones. Protein to start the day "
                 "the way you like it.",
    },
    {
        "key": "lunch",
        "name": "Lunch",
        "blurb": "Bowls, salads and sandwiches that travel well and keep "
                 "the afternoon honest.",
    },
    {
        "key": "dinner",
        "name": "Dinner",
        "blurb": "The proper meals — the ones worth setting the table for.",
    },
    {
        "key": "snacks_smoothies",
        "name": "Snacks & Smoothies",
        "blurb": "Small things for between the big things. Post-gym, "
                 "mid-afternoon, whenever.",
    },
    {
        "key": "treats_desserts",
        "name": "Treats & Desserts",
        "blurb": "Pudding, lightened — because a sweet tooth deserves "
                 "good company too.",
    },
]


def group_by_section(recipes):
    """Return SECTIONS with a `recipes` list attached, in section order."""
    grouped = []
    for section in SECTIONS:
        section_recipes = [r for r in recipes if r.get("section") == section["key"]]
        grouped.append({**section, "recipes": section_recipes})
    return grouped
