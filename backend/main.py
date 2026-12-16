from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from pydantic import BaseModel
from dotenv import load_dotenv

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


@app.post("/api/chat")
def chat(req: ChatRequest):
    history = [SystemMessage(content=MOODS[req.mood])]
    for m in req.messages:
        cls = HumanMessage if m.role == "user" else AIMessage
        history.append(cls(content=m.content))
    try:
        reply = model.invoke(history)
    except Exception as e:
        print(e)
        raise HTTPException(502, "The model request failed. Check the backend terminal.")
    return {"reply": reply.content}
