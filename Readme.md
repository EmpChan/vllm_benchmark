# vLLM vs Ollama Benchmark

FastAPI 기반으로 vLLM과 Ollama의 성능을 동시 요청 수를 늘려가며 비교하는 벤치마크 프로젝트입니다.

## 측정 지표
- Throughput (요청/초)
- p50 / p95 Latency
- Success Rate
- 응답 유효성 (YES/NO 정답률)

## 구조
- `server.py` — FastAPI 서버 (BACKEND 환경변수로 백엔드 전환)
- `vllm.py` — vLLM 클라이언트
- `non_vllm.py` — Ollama 클라이언트
- `runner.py` — 부하 생성 및 결과 집계

## 실행 방법
# vLLM
BACKEND=vllm uvicorn server:app --port 9000 --workers 1

# Ollama  
BACKEND=ollama uvicorn server:app --port 9000 --workers 1

python runner.py

## 환경
- Python 3.11
- GPU: Nvidia RTX 5070 Ti
- Model: Qwen3:4b