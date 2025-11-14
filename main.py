from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from services.ai_model import generate_text
from services.pii_redactor import redact_pii
from services.risk_model import calculate_risk_score

app = FastAPI(
    title="AI Service for GRC",
    description="FastAPI-based AI inference service for .NET backend",
    version="1.0.0"
)

# ----------- CORS so .NET backend can call this API -----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------- Request Models -----------
class TextRequest(BaseModel):
    text: str


# ===================== API ROUTES =====================

@app.post("/ai/predict")
async def predict(req: TextRequest):
    """
    Generate AI text output.
    """
    result = generate_text(req.text)
    return {"input": req.text, "output": result}


@app.post("/ai/pii-redact")
async def pii_redact(req: TextRequest):
    """
    Redact sensitive info like emails, credit cards, phone numbers.
    """
    redacted = redact_pii(req.text)
    return {"original": req.text, "redacted": redacted}


@app.post("/ai/risk-score")
async def risk_score(req: TextRequest):
    """
    Dummy example: Score text for risk 1–100.
    Useful for Issue Logs, RCA, Risk Register, etc.
    """
    score = calculate_risk_score(req.text)
    return {"input": req.text, "risk_score": score}


@app.get("/health")
async def health():
    return {"status": "OK"}
