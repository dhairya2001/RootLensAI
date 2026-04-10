# RootLens AI  
### AI-Powered Incident Root Cause Analyzer

---

## Overview

RootLens AI is a distributed system that processes application logs in real time, detects anomalies, and uses LLMs to generate root cause insights. It combines Kafka (streaming), Go (high-performance processing), and FastAPI (AI layer) to simulate a modern observability platform.

---

## Architecture

```
Application Logs
       ↓
     Kafka
       ↓
 Go Log Processor
       ↓
 FastAPI (AI Layer)
       ↓
     LLM
       ↓
Root Cause Insights
```

---

## Tech Stack

- Python, Go  
- FastAPI  
- Kafka  
- OpenAI (LLM)  
- Docker  

---

## Run Locally

```bash
docker compose up --build
```

---

## Test API

```bash
curl -X POST http://localhost:8000/analyze \
-H "Content-Type: application/json" \
-d '["ERROR: DB timeout", "Service A failed"]'
```

---

## What It Does

- Streams logs via Kafka  
- Processes logs using Go  
- Detects anomalies  
- Uses LLM to generate root cause and fixes  

---

## Future Improvements

- Distributed tracing (`trace_id`)  
- Grafana dashboards  
- Vector DB (RAG)  

---
