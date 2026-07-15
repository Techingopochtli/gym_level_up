from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from crud import routines as crud_routines
from schemas.routine import RoutineCreate, RoutineUpdate, RoutineResponse
from database import get_db
from security import get_current_user

router = APIRouter(prefix="/routines", tags=["routines"])

@router.post("", response_model=RoutineResponse)
def create_routine(
    routine: RoutineCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return crud_routines.create_routine(db, routine, current_user.id)

@router.get("", response_model=list[RoutineResponse])
def get_routines(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return crud_routines.get_user_routines(db, current_user.id)

@router.get("/{routine_id}", response_model=RoutineResponse)
def get_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    routine = crud_routines.get_routine_by_id(db, routine_id)
    if not routine:
        raise HTTPException(status_code=404, detail="Routine not found")
    if routine.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return routine

@router.put("/{routine_id}", response_model=RoutineResponse)
def update_routine(
    routine_id: int,
    routine: RoutineUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_routine = crud_routines.get_routine_by_id(db, routine_id)
    if not db_routine:
        raise HTTPException(status_code=404, detail="Routine not found")
    if db_routine.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return crud_routines.update_routine(db, routine_id, routine)

@router.delete("/{routine_id}")
def delete_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_routine = crud_routines.get_routine_by_id(db, routine_id)
    if not db_routine:
        raise HTTPException(status_code=404, detail="Routine not found")
    if db_routine.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    crud_routines.delete_routine(db, routine_id)
    return {"detail": "Routine deleted"}
