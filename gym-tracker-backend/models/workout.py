from sqlalchemy import Column, Integer, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Workout(Base):
    __tablename__ = "workouts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    routine_id = Column(Integer, ForeignKey("routines.id"))
    date = Column(DateTime, default=datetime.utcnow)
    exercises_data = Column(JSON)
    completed_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="workouts")
    routine = relationship("Routine", back_populates="workouts")
