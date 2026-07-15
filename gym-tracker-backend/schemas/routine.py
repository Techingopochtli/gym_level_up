from pydantic import BaseModel
from datetime import datetime
from typing import List

class RoutineCreate(BaseModel):
    name: str
    exercises_ids: List[int]

class RoutineUpdate(BaseModel):
    name: str
    exercises_ids: List[int]

class RoutineResponse(BaseModel):
    id: int
    user_id: int
    name: str
    exercises_ids: List[int]
    created_at: datetime

    class Config:
        from_attributes = True
