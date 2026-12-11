import psycopg
from fastapi import FastAPI, HTTPException, Query

from database import get_latest_checks, get_recent_checks


app = FastAPI(
    title="Uptime Lab API",
    version="0.2.0",
)


@app.get("/")
def root():
    return {
        "service": "uptime-lab",
        "message": "API is running",
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
    }


@app.get("/checks/latest")
def latest_checks():
    try:
        return {
            "checks": get_latest_checks(),
        }
    except (psycopg.Error, RuntimeError) as error:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        ) from error


@app.get("/checks")
def recent_checks(
    limit: int = Query(default=20, ge=1, le=100),
):
    try:
        return {
            "checks": get_recent_checks(limit),
        }
    except (psycopg.Error, RuntimeError) as error:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        ) from error
