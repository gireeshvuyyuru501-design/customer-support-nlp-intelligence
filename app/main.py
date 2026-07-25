from fastapi import FastAPI
from app.models import MessageRequest, NLPResponse
from app.nlp import analyze_message

app = FastAPI(
    title="Customer Support NLP Intelligence",
    version="1.0.0",
    description="NLP API for customer support message analysis",
)


@app.get("/")
def home():
    return {
        "message": "Customer Support NLP API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/analyze", response_model=NLPResponse)
def analyze(request: MessageRequest):
    return analyze_message(request.message)