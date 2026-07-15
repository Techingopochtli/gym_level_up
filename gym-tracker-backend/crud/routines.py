from sqlalchemy.orm import Session
from models.routine import Routine
from schemas.routine import RoutineCreate, RoutineUpdate

def create_routine(db: Session, routine: RoutineCreate, user_id: int):
    db_routine = Routine(**routine.model_dump(), user_id=user_id)
    db.add(db_routine)
    db.commit()
    db.refresh(db_routine)
    return db_routine

def get_user_routines(db: Session, user_id: int):
    return db.query(Routine).filter(Routine.user_id == user_id).all()

def get_routine_by_id(db: Session, routine_id: int):
    return db.query(Routine).filter(Routine.id == routine_id).first()

def update_routine(db: Session, routine_id: int, routine: RoutineUpdate):
    db_routine = db.query(Routine).filter(Routine.id == routine_id).first()
    if db_routine:
        for key, value in routine.model_dump().items():
            setattr(db_routine, key, value)
        db.commit()
        db.refresh(db_routine)
    return db_routine

def delete_routine(db: Session, routine_id: int):
    db_routine = db.query(Routine).filter(Routine.id == routine_id).first()
    if db_routine:
        db.delete(db_routine)
        db.commit()
    return db_routine
