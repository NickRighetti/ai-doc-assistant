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
    return {"you_asked": request.question}