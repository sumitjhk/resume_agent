# 🤖 AI Resume Tailoring Agent

An intelligent Python automation agent that reads a candidate's resume, tailors it for 5 different job descriptions using Google Gemini AI, saves each version as a Word document, and emails them automatically.

> **LLM Used:** Google Gemini (`gemini-2.5-flash`) — Free tier via Google AI Studio

---

## 📌 What This Project Does

```
One Resume + 5 Job Descriptions
            │
            ▼
    Google Gemini AI
    tailors resume for
      each specific job
            │
            ▼
5 Unique Resumes saved
  as .docx files
            │
            ▼
5 Emails sent automatically
  one per job with resume attached
```

---

## 📁 Project Structure

```
option2_resume_agent/
│
├── main.py                       # Entry point — runs the full pipeline
├── prompt.txt                    # LLM prompt template for resume tailoring
├── .env                          # Secret keys — never share or upload this!
├── .gitignore                    # Prevents secrets from going to GitHub
├── requirements.txt              # All Python libraries needed
├── README.md                     # This file
│
├── candidate_resume.docx         # Base resume (input)
├── option2_job_links.xlsx        # Excel file with job IDs and URLs (input)
├── option2_jobs.json             # JSON file with job descriptions (input)
│
├── modules/                      # Pipeline modules — each does one job
│   ├── __init__.py               # Makes modules a Python package
│   ├── file_parser.py            # Reads Excel, JSON, and Resume files
│   ├── llm_handler.py            # Sends resume + job to Gemini AI
│   ├── resume_builder.py         # Saves tailored resume as .docx
│   └── email_sender.py           # Sends email with resume attached
│
├── output/                       # Tailored resumes saved here (auto created)
│   ├── resume_sumit_saurabh_backend_software_engineer.docx
│   ├── resume_sumit_saurabh_frontend_engineer.docx
│   ├── resume_sumit_saurabh_machine_learning_engineer.docx
│   ├── resume_sumit_saurabh_devops_platform_engineer.docx
│   └── resume_sumit_saurabh_full_stack_engineer.docx
│
└── logs/                         # Error logs saved here (auto created)
    └── error_log.txt
```

---

## ⚙️ Setup Instructions

### Step 1 — Clone the Repository

```bash
git clone <your-repo-url>
cd option2_resume_agent
```

### Step 2 — Check Python Version

Make sure Python 3.9 or above is installed:

```bash
python --version
```

### Step 3 — Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4 — Create the `.env` File

Create a file named `.env` in the root of the project folder:

```env
# Google Gemini API Key
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash

# Gmail Credentials (sender)
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_PASSWORD=your_16_digit_app_password

# Recipient Email
RECIPIENT_EMAIL=recipient@gmail.com

# Candidate Name (used in resume filenames)
CANDIDATE_NAME=Sumit Saurabh
```

> ⚠️ Never share your `.env` file or upload it to GitHub.

### Step 5 — Add Your Resume

Place your resume file in the project root and name it:

```
candidate_resume.docx
```

### Step 6 — Run the Program

```bash
python main.py
```

---

## 🔑 How to Get API Keys

### Gemini API Key (Free)

```
1. Go to https://aistudio.google.com
2. Sign in with your Google account
3. Click "Get API Key"
4. Click "Create API Key"
5. Copy the key and paste in .env next to GEMINI_API_KEY=
```

### Gmail App Password

```
1. Go to https://myaccount.google.com
2. Click Security
3. Enable 2-Step Verification
4. Search "App Passwords"
5. Type app name → "Resume Agent" → Click Generate
6. Copy the 16-digit password
7. Paste in .env next to EMAIL_PASSWORD= (no spaces!)
```

---

## 📦 Requirements

```
python-docx
pandas
openpyxl
google-genai
python-dotenv
```

---

## 📂 Input Files

