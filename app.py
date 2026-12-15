
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import joblib
import os


app = FastAPI(title="Support Ticket Prediction API")


class TicketRequest(BaseModel):
    text: str = Field(..., min_length=1)

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Text cannot be empty")

        return value






BASE_DIR = os.path.dirname(os.path.abspath(__file__))

category_model = joblib.load(
    os.path.join(BASE_DIR, "category_model.joblib")
)

priority_model = joblib.load(
    os.path.join(BASE_DIR, "priority_model.joblib")
)

print("Both models loaded successfully!")




@app.post("/predict")
def predict_ticket(ticket: TicketRequest):
    text = ticket.text

    category = category_model.predict([text])[0]
    priority = priority_model.predict([text])[0]

    probabilities = category_model.predict_proba([text])[0]
    confidence = float(max(probabilities))

    return {
        "category": category,
        "priority": priority,
        "confidence": round(confidence, 2)
    }



@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Support Ticket API is running"
    }


class TicketRequest(BaseModel):
    text: str = Field(..., min_length=1)

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Text cannot be empty")

        return value
    
class BatchTicketRequest(BaseModel):
    tickets: list[TicketRequest] = Field(..., min_length=1)


@app.post("/predict-batch")
def predict_batch(batch: BatchTicketRequest):
    results = []

    for ticket in batch.tickets:
        text = ticket.text

        category = category_model.predict([text])[0]
        priority = priority_model.predict([text])[0]

        probabilities = category_model.predict_proba([text])[0]
        confidence = float(max(probabilities))

        results.append({
            "category": category,
            "priority": priority,
            "confidence": round(confidence, 2)
        })

    return {"predictions": results}
