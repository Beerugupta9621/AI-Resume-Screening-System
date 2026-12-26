import os
from flask import Flask, render_template, request, flash
from werkzeug.utils import secure_filename
from resume_parser import extract_text
from matcher import score_resume

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-in-production")
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    job_description = ""
    if request.method == "POST":
        job_description = request.form.get("job_description", "").strip()
        uploaded = request.files.getlist("resumes")
        if len(job_description) < 30:
            flash("Please enter a more detailed job description (at least 30 characters).", "error")
        elif not uploaded or not any(f.filename for f in uploaded):
            flash("Please upload at least one resume.", "error")
        else:
            for file in uploaded:
                if not file.filename:
                    continue
                if not allowed_file(file.filename):
                    flash(f"Skipped unsupported file: {file.filename}", "error")
                    continue
                filename = secure_filename(file.filename)
                path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                file.save(path)
                try:
                    text = extract_text(path)
                    if not text.strip():
                        raise ValueError("No readable text found")
                    result = score_resume(filename, text, job_description)
                    results.append(result)
                except Exception as exc:
                    flash(f"Could not process {filename}: {exc}", "error")
                finally:
                    if os.path.exists(path):
                        os.remove(path)
            results.sort(key=lambda item: item["score"], reverse=True)
    return render_template("index.html", results=results, job_description=job_description)

@app.errorhandler(413)
def too_large(_):
    flash("A file is too large. Maximum upload size is 10 MB per request.", "error")
    return render_template("index.html", results=[], job_description=""), 413

if __name__ == "__main__":
    app.run(debug=True)
