## Backend (FastAPI) - Sweet Shop Management System

### Quick start (Python 3.10+)
1. Create and activate a virtualenv:
   python -m venv .venv
   source .venv/bin/activate   # Linux / macOS
   .venv\Scripts\activate    # Windows (PowerShell)

2. Install dependencies:
   pip install -r requirements.txt

3. Run the server:
   uvicorn main:app --reload --port 8000

The API will be available at http://localhost:8000

### Notes
- SQLite is used as the production DB file `sweetshop.db` in the backend folder.
- A default admin can be created using the register endpoint and setting `is_admin` to true.
