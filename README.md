# AI Interview Coach

AI-powered interview preparation platform built with:

- FastAPI
- React + Vite
- Gemini AI
- Modern animated frontend

---

# Features

- AI-generated interview questions
- Technical + behavioral questions
- Instant AI feedback
- Clean animated UI
- Session-based interview flow

---

# Tech Stack

## Backend
- FastAPI
- Python
- Gemini API

## Frontend
- React
- Vite
- CSS animations

---

# Project Structure

```bash
interview-coach/
│
├── frontend/
│   ├── src/
│   └── package.json
│
├── routes/
├── agent/
├── models/
├── main.py
├── requirements.txt
└── .env
```

---

# Backend Setup

## 1. Create virtual environment

```bash
python -m venv venv
```

## 2. Activate venv

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# Frontend Setup

## Go to frontend

```bash
cd frontend
```

## Install packages

```bash
npm install
```

---

# Environment Variables

Create `.env` in project root:

```env
GEMINI_API_KEY=your_api_key
```

---

# Run Backend

From project root:

```bash
uvicorn main:app --reload
```

Backend runs on:

```bash
http://127.0.0.1:8000
```

---

# Run Frontend

Open second terminal:

```bash
cd frontend
npm run dev
```

Frontend runs on:

```bash
http://localhost:5173
```

---

# API Endpoints

## Start Interview

```http
POST /session/start
```

## Submit Answer

```http
POST /session/answer
```

---

# Screenshots

Add screenshots here later.

---

# Future Improvements

- Voice interview mode
- Webcam support
- JWT authentication
- Interview analytics
- Dark mode

---

# License

MIT License