| File | Description |
|------|-------------|
| `candidate_resume.docx` | The base resume of the candidate |
| `option2_job_links.xlsx` | Excel with columns: `#`, `Job Title`, `Company`, `URL` |
| `option2_jobs.json` | JSON with fields: `id`, `title`, `company`, `description`, `requirements`, `nice_to_have` |

### How Files Are Joined

```
Excel:  # = 1  →  URL = careers.nexussystems.io/backend
JSON:  id = 1  →  title, company, description, requirements

Result: one complete job record with all fields combined
```

---

## 🔄 How the Pipeline Works

```
file_parser.py     →  reads all input files
      │
      ▼
llm_handler.py     →  sends resume + job to Gemini AI
      │
      ▼
resume_builder.py  →  saves tailored resume as .docx
      │
      ▼
email_sender.py    →  sends email with resume attached
```

Each module does ONE job and passes results to the next.

---

## 🧠 How AI Tailoring Works

Each of the 5 resumes is meaningfully different:

| Role | What Gets Highlighted |
|------|----------------------|
| Backend Engineer | Python, APIs, PostgreSQL, Docker |
| Frontend Engineer | React, JavaScript, CSS, Redux |
| ML Engineer | PyTorch, TensorFlow, pipelines |
| DevOps Engineer | AWS, Kubernetes, Terraform |
| Full Stack Engineer | End to end development skills |

---

## 📧 Email Format

```
Subject: Application for Backend Software Engineer at Nexus Systems

Body:
  Dear Hiring Team,
  Please find attached my resume for the Backend Software Engineer role.

  Job Title  : Backend Software Engineer
  Company    : Nexus Systems
  Job URL    : careers.nexussystems.io/backend

  Best regards,
  Sumit Saurabh

Attachment: resume_sumit_saurabh_backend_software_engineer.docx
```

---

## 🛡️ Error Handling

Every step is wrapped in try/except. If one job fails, the program logs the error and continues with the next job:

```
Job 1 → ✅ Success
Job 2 → ❌ Gemini fails → logged → continues
Job 3 → ✅ Success
Job 4 → ❌ Email fails  → logged → continues
Job 5 → ✅ Success
```

All errors saved to `logs/error_log.txt` with timestamps.

---

## 💻 Expected Console Output

```
==================================================
🚀 AI Resume Tailoring Agent Starting...
==================================================
📂 Loading job data...
   ✅ Excel loaded — 5 jobs found
   ✅ JSON loaded  — 5 jobs found
   ✅ Files joined — 5 combined records
📄 Reading base resume...
   ✅ Resume loaded — 3842 characters
──────────────────────────────────────────────────
🎯 Processing Job 1/5
   Title   : Backend Software Engineer
   Company : Nexus Systems
──────────────────────────────────────────────────
   🤖 Sending to Gemini AI...
   ✅ Resume tailored successfully!
   💾 Saved → output/resume_sumit_saurabh_backend_software_engineer.docx
   📧 Email sent → sumit.jhk@gmail.com
==================================================
✅ ALL DONE!
   ✅ Successful : 5 jobs
   ❌ Failed     : 0 jobs
==================================================
```

---

## 🔒 Security Notes

- Never commit `.env` to version control
- Use Gmail App Passwords, not your main password
- API keys are always read from `.env`, never hardcoded

---

## 🙋 Author

- **Name:** Sumit Saurabh
- **Email:** sumit.jhk@gmail.com

---

## 📌 Notes for Evaluators

- **LLM Used:** Google Gemini (`gemini-2.5-flash`) via Google AI Studio free tier
- **Architecture:** Clean pipeline with 4 separate modules — file parsing, LLM calls, document generation, email delivery
- **Error Handling:** Every step wrapped in try/except — program never crashes, logs all errors and continues
- **Resume Differentiation:** Each of the 5 resumes is meaningfully different based on each job's specific requirements
- **Input Files Included:** All input files included so anyone cloning the repo can run the code immediately