from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    type: str
    date: str | None = None
    time: str | None = None