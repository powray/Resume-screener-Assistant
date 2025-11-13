from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer
from ..utils.db import resumes
from bson import ObjectId

router = APIRouter()
security = HTTPBearer()

@router.get("/list")
def list_resumes(token: str = Depends(security)):
    docs = list(resumes.find({}, {"text":0}))
    # convert ObjectId to string
    for d in docs:
        d["_id"] = str(d["_id"])
    return docs
