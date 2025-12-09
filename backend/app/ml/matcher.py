# simple cosine similarity matcher
import numpy as np
from app.embeddings import text_to_embedding


def cosine(a, b):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0.0
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def score_candidate_for_job(candidate_embedding_text: str, job_embedding_text: str) -> float:
    a = text_to_embedding(candidate_embedding_text)
    b = text_to_embedding(job_embedding_text)
    return cosine(a, b)