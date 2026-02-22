from fastapi import FastAPI
from datetime import datetime
import random

app = FastAPI(title="Quote Microservice")

quotes = [
    "Small steps every day lead to big results.",
    "Discipline beats motivation.",
    "Consistency is the key to success.",
    "Focus on progress, not perfection."
]

@app.get("/")
def root():
    return {
        "message": "Welcome to Quote Microservice",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/health")
def health():
    return {"status": "OK"}

@app.get("/quote")
def get_quote():
    return {"quote": random.choice(quotes)}
    