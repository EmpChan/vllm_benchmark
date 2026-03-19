import time
import statistics
from models import BenchmarkConfig, BenchmarkResult
from llm import chat_ollama, chat_vllm, OLLAMA_MODEL, VLLM_MODEL


def run_benchmark(backend: str, config: BenchmarkConfig) -> BenchmarkResult:
    chat_fn = chat_ollama if backend == "ollama" else chat_vllm
    model = OLLAMA_MODEL if backend == "ollama" else VLLM_MODEL

    latencies = []
    errors = 0

    print(f"\n[{backend.upper()}] 벤치마크 시작 — {config.num_requests}회 요청")
    for i in range(config.num_requests):
        try:
            start = time.perf_counter()
            chat_fn(config.prompt)
            elapsed = time.perf_counter() - start
            latencies.append(elapsed)
            print(f"  [{i+1}/{config.num_requests}] {elapsed:.3f}s")
        except Exception as e:
            errors += 1
            print(f"  [{i+1}/{config.num_requests}] 오류: {e}")

    if not latencies:
        raise RuntimeError(f"{backend} 요청이 모두 실패했습니다.")

    total_time = sum(latencies)
    sorted_lat = sorted(latencies)
    n = len(sorted_lat)

    return BenchmarkResult(
        backend=backend,
        model=model,
        num_requests=config.num_requests,
        total_time=round(total_time, 4),
        avg_latency=round(statistics.mean(latencies), 4),
        min_latency=round(sorted_lat[0], 4),
        max_latency=round(sorted_lat[-1], 4),
        p50_latency=round(sorted_lat[int(n * 0.50)], 4),
        p95_latency=round(sorted_lat[int(n * 0.95)], 4),
        p99_latency=round(sorted_lat[int(n * 0.99)], 4),
        throughput_rps=round(n / total_time, 4),
        errors=errors,
    )


def print_result(result: BenchmarkResult):
    print(f"""
{'='*45}
 Backend   : {result.backend.upper()}
 Model     : {result.model}
 Requests  : {result.num_requests} (오류: {result.errors})
{'─'*45}
 Total     : {result.total_time:.3f}s
 Throughput: {result.throughput_rps:.2f} req/s
 Latency
   avg     : {result.avg_latency:.3f}s
   min     : {result.min_latency:.3f}s
   max     : {result.max_latency:.3f}s
   p50     : {result.p50_latency:.3f}s
   p95     : {result.p95_latency:.3f}s
   p99     : {result.p99_latency:.3f}s
{'='*45}""")


if __name__ == "__main__":
    config = BenchmarkConfig(
        prompt="What is the capital of France?",
        num_requests=10,
    )

    results = []
    for backend in ["vllm"]:
        try:
            result = run_benchmark(backend, config)
            results.append(result)
            print_result(result)
        except Exception as e:
            print(f"\n[{backend.upper()}] 실패: {e}")

    if len(results) == 2:
        faster = min(results, key=lambda r: r.avg_latency)
        print(f"\n승자: {faster.backend.upper()} (avg latency 기준)\n")
