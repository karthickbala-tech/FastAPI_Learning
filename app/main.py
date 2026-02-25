from fastapi import FastAPI
from .database import engine, Base
from . import models
from .routers import auth, users

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "Production Auth System Running"}