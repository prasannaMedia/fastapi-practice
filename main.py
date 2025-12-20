from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db
from fastapi.middleware.cors import CORSMiddleware
from routers import users,external,auth,file_upload
import logging
import time

logger=logging.getLogger(__name__)

app = FastAPI()


@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    start_time = time.time()

    response = await call_next(request)

    duration = (time.time() - start_time) * 1000

    logger.info(
        f"{request.method} {request.url.path} "
        f"status={response.status_code} "
        f"time={duration:.2f}ms"
    )

    return response



app.add_middleware(
    CORSMiddleware
)

@app.get("/health/db")
def db_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "Database connected successfully!"}
    except Exception as e:
        return {"status": "Database connection failed", "error": str(e)}

app.include_router(auth.router)
app.include_router(users.router)    
app.include_router(file_upload.router)
app.include_router(external.router)


