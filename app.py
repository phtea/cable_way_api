from datetime import datetime
from fastapi import FastAPI, HTTPException

# DB
import sqlite3
from config import DB_PATH
from db import latest_check

app = FastAPI()

@app.get("/status")
def get_status():
    check = latest_check()
    if check is None:
        raise HTTPException(
            status_code=503,
            detail="No cableway checks available yet",
        )
    check["last_request_at"] = datetime.now().isoformat()

    return check

@app.get("/health")
def health():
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
