from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from crud import exercises as crud_exercises
from schemas.exercise import ExerciseCreate, ExerciseResponse
from database import get_db
from security import get_current_user

router = APIRouter(prefix="/exercises", tags=["exercises"])

@router.get("", response_model=list[ExerciseResponse])
def get_exercises(
    muscle_group: str = Query(None),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if muscle_group:
        return crud_exercises.get_exercises_by_muscle_group(db, muscle_group)
    return crud_exercises.get_all_exercises(db)

@router.get("/{exercise_id}", response_model=ExerciseResponse)
def get_exercise(
    exercise_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    exercise = crud_exercises.get_exercise_by_id(db, exercise_id)
    if not exercise:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return exercise

@router.post("", response_model=ExerciseResponse)
def create_exercise(
    exercise: ExerciseCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return crud_exercises.create_exercise(db, exercise)
