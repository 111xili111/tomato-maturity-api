
services:
  - type: web
    name: tomato-maturity-api
    runtime: python
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn inference_service.app:app --host 0.0.0.0 --port $PORT
    healthCheckPath: /health
