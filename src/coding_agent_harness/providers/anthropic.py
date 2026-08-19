from typing import Any

from coding_agent_harness.providers.base import LLMProvider
from coding_agent_harness.types import AssistantMessage


class ClaudeProvider(LLMProvider):
    """Extension point for a future Anthropic/Claude API implementation."""

    def chat(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]
    ) -> AssistantMessage:
        raise NotImplementedError("ClaudeProvider is reserved for a future release.")

