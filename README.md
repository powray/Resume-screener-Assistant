# Resume Screener & Recruiter Assistant AI using NLP

## Features
- Keyword extraction using spaCy NER
- Detect fake or AI-generated resumes using LLM detectors
- Generate interview questions automatically
- Support multiple job roles in one batch

Bonus:
- Trained fake-resume classifier (training script + basic model save/load) - The fake resume classifier is a starter model using TF-IDF + LogisticRegression. Train with `python backend/trainers/train_fake_detector.py`.
- MongoDB persistence for resumes, users, and results (pymongo)
- JWT-based authentication (signup/login)
- Dockerfile + docker-compose for easy deployment (includes MongoDB)
- Polished React + Tailwind frontend connected to backend results pages
- OpenAI key required for LLM features.

## Get to start:
1. Copy `.env.example` to `.env` and fill values.
2. Build & run with Docker Compose:
   ```
   docker-compose up --build
   ```
3. Backend API available at http://localhost:8000
   Frontend at http://localhost:3000

## How It Works (Step-by-Step)

1. Input:
   Recruiter uploads a job description (JD).
   Applicants upload resumes (PDF, DOCX, or text).
2. Preprocessing:
   NLP is used to clean and parse the text:
   Remove stopwords, punctuation, and special characters.
3. Tokenize and lemmatize text.
   Extract structured information (name, skills, education, experience).
4. Feature Extraction:
   Use TF-IDF, Word2Vec, BERT embeddings, or Doc2Vec to represent resumes and job descriptions numerically.
5. Matching Algorithm:
   Compute similarity between job description and each resume using semantic similarity using a transformer model
6. Ranking & Filtering:
   Assign a match score (0–100%) to each resume.
   Rank candidates based on match score.
   Optionally classify resumes into categories: Highly Suitable, Suitable, Not Suitable.
7. Output:
   Dashboard or table showing candidate names, scores, key skills matched, and resume download link.
