from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status
from database import init_db
from schemas import LogCreate, LogUpdate
from tools import (
    add_activity_log,
    get_activity_logs,
    modify_activity_log,
    remove_activity_log,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # Runs once when Uvicorn starts up
    yield      # Server handles requests here


app = FastAPI(title="Activity Logger API", version="1.0.0", lifespan=lifespan)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/logs", status_code=status.HTTP_201_CREATED)
def create_log(payload: LogCreate):
    result = add_activity_log(payload.topic, payload.minutes, payload.category)
    if result["status"] == "error":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result["message"])
    return result


@app.get("/logs")
def read_logs(category: str | None = None, limit: int = 20):
    return get_activity_logs(category=category, limit=limit)


@app.patch("/logs/{log_id}")
def patch_log(log_id: int, payload: LogUpdate):
    result = modify_activity_log(
        log_id=log_id,
        topic=payload.topic,
        minutes=payload.minutes,
        category=payload.category,
    )
    if result["status"] == "error":
        code = status.HTTP_404_NOT_FOUND if "No log found" in result["message"] else status.HTTP_400_BAD_REQUEST
        raise HTTPException(status_code=code, detail=result["message"])
    return result


@app.delete("/logs/{log_id}")
def delete_log_endpoint(log_id: int):
    result = remove_activity_log(log_id)
    if result["status"] == "error":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result["message"])
    return result