# main.py
# PURPOSE: Main entry point — runs the full pipeline for all 5 jobs

import os
import logging
from dotenv import load_dotenv

from modules.file_parser    import load_jobs, read_resume
from modules.llm_handler    import tailor_resume
from modules.resume_builder import save_resume
from modules.email_sender   import send_email

# ─────────────────────────────────────────
# LOAD ENVIRONMENT VARIABLES
# ─────────────────────────────────────────
load_dotenv()
CANDIDATE_NAME = os.getenv("CANDIDATE_NAME", "Candidate")

# ─────────────────────────────────────────
# SETUP LOGGING
# ─────────────────────────────────────────
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename = "logs/error_log.txt",
    level    = logging.ERROR,
    format   = "%(asctime)s — %(levelname)s — %(message)s"
)

# ─────────────────────────────────────────
# MAIN PIPELINE
# ─────────────────────────────────────────
def main():
    print("=" * 50)
    print("🚀 AI Resume Tailoring Agent Starting...")
    print("=" * 50)

    # Step 1 — Load all jobs from Excel + JSON
    jobs = load_jobs()

    # Step 2 — Read base resume
    resume_text = read_resume("./resume/candidate_resume.docx")

    # Track results
    success = 0
    failed  = 0

    # Process each job through the pipeline
    for i, job in enumerate(jobs, 1):

        print(f"\n{'─' * 50}")
        print(f"🎯 Processing Job {i}/{len(jobs)}")
        print(f"   Title   : {job['title']}")
        print(f"   Company : {job['company']}")
        print(f"{'─' * 50}")

        # Step 3 — Tailor resume using Gemini AI
        try:
            tailored_text = tailor_resume(resume_text, job)
        except Exception as e:
            print(f"   ❌ Gemini failed — skipping this job")
            logging.error(f"LLM failed for '{job['title']}': {e}")
            failed += 1
            continue

        # Step 4 — Save tailored resume as .docx
        try:
            filepath = save_resume(
                tailored_text,
                CANDIDATE_NAME,
                job["title"]
            )
        except Exception as e:
            print(f"   ❌ Saving failed — skipping email")
            logging.error(f"Save failed for '{job['title']}': {e}")
            failed += 1
            continue

        # Step 5 — Send email with resume attached
        try:
            send_email(filepath, job, CANDIDATE_NAME)
            success += 1
        except Exception as e:
            print(f"   ❌ Email failed — resume saved but not sent")
            logging.error(f"Email failed for '{job['title']}': {e}")
            failed += 1

    # ─────────────────────────────────────────
    # FINAL SUMMARY
    # ─────────────────────────────────────────
    print(f"\n{'=' * 50}")
    print(f"✅ ALL DONE!")
    print(f"   ✅ Successful : {success} jobs")
    print(f"   ❌ Failed     : {failed} jobs")
    print(f"   📁 Resumes   → output/ folder")
    print(f"   📧 Emails    → {os.getenv('RECIPIENT_EMAIL')}")
    if failed > 0:
        print(f"   📋 Errors    → logs/error_log.txt")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()