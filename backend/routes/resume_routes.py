from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from fastapi.responses import JSONResponse
from ..utils.db import resumes, results
from ..models.embeddings import get_model, embed_texts
from ..models.similarity import compute_cosine_similarity
from ..utils.pdf_parser import extract_text_from_pdf, extract_text_from_docx
from ..utils.preprocess import clean_text
from ..models.llm_assistant import generate_summary_for_candidate
from ..utils.keyword_extraction import extract_keywords
from ..utils.ner_utils import extract_entities
from ..models.fake_detector import load_model_and_predict
from fastapi.security import HTTPBearer
import shutil, os
import datetime

router = APIRouter()
security = HTTPBearer()
MODEL = get_model()

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...), jd_text: str = Form(...), token: str = Depends(security)):
    # save file
    upload_dir = os.getenv("UPLOAD_PATH", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, file.filename)
    with open(file_path, "wb") as buf:
        shutil.copyfileobj(file.file, buf)

    # parse
    if file.filename.lower().endswith(".pdf"):
        resume_text = extract_text_from_pdf(file_path)
    elif file.filename.lower().endswith(".docx"):
        resume_text = extract_text_from_docx(file_path)
    else:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            resume_text = f.read()

    resume_text = clean_text(resume_text)
    jd_clean = clean_text(jd_text)

    embeddings = embed_texts([resume_text, jd_clean], MODEL)
    score = compute_cosine_similarity(embeddings[0], embeddings[1])

    keywords = extract_keywords(resume_text)
    entities = extract_entities(resume_text)

    fake_score, is_fake = load_model_and_predict(resume_text)

    summary = generate_summary_for_candidate(resume_text, jd_clean, float(score)) 

    # persist
    res_doc = {
        "filename": file.filename,
        "uploaded_at": datetime.datetime.utcnow(),
        "text": resume_text,
        "score": float(score),
        "keywords": keywords,
        "entities": entities,
        "fake": {"score": float(fake_score), "is_fake": bool(is_fake)},
        "summary": summary
    }
    inserted = resumes.insert_one(res_doc)
    results.insert_one({"resume_id": inserted.inserted_id, "score": float(score), "created": datetime.datetime.utcnow()})

    return JSONResponse({"resume_id": str(inserted.inserted_id), "score": float(score), "summary": summary})

# Add list endpoint
from fastapi import Depends
from fastapi.security import HTTPBearer
security = HTTPBearer()

@router.get('/list')
def list_resumes(token: str = Depends(security)):
    docs = list(resumes.find({}, {'text':0}))
    for d in docs:
        d['_id'] = str(d['_id'])
    return docs
