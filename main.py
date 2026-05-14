from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI server online"}

@app.get("/ask")
def ask(q: str):
    return {"response": f"You said: {q}"}