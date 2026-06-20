from datetime import datetime
from fastapi import FastAPI, HTTPException

# DB
import sqlite3
from config import DB_PATH
from db import latest_check

# Logging
from logger import build_logger
logger = build_logger(
    "app",
    "app.log",
)

app = FastAPI()

@app.get("/status")
def get_status():
    logger.info("GET /status")

    check = latest_check()
    if check is None:
        logger.warning("No cableway checks available yet")
        raise HTTPException(
            status_code=503,
            detail="No cableway checks available yet",
        )
    check["last_request_at"] = datetime.now().isoformat()

    return check

@app.get("/health")
def health():
    logger.info("GET /health")
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("SELECT 1")
        conn.close()

        return {
            "status": "ok",
            "database": "ok",
            "timestamp": datetime.now().isoformat(),
        }

    except Exception as e:
        return {
            "status": "error",
            "database": "unavailable",
            "error": str(e),
            "timestamp": datetime.now().isoformat(),
        }
