"""Base agent class — every FaktaCheck agent inherits from this."""
from __future__ import annotations

import json
from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, ValidationError

from ..llm import chat


class BaseAgent(ABC):
    name: str = "base"
    system_prompt: str = ""
    output_model: type[BaseModel] | None = None
    temperature: float = 0.2

    @abstractmethod
    def build_user_prompt(self, **kwargs: Any) -> str: ...

    def run(self, **kwargs: Any) -> BaseModel | str:
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": self.build_user_prompt(**kwargs)},
        ]
        raw = chat(
            messages,
            temperature=self.temperature,
            response_format={"type": "json_object"} if self.output_model else None,
        )
        if not self.output_model:
            return raw
        try:
            data = json.loads(raw)
            return self.output_model.model_validate(data)
        except (json.JSONDecodeError, ValidationError) as exc:
            raise RuntimeError(f"{self.name} returned invalid JSON: {exc}\n---\n{raw}") from exc
