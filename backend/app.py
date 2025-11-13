from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import resume_routes, chat_routes, auth_routes
import os

app = FastAPI(title="AI Resume Screener - Enhanced")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router, prefix="/api/auth", tags=["auth"])
app.include_router(resume_routes.router, prefix="/api/resumes", tags=["resumes"])
app.include_router(chat_routes.router, prefix="/api/chat", tags=["chat"])

UPLOAD_PATH = os.getenv("UPLOAD_PATH", "uploads")
os.makedirs(UPLOAD_PATH, exist_ok=True)

@app.get("/")
def root():
    return {"message":"AI Resume Screener Backend Running"}
