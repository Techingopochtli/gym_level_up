from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ExerciseCreate(BaseModel):
    name: str
    muscle_group: str
    description: Optional[str] = None
    default_sets: int = 3
    default_reps: int = 10

class ExerciseResponse(BaseModel):
    id: int
    name: str
    muscle_group: str
    description: Optional[str]
    default_sets: int
    default_reps: int
    created_at: datetime

    class Config:
        from_attributes = True
