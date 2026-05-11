import os

from .check_result import CheckResult
from ..providers import ensure_dotenv
from ..providers import sync_provider_env
from utils import get_settings
import  requests

config = get_settings()


def check_llm_provider() -> CheckResult:
    ensure_dotenv()
    provider = os.getenv("LANGCHAIN_PROVIDER", "").strip()
    print("has somethings -> " , config.langchain_provider)
    model = os.getenv("LANGCHAIN_MODEL_NAME", "").strip()
    if not provider:
        return CheckResult(
            name="LLM Provider",
            status="not_configured",
            message="LANGCHAIN_PROVIDER not set in .env",
            impact="agent cannot function",
            critical=True,
        )
    if not model:
        return CheckResult(
            name=f"LLM ({provider})",
            status="not_configured",
            message="LANGCHAIN_MODEL_NAME not set in .env",
            impact="agent cannot function",
            critical=True,
        )

    sync_provider_env()
    base_url = os.getenv("OPENAI_BASE_URL", "") or os.getenv("OPENAI_API_BASE", "")

    if not base_url:
        return CheckResult(
            name=f"LLM ({provider})",
            status="not_configured",
            message=f"base URL not set for {provider}",
            impact="agent cannot function",
            critical=True,
        )
    try:
        ping_url = base_url.rstrip("/")
        if ping_url.endswith("/v1"):
            ping_url = ping_url[:-3]
        response = requests.get(ping_url, timeout=30)
        return CheckResult(
            name=f"LLM ({provider})",
            status="ready",
            message=f"{model} via {base_url}",
            impact="",
        )
    except Exception as exc:
        return CheckResult(
            name=f"LLM ({provider})",
            status="error",
            message=f"{type(exc).__name__}: {exc}",
            impact="agent cannot function",
            critical=True,
        )