# modules/resume_builder.py
# PURPOSE: Save tailored resume text as a formatted .docx file

import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


def save_resume(tailored_text, candidate_name, job_title):
    """
    Save tailored resume text as a .docx Word document.
    Returns the filepath of the saved file.
    """
    print(f"   💾 Saving resume...")

    # Create output folder if it does not exist
    os.makedirs("output", exist_ok=True)

    # Build descriptive filename
    name     = candidate_name.lower().replace(" ", "_")
    role     = (
        job_title.lower()
                 .replace(" ", "_")
                 .replace("/", "_")
                 .replace("-", "_")
    )
    filename = f"resume_{name}_{role}.docx"
    filepath = os.path.join("output", filename)

    # Create new Word document
    doc = Document()

    lines = tailored_text.split("\n")

    for i, line in enumerate(lines):
        line = line.strip()

        # Skip empty lines
        if not line:
            doc.add_paragraph("")
            continue

        # First non empty line = candidate name (centered, large, bold)
        if i == 0:
            para = doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run(line)
            run.bold = True
            run.font.size = Pt(16)

        # ALL CAPS lines = section headings (bold, blue)
        elif line.isupper():
            para = doc.add_paragraph()
            run  = para.add_run(line)
            run.bold = True
            run.font.size = Pt(12)
            run.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)

        # Lines starting with - or • = bullet points
        elif line.startswith("-") or line.startswith("•"):
            doc.add_paragraph(
                line.lstrip("-• ").strip(),
                style="List Bullet"
            )

        # Everything else = normal paragraph
        else:
            doc.add_paragraph(line)

    # Save the document
    doc.save(filepath)
    print(f"   ✅ Saved → {filepath}")

    return filepath