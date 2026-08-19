import json
import urllib.error
import urllib.request
from typing import Any

from coding_agent_harness.providers.base import LLMProvider
from coding_agent_harness.types import AssistantMessage, ToolCall


class OllamaProvider(LLMProvider):
    def __init__(
        self,
        model: str = "qwen2.5-coder:7b",
        host: str = "http://localhost:11434",
        timeout: float = 120.0,
    ) -> None:
        self.model = model
        self.host = host.rstrip("/")
        self.timeout = timeout

    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]],
    ) -> AssistantMessage:
        body = json.dumps(
            {"model": self.model, "messages": messages, "tools": tools, "stream": False}
        ).encode()
        request = urllib.request.Request(
            f"{self.host}/api/chat",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                payload = json.load(response)
        except urllib.error.URLError as exc:
            raise RuntimeError(
                f"Could not reach Ollama at {self.host}. Start Ollama and pull {self.model!r}."
            ) from exc

        message = payload.get("message", {})
        calls = []
        for item in message.get("tool_calls", []):
            function = item.get("function", {})
            arguments = function.get("arguments", {})
            if isinstance(arguments, str):
                arguments = json.loads(arguments)
            calls.append(ToolCall(name=function.get("name", ""), arguments=arguments))
        return AssistantMessage(content=message.get("content", ""), tool_calls=calls)

