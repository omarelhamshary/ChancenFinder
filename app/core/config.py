from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    # Application configuration
    app_name: str = "ChancenFinder"
    app_env: str = "development"

    # LLM configuration
    llm_provider: str = "ollama"
    llm_model: str = "qwen3:4b"
    ollama_base_url: str = "http://localhost:11434"

    # Apify configuration
    apify_api_token: str = ""
    apify_actor_url: str = ""
    apify_memory: int = 1024

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()