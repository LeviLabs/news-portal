from fastapi import FastAPI
from app.database.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Prabhakar News API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Prabhakar News Backend Running 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }