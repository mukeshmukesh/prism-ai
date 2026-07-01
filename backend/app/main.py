from fastapi import FastAPI

from app.core.config import (
    APP_NAME,
    VERSION,
    AI_EMPLOYEES
)

app = FastAPI(title=APP_NAME)


@app.get("/")
def root():

    return {
        "application": APP_NAME,
        "version": VERSION,
        "status": "Running",
        "employees": AI_EMPLOYEES
    }