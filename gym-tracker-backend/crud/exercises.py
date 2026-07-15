from sqlalchemy.orm import Session
from models.exercise import Exercise
from schemas.exercise import ExerciseCreate

def get_all_exercises(db: Session):
    return db.query(Exercise).all()

def get_exercises_by_muscle_group(db: Session, muscle_group: str):
    return db.query(Exercise).filter(Exercise.muscle_group == muscle_group).all()

def get_exercise_by_id(db: Session, exercise_id: int):
    return db.query(Exercise).filter(Exercise.id == exercise_id).first()

def create_exercise(db: Session, exercise: ExerciseCreate):
    db_exercise = Exercise(**exercise.model_dump())
    db.add(db_exercise)
    db.commit()
    db.refresh(db_exercise)
    return db_exercise

def get_exercises_by_ids(db: Session, exercise_ids: list):
    return db.query(Exercise).filter(Exercise.id.in_(exercise_ids)).all()
