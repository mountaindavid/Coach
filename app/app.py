from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_db, close_db
from app.api import problems

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    try:
        yield
    finally:
        close_db()


app = FastAPI(lifespan=lifespan)

app.include_router(problems.router, prefix="/api/v1/problems", tags=["problems"])

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}