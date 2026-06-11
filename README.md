# Batch Inference Engine

## Overview

This project implements a scalable Batch Inference Engine using FastAPI and Python asyncio.

The system accepts a batch processing request, creates a unique Job ID, processes prompts asynchronously using a worker pool, and allows clients to track progress and retrieve results.

The architecture demonstrates several backend engineering concepts commonly used in production systems:

* FastAPI REST APIs
* Async Programming with asyncio
* Event Loop and Coroutines
* Worker Pool Pattern
* Async Queue
* Scatter-Gather Processing
* Retry Logic
* Exponential Backoff
* Partial Failure Handling
* Automated Testing with Pytest
* CI/CD with GitHub Actions

---

## Problem Statement

Processing large batches sequentially is slow and inefficient.

Example:

Prompt 1 → Wait

Prompt 2 → Wait

Prompt 3 → Wait

Prompt 4 → Wait

Total Time = T1 + T2 + T3 + T4

Instead, this system processes prompts concurrently using multiple workers:

Worker 1 → Prompt 1

Worker 2 → Prompt 2

Worker 3 → Prompt 3

Resulting in significantly higher throughput.

---

## Architecture

The system follows a Queue-Based Scatter-Gather Architecture.

Client
|
POST /jobs
|
v
FastAPI
|
v
Background Task
|
v
Async Queue
|
v
Worker Pool
|
v
Mock AI Inference
|
v
Result Aggregator
|
+--> GET /jobs/{id}/status
|
+--> GET /jobs/{id}/download

---

## Features

### Job Creation

Create a new batch processing job.

POST /jobs

Returns:

{
"job_id": "uuid"
}

---

### Job Status Tracking

Track progress of an existing job.

GET /jobs/{job_id}/status

Returns:

{
"status": "RUNNING",
"completed": 3,
"total": 5
}

---

### Download Results

Retrieve completed results.

GET /jobs/{job_id}/download

Returns:

{
"success": [...],
"failed": [...]
}

---

## Reliability Features

### Retry Logic

Failed requests are retried automatically.

### Exponential Backoff

Retry delays:

1 second

2 seconds

4 seconds

8 seconds

### Partial Failure Handling

Failures in individual prompts do not fail the entire batch.

Successful and failed results are stored separately.

---

## Technology Stack

* Python 3.12
* FastAPI
* Uvicorn
* asyncio
* Pytest
* GitHub Actions

---

## Running Locally

Create virtual environment:

python -m venv venv

Activate:

Windows

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn main:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs

---

## Running Tests

pytest -v

Expected Output:

2 passed

---

## CI/CD

GitHub Actions automatically:

1. Installs dependencies
2. Executes tests
3. Verifies build health

Workflow file:

.github/workflows/ci.yml

---

## Future Improvements

Production-ready improvements could include:

* Redis for job storage
* PostgreSQL persistence
* RabbitMQ/Kafka queues
* Docker containerization
* Horizontal worker scaling
* Real AI model integration

---

## Key Backend Concepts Demonstrated

* REST APIs
* Async Programming
* Event Loop
* Coroutines
* Queues
* Worker Pools
* Scatter-Gather Pattern
* Retry Mechanisms
* Exponential Backoff
* Automated Testing
* Continuous Integration
