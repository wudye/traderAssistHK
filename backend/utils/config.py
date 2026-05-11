from pydantic_settings import BaseSettings
from pathlib import Path
from functools import lru_cache


class LLMSettings(BaseSettings):
    langchain_provider: str = "openai"
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o"
    llm_temperature: float = 0.7

    model_config = {
        "env_file": [
            str(Path(__file__).resolve().parents[1] / ".tradeAssistHK" / ".env"),
            ".env",
        ],
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }


@lru_cache
def get_settings() -> LLMSettings:
    return LLMSettings()
