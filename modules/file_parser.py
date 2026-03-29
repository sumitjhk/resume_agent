# modules/file_parser.py
# PURPOSE: Read and parse Excel, JSON, and Resume files

import json
import pandas as pd
from docx import Document


def load_jobs():
    """
    Read Excel and JSON files and join them into one list of job records.
    Joins on '#' column in Excel and 'id' field in JSON.
    """
    print("\n📂 Loading job data...")

    # Read Excel file
    excel_df = pd.read_excel("option2_job_links.xlsx")
    print(f"   ✅ Excel loaded — {len(excel_df)} jobs found")

    # Read JSON file
    with open("option2_jobs.json", "r") as f:
        json_data = json.load(f)

    jobs_df = pd.DataFrame(json_data["jobs"])
    print(f"   ✅ JSON loaded  — {len(jobs_df)} jobs found")

    # Join Excel and JSON using # and id columns
    merged = pd.merge(
        excel_df,
        jobs_df,
        left_on="#",
        right_on="id"
    )
    print(f"   ✅ Files joined — {len(merged)} combined records")

    # Convert merged dataframe to list of dictionaries
    jobs = []
    for _, row in merged.iterrows():
        job = {
            "id"          : int(row["id"]),
            "title"       : row["title"],
            "company"     : row["company"],
            "url"         : row["URL"],
            "description" : row["description"],
            "requirements": row["requirements"],
            "nice_to_have": row["nice_to_have"],
        }
        jobs.append(job)
        print(f"   → Job {job['id']}: {job['title']} at {job['company']}")

    return jobs


def read_resume(path="candidate_resume.docx"):
    """
    Read base resume from a .docx file.
    Returns the resume content as a plain text string.
    """
    print("\n📄 Reading base resume...")

    doc = Document(path)

    # Extract all non-empty paragraphs
    full_text = []
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            full_text.append(paragraph.text)

    resume_text = "\n".join(full_text)
    print(f"   ✅ Resume loaded — {len(resume_text)} characters")

    return resume_text