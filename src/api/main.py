from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Tagalog SMS Spam and Phishing Classifier")

class SMSRequest(BaseModel):
    text: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/predict")
def predict(request: SMSRequest):
    return {
        "message": request.text,
        "status": "Model not yet trained"
    }
