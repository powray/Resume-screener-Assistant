from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/ai_resumes")
client = MongoClient(MONGO_URI)
db = client.get_default_database()
# Collections: users, resumes, results
users = db["users"]
resumes = db["resumes"]
results = db["results"]
