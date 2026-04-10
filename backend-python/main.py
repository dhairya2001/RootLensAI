from fastapi import FastAPI
from analyzer import analyze_logs

app=FastAPI()

@app.post("/analyze")
async def analyze(logs: list[str]):
    result=analyze_logs(logs)
    return {"analysis":result}