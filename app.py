from datetime import datetime

from fastapi import FastAPI, HTTPException

from db import latest_check

app = FastAPI()

# TODO: добавить логирование в файл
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
