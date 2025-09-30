# Backend (Flask) – Emotion Service

Simple Flask service for webcam-based emotion detection used by the Next.js API route.

## Setup
1) Create venv (optional)
2) Install deps: `pip install -r requirements.txt`
3) Run: `python app.py`

Endpoints:
- GET `/emotion` – current emotion snapshot
- GET `/mood-history` – accumulated emotions + summary
- POST `/start-webcam` – runs a 10s capture on a background thread

