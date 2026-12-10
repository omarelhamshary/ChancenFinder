from app.core.config import settings
from app.llm.base import BaseLLM
from app.llm.ollama_provider import OllamaProvider


def create_llm() -> BaseLLM:

    if settings.llm_provider.lower() == "ollama":
        return OllamaProvider(
            model=settings.llm_model,
            base_url=settings.ollama_base_url
        )

    raise ValueError(
        f"Unsupported LLM provider: {settings.llm_provider}"
    )