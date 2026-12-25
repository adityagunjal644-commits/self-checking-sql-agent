import time
from fastapi import FastAPI, Request
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from agent import ask
from explain import explain_sql

app = FastAPI()
hits = {}
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localohost:5173",os.getenv("FRONTEND_URL", "")],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str


@app.post("/ask")
def ask_question(body: Question, request: Request):
    now = time.time()
    user = request.client.host
    recent = [t for t in hits.get(user, []) if now - t < 60]
    if len(recent) >= 2 or len(body.question) > 300:
        return {"error": "Please wait a minute or ask a shorter question.", "rows": []}
    hits[user] = recent + [now]
    start = time.time()
    result = ask(body.question)
    if result["sql"] and not result.get("error"):
        try:
            result["explanation"] = explain_sql(result["sql"])
        except Exception as e:  # the answer still works without it
            print("Explanation failed:", e)
    result["seconds"] = round(time.time() - start, 1)
    return result