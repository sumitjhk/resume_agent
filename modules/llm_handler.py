# modules/llm_handler.py
# PURPOSE: Send resume and job description to Gemini AI and get tailored resume

import os
from google import genai


def tailor_resume(resume_text, job):
    """
    Send resume text and job details to Gemini AI.
    Returns tailored resume as plain text.
    """

    # ── TEST MODE — simulate failure if env var is set ──
    test_fail_job = int(os.getenv("TEST_FAIL_LLM_JOB", "0"))
    if test_fail_job and job["id"] == test_fail_job:
        raise Exception(
            f"[TEST MODE] Simulated Gemini failure for Job {job['id']}"
        )

    print(f"   🤖 Sending to Gemini AI...")

    # Read prompt template from prompt.txt
    with open("prompt.txt", "r") as f:
        prompt_template = f.read()

    # Fill in the prompt with actual resume and job data
    prompt = prompt_template.format(
        resume_text     = resume_text,
        job_title       = job["title"],
        company_name    = job["company"],
        job_description = job["description"],
        requirements    = "\n".join(job["requirements"]),
        nice_to_have    = "\n".join(job["nice_to_have"])
    )

    # Connect to Gemini using API key from .env
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # Send prompt to Gemini and get response
    response = client.models.generate_content(
        model    = os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents = prompt
    )

    print(f"   ✅ Resume tailored successfully!")
    return response.text