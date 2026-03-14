from fastapi import FastAPI
from pydantic import BaseModel
from brain.llm import ask_llm

app = FastAPI()

class Query(BaseModel):
    question: str


@app.post("/ask")
def ask_ai(query: Query):

    answer = ask_llm(query.question)

    return {
        "question": query.question,
        "response": answer
    }