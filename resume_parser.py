from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_text(file_path: str) -> str:
    """Extract selectable text from PDF, DOCX, or plain text resumes."""
    path = Path(file_path)
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if suffix == ".docx":
        doc = Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs)
    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")
    raise ValueError("Supported formats are PDF, DOCX and TXT.")
