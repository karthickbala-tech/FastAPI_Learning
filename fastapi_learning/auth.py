from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from datetime import datetime, timedelta
from jose import JWTError, jwt
import os
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Authentication Login Page")

app.mount("/static", StaticFiles(directory="static"), name="static")

# CONFIG
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MIN = 10
SECRET_KEY = "MYSECRETKEY"  # In real projects use .env

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

from fastapi.responses import FileResponse

@app.get("/")
def serve_frontend():
    return FileResponse("static/frontend.html")

class LoginRequest(BaseModel):
    uname: str
    password: str

def create_token(uname: str):
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MIN)
    payload = {
        "sub": uname,
        "exp": expire
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token is invalid or expired"
        )

@app.post("/login")
def login(data: LoginRequest):
    if data.uname == "admin" and data.password == "1234":
        token = create_token(data.uname)
        return {"access_token": token, "token_type": "bearer"}

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid username or password"
    )

@app.get("/secure_data")
def secure_data(token: str = Depends(oauth2_scheme)):
    uname = verify_token(token)
    return {"message": f"Hello {uname}, this is a secure endpoint"}