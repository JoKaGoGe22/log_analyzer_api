from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse  # <-- IMPORTANTE
from app.analyzer import analyze_logs

app = FastAPI(title="Log Analyzer API")

@app.get("/")
def read_root():
    return {"message": "Log Analyzer API running"}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    log_text = content.decode("utf-8")

    result = analyze_logs(log_text)
    return JSONResponse(content=result)  # <-- CAMBIO
