from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime



class JobCreate(BaseModel):
    title: str
    description: str
    requirements: Optional[str] = None


class JobOut(JobCreate):
    id: int
    created_at: datetime
class Config:
    orm_mode = True


class CandidateCreate(BaseModel):
    name: Optional[str]
    email: Optional[str]


class CandidateOut(BaseModel):
    id: int
    name: Optional[str]
    email: Optional[str]
    score: float
class Config:
    orm_mode = True