from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agents.master_agent import ask_agent

app = FastAPI(
    title="SafePath AI",
    version="1.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "SafePath AI is running 🚀"}

@app.post("/chat")
def chat(request: UserRequest):
    reply = ask_agent(request.message)
    return {"response": reply}