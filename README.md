# Support Ticket Classification API

## Project Description

This project uses Machine Learning models to classify customer support tickets automatically.

The API is developed using FastAPI. It predicts the ticket category and priority based on the given text.

## Features

- Predict support ticket category.
- Predict ticket priority.
- Return prediction confidence.
- Validate input using Pydantic.
- Health check endpoint.
- Automated API testing using TestClient.

## Installation

Install the required Python packages:

```bash
pip install fastapi uvicorn scikit-learn joblib pytest httpx
```

## Run the API

Start the FastAPI application using:

```bash
uvicorn app:app --reload
```

The API will run at:

`http://127.0.0.1:8000`

## API Documentation

Open Swagger UI in your browser:

`http://127.0.0.1:8000/docs`


## API Examples

### 1. Health Check

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "healthy",
  "message": "Support Ticket API is running"
}
```

### 2. Predict Support Ticket

```bash
curl -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" -d "{\"text\":\"I was charged twice\"}"
```

Example response:

```json
{
  "category": "Billing",
  "priority": "High",
  "confidence": 0.88
}
```

## Run Tests

Run the automated tests using:

```bash
pytest -v
```

The project includes four tests:

- Health endpoint test.
- Prediction endpoint test.
- Empty text validation test.
- Missing text validation test.

All four tests passed successfully.

## Model Files

The API uses two saved machine learning models:

- `category_model.joblib`
- `priority_model.joblib`

## Bonus: Batch Prediction Endpoint

The API also provides a batch prediction endpoint that accepts multiple support tickets in a single request.

**Endpoint:** `POST /predict-batch`

**Example request:**

```json
{
  "tickets": [
    {"text": "I was charged twice"},
    {"text": "I cannot log into my account"},
    {"text": "The application keeps crashing"}
  ]
}
```

The endpoint returns the predicted category, priority, and confidence for each ticket.

### Batch Prediction Example

Open Swagger UI at `http://127.0.0.1:8000/docs`.

Select `POST /predict-batch`, click **Try it out**, enter the example request from above, and click **Execute**.

The API will return predictions for all submitted tickets, including category, priority, and confidence.
## Demo Checklist

1. Start the FastAPI server using `uvicorn app:app --reload`.
2. Open Swagger UI at `http://127.0.0.1:8000/docs`.
3. Test the `GET /health` endpoint.
4. Test the `POST /predict` endpoint with a sample support ticket.
5. Test the `POST /predict-batch` endpoint with multiple tickets.
6. Run automated tests using `pytest -v`.