from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="Ping Demo", version="0.1.0")


@app.get("/")
def root() -> dict[str, str]:
    return {"app": "ping-demo", "status": "live"}


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
