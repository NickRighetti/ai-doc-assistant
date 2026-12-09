import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()
from fastapi import FastAPI 
from pydantic import BaseModel

class AskRequest(BaseModel):
    question: str


app = FastAPI()
@app.get("/")
async def root():
    return {"message": "My name is Nick Righetti and i am a CHAD!"}

@app.post("/ask")
async def ask(request: AskRequest):
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": request.question}],
    )
    return {"question": request.question, "answer": message.content[0].text}