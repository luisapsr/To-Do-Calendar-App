from sqlalchemy import Column, Integer, String, Boolean, DateTime

from app.db.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    type = Column(String)  # todo | event | habit
    date = Column(String)
    time = Column(String)
    done = Column(Boolean, default=False)
    google_event_id = Column(String, nullable=True)