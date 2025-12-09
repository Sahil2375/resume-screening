from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Job, Candidate
from app.embeddings import get_embedding, embedding_to_text
from ..ml.matcher import score_candidate_for_job
import json


router = APIRouter()


@router.post("/jobs")
def create_job(job_in: dict, db: Session = Depends(get_db)):
    job = Job(title=job_in["title"], description=job_in["description"], requirements=job_in.get("requirements"))
    db.add(job)
    db.commit()
    db.refresh(job)
        
    # precompute embedding
    emb = get_embedding(job.title + "\n" + job.description + (job.requirements or ""))
    job.embedding = embedding_to_text(emb)
    db.add(job)
    db.commit()
    return {"id": job.id}



@router.get("/jobs/{job_id}/rank")
def rank_candidates(job_id: int, top: int = 10, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        return {"error": "job not found"}
    candidates = db.query(Candidate).all()
    results = []
    for c in candidates:
        if not c.embedding:
            continue
        score = score_candidate_for_job(c.embedding, job.embedding)
        results.append({"id": c.id, "name": c.name, "score": score})
    results = sorted(results, key=lambda x: x["score"], reverse=True)[:top]
    return {"results": results}