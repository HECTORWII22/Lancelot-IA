"""LANCELOT OpenAI-compatible API for Open WebUI."""

import hmac
import os
from typing import Any

import httpx
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import StreamingResponse

from lancelot.core.prompts import build_messages
from lancelot.engine.llama_cpp import (
    chat_completions_url,
    check_upstream,
    public_model_name,
    upstream_model,
)

app = FastAPI(
    title="LANCELOT AI API",
    version="2.0.0",
    description="OpenAI-compatible local API for LANCELOT AI.",
)


def _authorize(authorization: str | None, x_api_key: str | None) -> None:
    expected = os.getenv("LANCELOT_API_KEY")
    if not expected:
        return  # Safe for the default loopback-only development setup.
    supplied = x_api_key or ""
    if authorization and authorization.lower().startswith("bearer "):
        supplied = authorization[7:].strip()
    if not hmac.compare_digest(supplied, expected):
        raise HTTPException(status_code=401, detail="API key no válida")


@app.get("/")
async def root() -> dict[str, str]:
    return {"name": "LANCELOT AI", "version": "2.0.0", "docs": "/docs"}


@app.get("/health")
async def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "service": "lancelot-api",
        "inference_configured": True,
        "inference_available": await check_upstream(),
    }


@app.get("/v1/models")
async def models(
    authorization: str | None = Header(default=None),
    x_api_key: str | None = Header(default=None),
) -> dict[str, Any]:
    _authorize(authorization, x_api_key)
    return {
        "object": "list",
        "data": [
            {
                "id": public_model_name(),
                "object": "model",
                "created": 0,
                "owned_by": "rehj-company",
            }
        ],
    }


@app.post("/v1/chat/completions")
async def chat_completions(
    body: dict[str, Any],
    authorization: str | None = Header(default=None),
    x_api_key: str | None = Header(default=None),
):
    _authorize(authorization, x_api_key)

    messages = body.get("messages")
    if not isinstance(messages, list) or not messages:
        raise HTTPException(status_code=400, detail="Se requiere una lista messages no vacía")

    try:
        prepared_messages = build_messages(messages)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    payload = dict(body)
    payload["messages"] = prepared_messages
    payload["model"] = upstream_model()

    # The browser-facing model name is LANCELOT's identity, not the upstream alias.
    streaming = bool(payload.get("stream", False))

    if streaming:
        client = httpx.AsyncClient(timeout=None)
        try:
            request = client.build_request(
                "POST", chat_completions_url(), json=payload
            )
            upstream = await client.send(request, stream=True)
        except httpx.HTTPError as exc:
            await client.aclose()
            raise HTTPException(
                status_code=503,
                detail="No se pudo conectar con llama.cpp. Comprueba que el servidor esté activo.",
            ) from exc

        if upstream.is_error:
            detail = (await upstream.aread()).decode("utf-8", errors="replace")
            status = upstream.status_code
            await upstream.aclose()
            await client.aclose()
            raise HTTPException(status_code=502, detail=detail[:2000])

        async def relay():
            try:
                async for chunk in upstream.aiter_bytes():
                    yield chunk
            finally:
                await upstream.aclose()
                await client.aclose()

        return StreamingResponse(
            relay(),
            media_type=upstream.headers.get(
                "content-type", "text/event-stream"
            ),
        )

    try:
        async with httpx.AsyncClient(timeout=300.0) as client:
            upstream = await client.post(chat_completions_url(), json=payload)
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=503,
            detail="No se pudo conectar con llama.cpp. Comprueba que el servidor esté activo.",
        ) from exc

    if upstream.is_error:
        raise HTTPException(status_code=502, detail=upstream.text[:2000])

    result = upstream.json()
    # Expose LANCELOT's public model identifier to Open WebUI.
    result["model"] = public_model_name()
    return result
