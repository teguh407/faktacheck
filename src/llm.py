"""Thin wrapper around the OpenAI-compatible MiMo client."""
from __future__ import annotations

from typing import Any

from openai import OpenAI

from .config import settings


def get_client() -> OpenAI:
    return OpenAI(
        api_key=settings.mimo_api_key or "no-key",
        base_url=settings.mimo_base_url,
    )


def chat(
    messages: list[dict[str, str]],
    *,
    model: str | None = None,
    temperature: float = 0.2,
    response_format: dict[str, Any] | None = None,
) -> str:
    client = get_client()
    kwargs: dict[str, Any] = {
        "model": model or settings.mimo_model,
        "messages": messages,
        "temperature": temperature,
    }
    if response_format is not None:
        kwargs["response_format"] = response_format
    resp = client.chat.completions.create(**kwargs)
    return resp.choices[0].message.content or ""
