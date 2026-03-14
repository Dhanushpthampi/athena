from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from brain.llm import ask_llm
from brain.executor import run_command

app = FastAPI()

class Query(BaseModel):
    question: str
    mode: str = "chat"
    approve: bool = False

@app.get("/")
async def home():
    with open("templates/index.html") as f:
        return HTMLResponse(content=f.read())


@app.post("/ask")
def ask_ai(query: Query):

    decision = ask_llm(query.question, query.mode)

    if query.mode == "execution":
        command = decision["command"]

        if command != "none" and query.approve:
            output = run_command(command)
        else:
            output = "Execution not approved"

        return {
            "ai_decision": decision,
            "execution_result": output
        }

    else:
        return {
            "response": decision
        }