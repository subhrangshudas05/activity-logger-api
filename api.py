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

