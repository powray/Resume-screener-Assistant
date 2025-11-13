from PyPDF2 import PdfReader
from docx import Document
def extract_text_from_pdf(path):
    try:
        reader = PdfReader(path)
        return "\n".join([p.extract_text() or "" for p in reader.pages])
    except:
        with open(path, "rb") as f:
            return f.read().decode("utf-8", errors="ignore")

def extract_text_from_docx(path):
    try:
        doc = Document(path)
        return "\n".join([p.text for p in doc.paragraphs])
    except:
        with open(path, "rb") as f:
            return f.read().decode("utf-8", errors="ignore")
