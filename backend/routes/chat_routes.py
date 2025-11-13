from fastapi import APIRouter, HTTPException, Depends
from ..models.llm_assistant import chat_assistant
from fastapi.security import HTTPBearer

router = APIRouter()
security = HTTPBearer()

@router.post("/query")
def query(body: dict, token: str = Depends(security)):
    conversation = body.get("conversation", "")
    context = body.get("context", {})
    resp = chat_assistant(conversation, context)
    return {"response": resp}
