import sqlite3
import anthropic
from dotenv import load_dotenv
from fastapi import FastAPI 
from pydantic import BaseModel

load_dotenv()
client = anthropic.Anthropic()

conn = sqlite3.connect("asks.db", check_same_thread=False)
conn.execute("""
    CREATE TABLE IF NOT EXISTS asks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        asked_at TEXT,
        question TEXT,
        answer TEXT)
""")
conn.commit()

class AskRequest(BaseModel):
    question: str
app = FastAPI()
@app.get("/")
async def root():
    return {"message": "ai-doc-assistant is running."}

@app.post("/ask")
async def ask(request: AskRequest):
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": request.question}],
    )
    answer = ""
    for block in message.content:
        if block.type == "text":
            answer = block.text
    conn.execute(
        "INSERT INTO asks (asked_at, question, answer) VALUES (datetime('now'), ?, ?)",
        (request.question, answer),
    )
    conn.commit()
    return {"question": request.question, "answer": answer}
