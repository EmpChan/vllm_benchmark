from fastapi import FastAPI
from models import BenchmarkConfig, BenchmarkResult
from request import run_benchmark

app = FastAPI(title="LLM Benchmark Server")


@app.post("/benchmark/ollama", response_model=BenchmarkResult)
async def benchmark_ollama(config: BenchmarkConfig):
    return run_benchmark("ollama", config)


@app.post("/benchmark/vllm", response_model=BenchmarkResult)
async def benchmark_vllm(config: BenchmarkConfig):
    return run_benchmark("vllm", config)


@app.post("/benchmark/all")
async def benchmark_all(config: BenchmarkConfig):
    return {
        "ollama": run_benchmark("ollama", config),
        "vllm": run_benchmark("vllm", config),
    }
