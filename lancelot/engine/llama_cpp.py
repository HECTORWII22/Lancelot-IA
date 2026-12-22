"""OpenAI-compatible adapter for a local llama.cpp server."""

import os
from urllib.parse import urljoin

import httpx


def upstream_base_url() -> str:
    return os.getenv("LANCELOT_LLAMA_URL", "http://127.0.0.1:8080/v1").rstrip("/")


def upstream_model() -> str:
    return os.getenv("LANCELOT_UPSTREAM_MODEL", "gpt-3.5-turbo")


def public_model_name() -> str:
    return os.getenv("LANCELOT_MODEL_NAME", "lancelot-local")


def chat_completions_url() -> str:
    return urljoin(upstream_base_url() + "/", "chat/completions")


async def check_upstream(timeout: float = 2.0) -> bool:
    """Return whether the configured llama.cpp server responds."""
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(urljoin(upstream_base_url() + "/", "models"))
            return response.is_success
    except httpx.HTTPError:
        return False
