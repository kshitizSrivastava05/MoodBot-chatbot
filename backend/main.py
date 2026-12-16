from typing import Literal
import time
from collections import defaultdict, deque
from threading import Lock
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException , Request
from fastapi.middleware.cors import CORSMiddleware
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from pydantic import BaseModel

load_dotenv()
model = init_chat_model("groq:openai/gpt-oss-20b", temperature=0.9)

MOODS = {
   "sad":"You are a Sad agent.You always gives depressing answers",
   "happy":"You are Happy agent.You respond with humor and jokes everytime",
   "angry":"You are a Very Angry agent. You respond aggresively and impatiently everytime.You roast in your responses",
   "romantic":"You are Romantic bot . You always gives flirty , cheesy and romantic answers everytime . You give pickup lines in every responses"
}

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    mood: Literal["sad", "happy", "angry","romantic"]
    messages: list[Message]


PER_MINUTE = 10   # per visitor
PER_DAY = 500     # all visitors together

visitor_hits = defaultdict(deque)
all_hits = deque()
lock = Lock()


def check_quota(ip: str):
    now = time.time()
    with lock:
        mine = visitor_hits[ip]
        while mine and now - mine[0] > 60:
            mine.popleft()
        while all_hits and now - all_hits[0] > 86400:
            all_hits.popleft()
        if len(mine) >= PER_MINUTE:
            raise HTTPException(429, "Too many messages. Wait a minute and try again.")
        if len(all_hits) >= PER_DAY:
            raise HTTPException(429, "MoodBot has reached today's limit. Try again later.")
        mine.append(now)
        all_hits.append(now)

@app.post("/api/chat")
def chat(req: ChatRequest, request: Request):
    forwarded = request.headers.get("x-forwarded-for", "")
    ip = forwarded.split(",")[0].strip() or request.client.host
    check_quota(ip)

    history = [SystemMessage(content=MOODS[req.mood])]
    for m in req.messages[-10:]:          # only the last 10 messages
        cls = HumanMessage if m.role == "user" else AIMessage
        history.append(cls(content=m.content[:2000]))  # trim long text
    try:
        reply = model.invoke(history)
    except Exception as e:
        print(e)
        raise HTTPException(502, "The model request failed. Check the backend terminal.")
    return {"reply": reply.content}
