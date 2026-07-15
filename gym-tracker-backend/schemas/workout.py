from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional, Dict, Any

class SetData(BaseModel):
    reps: int
    weight: float
    completed: bool = False

class ExerciseData(BaseModel):
    exercise_id: int
    exercise_name: str
    sets: List[SetData]

class WorkoutCreate(BaseModel):
    routine_id: int

class WorkoutUpdate(BaseModel):
    exercises_data: List[ExerciseData]
    completed_at: Optional[datetime] = None

class WorkoutResponse(BaseModel):
    id: int
    user_id: int
    routine_id: int
    date: datetime
    exercises_data: List[Dict[str, Any]]
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True
