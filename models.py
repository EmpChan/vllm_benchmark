from pydantic import BaseModel
from typing import Optional


class BenchmarkConfig(BaseModel):
    prompt: str = "What is the capital of France?"
    num_requests: int = 10
    concurrency: int = 1


class BenchmarkResult(BaseModel):
    backend: str
    model: str
    num_requests: int
    total_time: float
    avg_latency: float
    min_latency: float
    max_latency: float
    p50_latency: float
    p95_latency: float
    p99_latency: float
    throughput_rps: float
    errors: int
