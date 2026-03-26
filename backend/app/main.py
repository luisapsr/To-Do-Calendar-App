from fastapi import FastAPI
from app.routes import tasks, calendar, auth

app = FastAPI()

app.include_router(tasks.router, prefix="/tasks")
app.include_router(calendar.router, prefix="/calendar")
app.include_router(auth.router, prefix="/auth")