from fastapi import FastAPI
from .database import engine, Base
from .routes import parse, jobs


Base.metadata.create_all(bind=engine)


app = FastAPI(title="Resume Screening API")
app.include_router(parse.router, prefix="/api")
app.include_router(jobs.router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}