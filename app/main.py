from fastapi import FastAPI
from app.agents.incident_agent import analyze_incident

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Agentic MLOps Platform Running"}

@app.post("/analyze-incident")
def analyze(data: dict):
    log = data.get("log")
    result = analyze_incident(log)
    return result
