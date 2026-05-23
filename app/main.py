from fastapi import FastAPI

from .database.connections import engine
from .models import models
from .routes import auth

models.Base.metadata.create_all(
    bind=engine
)

app = FastAPI()

app.include_router(auth.router)

@app.get("/")
def home():

    return {
        "message": "FastAPI Auth System Running"
    }