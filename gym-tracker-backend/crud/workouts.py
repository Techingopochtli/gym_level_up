from sqlalchemy.orm import Session
from models.workout import Workout
from schemas.workout import WorkoutCreate, WorkoutUpdate

def create_workout(db: Session, workout: WorkoutCreate, user_id: int):
    db_workout = Workout(
        user_id=user_id,
        routine_id=workout.routine_id,
        exercises_data=[]
    )
    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db_workout

def get_workout_by_id(db: Session, workout_id: int):
    return db.query(Workout).filter(Workout.id == workout_id).first()

def get_user_workouts(db: Session, user_id: int, limit: int = 20):
    return db.query(Workout).filter(Workout.user_id == user_id).order_by(Workout.date.desc()).limit(limit).all()

def update_workout(db: Session, workout_id: int, workout: WorkoutUpdate):
    db_workout = db.query(Workout).filter(Workout.id == workout_id).first()
    if db_workout:
        for key, value in workout.model_dump().items():
            setattr(db_workout, key, value)
        db.commit()
        db.refresh(db_workout)
    return db_workout

def delete_workout(db: Session, workout_id: int):
    db_workout = db.query(Workout).filter(Workout.id == workout_id).first()
    if db_workout:
        db.delete(db_workout)
        db.commit()
    return db_workout
