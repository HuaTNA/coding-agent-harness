from abc import ABC, abstractmethod
from typing import Any

from coding_agent_harness.types import AssistantMessage


class LLMProvider(ABC):
    """Provider boundary used by the agent loop."""

    @abstractmethod
    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]],
    ) -> AssistantMessage:
        """Return one assistant response, optionally containing tool calls."""

