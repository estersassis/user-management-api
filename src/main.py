from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
import redis
from src.database.session import get_db, redis_client

app = FastAPI(title="User Management API")

@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    
    redis_client.set("health_check", "ok", ex=10)
    redis_val = redis_client.get("health_check")
    
    return {
        "status": "online",
        "database": "connected",
        "redis": f"connected (value: {redis_val})"
    }