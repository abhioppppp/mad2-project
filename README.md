# Trekking Management Application (TMA)

This repository contains a Flask backend and a Vue 3 frontend for a trekking management application.

## Backend

Location: `backend/`

### Install

1. Create a Python environment:
   - `python -m venv venv`
   - `venv\Scripts\activate`
2. Install dependencies:
   - `pip install -r backend/requirements.txt`
3. Run the backend:
   - `python backend/app.py`

The backend runs at `http://localhost:5000`.

### Celery and Redis

This project uses Redis for caching and Celery for background tasks.

1. Start Redis locally on the default port.
2. Run the Celery worker from the `backend` folder:
   - `celery -A celery_worker.celery worker --beat --loglevel=info`

---

## Frontend

Location: `frontend/`

### Install

1. Install dependencies:
   - `cd frontend`
   - `npm install`
2. Run the frontend development server:
   - `npm run dev`

The frontend runs at `http://localhost:5173`.

## Notes

- The backend creates a default admin automatically using `instance/config.py`.
- The frontend uses Bootstrap for styling and Axios for API requests.
- Redis and Celery are configured for background tasks, but require local Redis and a worker process.
