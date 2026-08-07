from fastapi import FastAPI

from .routers import users, habits

app = FastAPI(title="Habit Tracker API")

app.include_router(users.router, prefix="/api")
app.include_router(habits.router, prefix="/api")


@app.get("/health")
def health_check():
    return {"status": "ok"}