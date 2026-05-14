from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from agents.orchestrator import CodingOrchestrator
from frontend.html_page import HTML_PAGE

app = FastAPI(title="Full AI Coding Agent")

orchestrator = CodingOrchestrator()


class CodeRequest(BaseModel):
    code: str


@app.get("/")
def home():
    return HTMLResponse(content=HTML_PAGE)


@app.get("/health")
def health():
    return {"status": "running"}


@app.post("/analyze")
def analyze(req: CodeRequest):
    return orchestrator.run(req.code)