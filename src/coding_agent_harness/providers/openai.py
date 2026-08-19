from typing import Any

from coding_agent_harness.providers.base import LLMProvider
from coding_agent_harness.types import AssistantMessage


class OpenAIProvider(LLMProvider):
    """Extension point for a future OpenAI API implementation."""

    def chat(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]
    ) -> AssistantMessage:
        raise NotImplementedError("OpenAIProvider is reserved for a future release.")

