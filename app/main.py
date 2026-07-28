from fastapi import FastAPI

from app.routers import patients
from app.routers import doctors


app = FastAPI(
    title="Hospital Management API",
    description="Hospital API for Docker and Azure Container Registry practice",
    version="1.0.0"
)


app.include_router(
    patients.router
)

app.include_router(
    doctors.router
)


@app.get("/")
def root():

    return {
        "message": "Hospital Management API is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }