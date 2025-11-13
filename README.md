# Resume Screener & Recruiter Assistant

Bonus:
- Trained fake-resume classifier (training script + basic model save/load)
- MongoDB persistence for resumes, users, and results (pymongo)
- JWT-based authentication (signup/login)
- Dockerfile + docker-compose for easy deployment (includes MongoDB)
- Polished React + Tailwind frontend connected to backend results pages
- The fake resume classifier is a starter model using TF-IDF + LogisticRegression. Train with `python backend/trainers/train_fake_detector.py`.
- OpenAI key required for LLM features.

Get to start:
1. Copy `.env.example` to `.env` and fill values.
2. Build & run with Docker Compose:
   ```
   docker-compose up --build
   ```
3. Backend API available at http://localhost:8000
   Frontend at http://localhost:3000

