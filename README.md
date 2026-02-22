# Quote Microservice

## Overview
This is a simple microservice built using **Python FastAPI**.
It provides REST APIs to check service health and fetch random motivational quotes.

## Technology Stack
- Python 3
- FastAPI
- Uvicorn

## API Endpoints

### GET /
Returns a welcome message with the current timestamp.

### GET /health
Health check endpoint.
Response example:
```json
{
  "status": "OK"
}
