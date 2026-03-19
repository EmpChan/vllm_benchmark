from langchain_community.chat_models import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

OLLAMA_MODEL = "qwen3:4b"
VLLM_MODEL = "Qwen/Qwen3-4b"  # vllm에 로드된 모델명으로 변경

ollama_llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url="http://localhost:11434",
)

vllm_llm = ChatOpenAI(
    model=VLLM_MODEL,
    base_url="http://localhost:9000/v1",
    api_key="dummy",  # vllm은 api key 불필요
)


def chat_ollama(question: str) -> str:
    response = ollama_llm.invoke([HumanMessage(content=question)])
    return response.content


def chat_vllm(question: str) -> str:
    response = vllm_llm.invoke([HumanMessage(content=question)])
    return response.content
