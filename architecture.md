# Batch Inference Engine Architecture

Client
   |
POST /jobs
   |
   v
FastAPI API
   |
   v
Background Task
   |
   v
Async Queue
   |
   v
Worker Pool (3 Workers)
   |
   +--> Worker 1
   +--> Worker 2
   +--> Worker 3
   |
   v
Mock Inference Service
   |
   v
Result Aggregator
   |
   +--> GET /jobs/{id}/status
   |
   +--> GET /jobs/{id}/download

Features:
- Async Processing
- Scatter-Gather Pattern
- Exponential Backoff
- Retry Logic
- Partial Failure Handling
- Backpressure Control