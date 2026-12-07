from fastapi import FastAPI 
app = FastAPI()
@app.get("/")
async def root():
    return {"message": "My name is Nick Righetti and i am a CHAD!"}