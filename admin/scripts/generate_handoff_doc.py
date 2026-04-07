from pathlib import Path
from docx import Document

BASE_DIR = Path(r"c:\Users\GIGABYTE\APICULTURE_FULL_PROJECT\admin")
INPUT_MD = BASE_DIR / "handoff_changes_admin.md"
OUTPUT_DOCX = BASE_DIR / "handoff_changes_admin_v2.docx"


def add_markdown_to_doc(doc: Document, markdown_text: str) -> None:
    for raw_line in markdown_text.splitlines():
        line = raw_line.rstrip()
        if not line:
            doc.add_paragraph("")
            continue

        if line.startswith("### "):
            doc.add_heading(line[4:], level=3)
            continue

        if line.startswith("## "):
            doc.add_heading(line[3:], level=2)
            continue

        if line.startswith("# "):
            doc.add_heading(line[2:], level=1)
            continue

        if line.startswith("- "):
            doc.add_paragraph(line[2:], style="List Bullet")
            continue

        doc.add_paragraph(line)


def main() -> None:
    if not INPUT_MD.exists():
        raise FileNotFoundError(f"Missing input file: {INPUT_MD}")

    markdown_text = INPUT_MD.read_text(encoding="utf-8")
    doc = Document()
    add_markdown_to_doc(doc, markdown_text)
    doc.save(OUTPUT_DOCX)
    print(f"Wrote {OUTPUT_DOCX}")


if __name__ == "__main__":
    main()
