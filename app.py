from datetime import datetime

from fastapi import FastAPI

from db import latest_check

app = FastAPI()

@app.get("/status")
def get_status():
    check = latest_check()
    check["last_request_at"] = datetime.now().isoformat()

    return check
