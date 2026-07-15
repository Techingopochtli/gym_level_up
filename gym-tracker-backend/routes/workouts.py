from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from crud import workouts as crud_workouts
from schemas.workout import WorkoutCreate, WorkoutUpdate, WorkoutResponse
from database import get_db
from security import get_current_user

router = APIRouter(prefix="/workouts", tags=["workouts"])

@router.post("", response_model=WorkoutResponse)
def create_workout(
    workout: WorkoutCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return crud_workouts.create_workout(db, workout, current_user.id)

@router.get("/{workout_id}", response_model=WorkoutResponse)
def get_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    workout = crud_workouts.get_workout_by_id(db, workout_id)
    if not workout:
        raise HTTPException(status_code=404, detail="Workout not found")
    if workout.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return workout

@router.get("/history/all", response_model=list[WorkoutResponse])
def get_workout_history(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return crud_workouts.get_user_workouts(db, current_user.id)

@router.put("/{workout_id}", response_model=WorkoutResponse)
def update_workout(
    workout_id: int,
    workout: WorkoutUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_workout = crud_workouts.get_workout_by_id(db, workout_id)
    if not db_workout:
        raise HTTPException(status_code=404, detail="Workout not found")
    if db_workout.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return crud_workouts.update_workout(db, workout_id, workout)

@router.delete("/{workout_id}")
def delete_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_workout = crud_workouts.get_workout_by_id(db, workout_id)
    if not db_workout:
        raise HTTPException(status_code=404, detail="Workout not found")
    if db_workout.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    crud_workouts.delete_workout(db, workout_id)
    return {"detail": "Workout deleted"}
