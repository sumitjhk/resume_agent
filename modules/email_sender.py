# modules/email_sender.py
# PURPOSE: Send email with tailored resume attached

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text      import MIMEText
from email.mime.base      import MIMEBase
from email                import encoders


def send_email(filepath, job, candidate_name):
    """
    Send one email per job with the tailored resume attached.
    Email body contains job title, company name, and job URL.
    """

    # ── TEST MODE — simulate failure if env var is set ──
    test_fail_job = int(os.getenv("TEST_FAIL_EMAIL_JOB", "0"))
    if test_fail_job and job["id"] == test_fail_job:
        raise Exception(
            f"[TEST MODE] Simulated email failure for Job {job['id']}"
        )

    print(f"   📧 Sending email...")

    # Validate environment variables exist
    sender    = os.getenv("EMAIL_ADDRESS")
    password  = os.getenv("EMAIL_PASSWORD")
    recipient = os.getenv("RECIPIENT_EMAIL")

    if not sender:
        raise ValueError("EMAIL_ADDRESS is missing from .env file")
    if not password:
        raise ValueError("EMAIL_PASSWORD is missing from .env file")
    if not recipient:
        raise ValueError("RECIPIENT_EMAIL is missing from .env file")

    # Create email container
    msg            = MIMEMultipart()
    msg["From"]    = sender
    msg["To"]      = recipient
    msg["Subject"] = f"Application for {job['title']} at {job['company']}"

    # Write email body with job details
    body = f"""Dear Hiring Team,

Please find attached my resume tailored specifically for the {job['title']} role at {job['company']}.

──────────────────────────────────────
Job Title  : {job['title']}
Company    : {job['company']}
Job URL    : {job['url']}
──────────────────────────────────────

I am excited about this opportunity and confident my skills are a strong match for this role.

Best regards,
{candidate_name}
"""
    msg.attach(MIMEText(body, "plain"))

    # Attach the tailored resume file
    with open(filepath, "rb") as f:
        attachment = MIMEBase("application", "octet-stream")
        attachment.set_payload(f.read())
        encoders.encode_base64(attachment)
        attachment.add_header(
            "Content-Disposition",
            f"attachment; filename={os.path.basename(filepath)}"
        )
        msg.attach(attachment)

    # Connect to Gmail SMTP server and send
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)

    print(f"   ✅ Email sent → {recipient}")