# Sweet Shop Management System (TDD Kata)

This repository contains a minimal full-stack Sweet Shop Management System with:
- FastAPI backend (SQLite, JWT auth)
- React frontend (Vite)
- Tests using pytest (backend)

## Quick Start (recommended)
1. Backend:
   - cd backend
   - python -m venv .venv
   - source .venv/bin/activate   # or .venv\Scripts\activate on Windows
   - pip install -r requirements.txt
   - uvicorn main:app --reload --port 8000

2. Frontend:
   - cd frontend
   - npm install
   - npm run dev
   - Open http://localhost:5173

## Tests
From the backend folder, run:
pytest -q

## My AI Usage
I used: ChatGPT (GPT) to scaffold project structure and generate boilerplate for the backend and frontend, and example tests.
How I used it: I asked the assistant to produce a minimal but complete project including JWT auth, SQLite persistence, REST endpoints, and a simple SPA. I then reviewed and adjusted code to ensure correctness.
Reflection: AI accelerated bootstrapping. I inspected and ran the code, fixing a few security/production items (e.g., SECRET_KEY) and simplified some error handling for clarity.

## Notes
- This project is intentionally minimal for learning and TDD demonstration purposes.
- Change SECRET_KEY in backend/main.py before deploying to production.
