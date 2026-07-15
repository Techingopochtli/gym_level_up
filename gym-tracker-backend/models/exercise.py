from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    muscle_group = Column(String)
    description = Column(String, nullable=True)
    default_sets = Column(Integer, default=3)
    default_reps = Column(Integer, default=10)
    created_at = Column(DateTime, default=datetime.utcnow)
