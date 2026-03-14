#  this is our fast api server

from fastapi import FastAPI
from agent import run_agent


app = FastAPI()


@app.get("/ask")
def ask_agent(q:str):
    response=run_agent(q)
    return {
        "response": response
    }