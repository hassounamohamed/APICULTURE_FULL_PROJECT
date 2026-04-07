from datetime import date
from docx import Document

OUTPUT_PATH = r"c:\Users\GIGABYTE\APICULTURE_FULL_PROJECT\frontend\handoff_changes.docx"

doc = Document()

doc.add_heading("Frontend changes handoff", level=1)
doc.add_paragraph(f"Date: {date.today().isoformat()}")

# Overview

doc.add_heading("Overview", level=2)
overview_items = [
    "Fixed routerLink usage in Popular Products by importing RouterLink.",
    "Updated header navigation: desktop Boutique dropdown shows subcategories; mobile offcanvas has a compact Boutique toggle and expandable subcategories.",
    "Adjusted nav underline styling to use ::before to avoid conflicts.",
    "Boutique page now supports subcategory filters and URL query param selection.",
]
for item in overview_items:
    doc.add_paragraph(item, style="List Bullet")

# File details

doc.add_heading("File changes", level=2)

files = [
    {
        "path": "app/src/app/popular-products/popular-products.ts",
        "changes": [
            "Added RouterLink to the component imports so routerLink directives work.",
        ],
        "comment": "Fixes the non-working View All router link in the popular products component.",
    },
    {
        "path": "app/src/app/header/header.html",
        "changes": [
            "Desktop: Boutique dropdown lists categories and nested subcategories with query params.",
            "Mobile offcanvas: Boutique is a single button that opens the category list.",
            "Mobile subcategories are shown under each category; Equipement apicultrice has an expand/collapse control.",
        ],
        "comment": "Keeps subcategories in Boutique context only, while still allowing quick navigation.",
    },
    {
        "path": "app/src/app/header/header.scss",
        "changes": [
            "Nav underline uses ::before for consistent active/hover styling.",
            "Desktop Boutique dropdown shows subcategories in a right-side panel.",
            "Mobile menu styling tightened (compact grid, bold Boutique label, subcategory expand/collapse).",
        ],
        "comment": "Improves clarity of active link styling and mobile usability.",
    },
    {
        "path": "app/src/app/header/header.ts",
        "changes": [
            "Loads categories and subcategories together and maps them per category.",
            "Adds normalization helpers to target Equipement apicultrice category.",
            "Adds mobile Boutique open behavior and per-category expand/collapse state.",
        ],
        "comment": "Supports subcategory navigation and mobile menu interactions.",
    },
    {
        "path": "app/src/app/pages/boutique/boutique.html",
        "changes": [
            "Category filters remain top-level; subcategory filters appear when a category is selected.",
            "Selected state styles applied to category/subcategory buttons.",
        ],
        "comment": "Shows subcategories next to categories and improves filtering UX.",
    },
    {
        "path": "app/src/app/pages/boutique/boutique.ts",
        "changes": [
            "Reads category and subcategoryId from URL query params.",
            "Loads subcategories and maps them onto categories.",
            "Filters products by selected subcategory when set.",
        ],
        "comment": "Enables deep-linking from the header to a specific subcategory.",
    },
]

for f in files:
    doc.add_paragraph(f["path"], style="List Bullet")
    for change in f["changes"]:
        doc.add_paragraph(change, style="List Bullet 2")
    doc.add_paragraph(f"Comment: {f['comment']}")

# Notes

doc.add_heading("Notes", level=2)
notes = [
    "Mobile Boutique menu opens via the button; it resets when the offcanvas closes.",
    "Subcategories are linked with query params: category + subcategoryId.",
]
for note in notes:
    doc.add_paragraph(note, style="List Bullet")


doc.save(OUTPUT_PATH)
print(f"Wrote {OUTPUT_PATH}")
