from fastapi import FastAPI
from pydantic import BaseModel

from brain.llm import ask_llm
from brain.executor import run_command

app = FastAPI()

class Query(BaseModel):
    question: str
    approve: bool = False


@app.post("/ask")
def ask_ai(query: Query):

    decision = ask_llm(query.question)

    command = decision["command"]

    if command != "none" and query.approve:
        output = run_command(command)
    else:
        output = "Execution not approved"

    return {
        "ai_decision": decision,
        "execution_result": output
    }