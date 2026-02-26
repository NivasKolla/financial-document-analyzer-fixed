
# 📊 Financial Document Analyzer (Final Submission)

## ✅ Features
- FastAPI backend
- CrewAI financial agent
- PDF parsing
- Celery + Redis queue worker
- Async endpoint
- SQLite DB auto-save
- Debugged production-ready code

## 🐞 Bugs Fixed
- Endpoint conflict resolved
- LLM initialization added
- Tools parameter fixed
- PDF loader added
- Prompt structured

## ⚙ Setup
pip install -r requirements.txt
redis-server
uvicorn main:app --reload
celery -A worker worker --loglevel=info

## 📡 API
GET /
POST /analyze
POST /analyze-async

## ⭐ Queue Worker
Celery + Redis handles concurrent requests

## 🗄 Database
SQLite DB stores query + result
