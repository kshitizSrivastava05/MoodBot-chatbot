# MoodBot

A chatbot with four moods. Pick one on the landing page and it decides how the bot answers.

| Mood | Style |
| --- | --- |
| Happy | Humor and jokes |
| Sad | Depressing answers |
| Angry | Impatient, roasts you |
| Romantic | Flirty, with pickup lines |

## Tech stack

- Frontend: React 18, Vite, plain CSS
- Backend: FastAPI, LangChain, Groq (`openai/gpt-oss-20b`)

## Setup

You need Python 3.10+, Node.js 18+ and a Groq API key.

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create `backend/.env`:

```
GROQ_API_KEY=your_key_here
```

Then run:

```bash
uvicorn main:app --reload
```

### Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

## Project structure

```
backend/
  main.py
  requirements.txt
frontend/
  index.html
  package.json
  vite.config.js
  src/
    main.jsx
    App.jsx
    Landing.jsx
    App.css
    api.js
```

## API

`POST /api/chat`

```json
{ "mood": "happy", "messages": [{ "role": "user", "content": "Hi" }] }
```

Returns `{ "reply": "..." }`.