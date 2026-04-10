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

## Core Code

### FastAPI Endpoint (`main.py`)
```python
from fastapi import FastAPI
from analyzer import analyze_logs

app = FastAPI()

@app.post("/analyze")
async def analyze(logs: list[str]):
    result = analyze_logs(logs)
    return {"analysis": result}
```

### AI Analyzer (`analyzer.py`)
```python
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_logs(logs):
    anomalies = [log for log in logs if "ERROR" in log or "timeout" in log]

    prompt = f"""
    You are an SRE expert.
    Logs: {anomalies}

    Identify:
    1. Root cause
    2. Affected services
    3. Suggested fix
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
```

### Go Log Processor (`main.go`)
```go
package main

import (
	"fmt"
	"log"

	"github.com/segmentio/kafka-go"
)

func main() {
	reader := kafka.NewReader(kafka.ReaderConfig{
		Brokers: []string{"kafka:9092"},
		Topic:   "logs-topic",
		GroupID: "rootlens",
	})

	for {
		msg, err := reader.ReadMessage(nil)
		if err != nil {
			log.Println(err)
			continue
		}
		fmt.Println("Processed:", string(msg.Value))
	}
}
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
