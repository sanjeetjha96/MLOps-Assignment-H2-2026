# Agentic MLOps Platform

Run:
docker-compose up --build

Test:
curl -X POST http://localhost:8000/analyze-incident -H "Content-Type: application/json" -d '{"log": "CPU usage spiked"}'
