from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Candidate
from app.parse_resume import extract_text_from_pdf, parse_resume_text
from app.embeddings import get_embedding, embedding_to_text
import json


router = APIRouter()


@router.post("/upload_resume")
async def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    text = extract_text_from_pdf(content)
    parsed = parse_resume_text(text)
    emb = get_embedding(text)
    candidate = Candidate(
        name=(parsed["names"][0] if parsed["names"] else None),
        email=(parsed["emails"][0] if parsed["emails"] else None),
        resume_text=text,
        parsed_json=json.dumps(parsed),
        embedding=embedding_to_text(emb)
    )
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    return {"id": candidate.id, "name": candidate.name}