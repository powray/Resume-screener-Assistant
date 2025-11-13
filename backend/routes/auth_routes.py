from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..utils.db import users
from passlib.context import CryptContext
from jose import jwt
import os
from dotenv import load_dotenv
load_dotenv()

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")
JWT_SECRET = os.getenv("JWT_SECRET", "secret")
ALGO = "HS256"

router = APIRouter()

class UserCreate(BaseModel):
    email: str
    password: str
    name: str = ""

class UserLogin(BaseModel):
    email: str
    password: str

@router.post("/signup")
def signup(user: UserCreate):
    if users.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = pwd_ctx.hash(user.password)
    user_doc = {"email": user.email, "password": hashed, "name": user.name}
    users.insert_one(user_doc)
    token = jwt.encode({"email": user.email}, JWT_SECRET, algorithm=ALGO)
    return {"token": token, "email": user.email}

@router.post("/login")
def login(creds: UserLogin):
    u = users.find_one({"email": creds.email})
    if not u or not pwd_ctx.verify(creds.password, u["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = jwt.encode({"email": creds.email}, JWT_SECRET, algorithm=ALGO)
    return {"token": token, "email": creds.email}
