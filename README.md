# AI Resume Screener

A Python + Flask application that compares uploaded resumes against a job description. It supports PDF, DOCX and TXT files and displays an explainable screening score, text similarity, matched skills and skills not detected.

## Features
- Upload multiple resumes in one submission.
- Extract text from PDF, DOCX and TXT.
- TF-IDF cosine similarity against a job description.
- Transparent keyword-based skill coverage.
- Ranked results with matched/missing skill signals.
- Temporary upload handling (uploaded files are removed after processing).

## Tech stack
Python, Flask, scikit-learn, TF-IDF, cosine similarity, pypdf, python-docx, HTML and CSS.

## Run locally
Python 3.10+ is recommended.

### Windows PowerShell
```powershell
cd AI-Resume-Screener
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## How scoring works
- 70%: TF-IDF cosine similarity between the job description and resume text.
- 30%: proportion of recognized job-description skill keywords detected in the resume.
- The combined value is a heuristic relevance score from 0 to 100. It is not a probability, objective measure of candidate quality, or hiring recommendation.

## Important responsible-use note
This is a decision-support demo, not an automated hiring system. Do not automatically reject or select people using the score. Similarity can miss synonyms, context, transferable skills and formatting details. Review original documents, verify claims, provide accommodations, and evaluate candidates consistently. Avoid using protected or sensitive personal attributes.

## Supported formats and limitations
- PDF: text-based PDFs; scanned image PDFs need OCR, which is not included.
- DOCX: paragraph text.
- TXT: UTF-8 text.
- Maximum request size: 10 MB.

## Project structure
```text
AI-Resume-Screener/
├── app.py
├── matcher.py
├── resume_parser.py
├── requirements.txt
├── templates/index.html
├── static/style.css
├── uploads/.gitkeep
├── .gitignore
├── README.md
└── setup_10_commits.ps1
```

## GitHub: create 10 commits, then push them together
1. Create an empty GitHub repository named `AI-Resume-Screener` (do not initialize it with a README).
2. Open PowerShell in this project folder.
3. Run `.\setup_10_commits.ps1`.
4. Paste your GitHub repository URL when prompted.

The script creates ten separate, meaningful commits locally and then sends all ten commits in one `git push` operation. It does not push ten times.

## Suggested portfolio description
Built a Flask-based AI resume screening tool that parses PDF/DOCX/TXT resumes and ranks them against job descriptions using TF-IDF similarity and skill coverage. Added explainable matched/missing skill signals and temporary file handling to support human review.
