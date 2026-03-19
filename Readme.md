# vLLM vs Ollama Benchmark

FastAPI 기반으로 vLLM과 Ollama의 성능을 동시 요청 수를 늘려가며 비교하는 벤치마크 프로젝트입니다.

## 측정 지표
- Throughput (요청/초)
- p50 / p95 Latency
- Success Rate
- 응답 유효성 (YES/NO 정답률)

## 환경
- Python 3.11
- GPU: Nvidia RTX 5070 Ti
- Model: Qwen3:4b
