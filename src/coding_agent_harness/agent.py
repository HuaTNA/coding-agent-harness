import json
from typing import Any

from coding_agent_harness.providers.base import LLMProvider
from coding_agent_harness.tools import ToolRegistry

SYSTEM_PROMPT = """You are a careful coding agent working in one workspace.
Use tools to inspect and edit the project. Keep changes focused. Run relevant tests before finishing.
Paths passed to file tools must be relative to the workspace. When the task is complete, respond with
a concise summary and do not call another tool."""


class AgentLoop:
    def __init__(self, provider: LLMProvider, tools: ToolRegistry, max_steps: int = 20) -> None:
        self.provider = provider
        self.tools = tools
        self.max_steps = max_steps

    def run(self, task: str) -> str:
        messages: list[dict[str, Any]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": task},
        ]
        for _ in range(self.max_steps):
            response = self.provider.chat(messages, self.tools.schemas)
            assistant: dict[str, Any] = {"role": "assistant", "content": response.content}
            if response.tool_calls:
                assistant["tool_calls"] = [
                    {"function": {"name": call.name, "arguments": call.arguments}}
                    for call in response.tool_calls
                ]
            messages.append(assistant)
            if not response.tool_calls:
                return response.content

            for call in response.tool_calls:
                result = self.tools.execute(call.name, call.arguments)
                messages.append(
                    {
                        "role": "tool",
                        "tool_name": call.name,
                        "content": result if isinstance(result, str) else json.dumps(result),
                    }
                )
        raise RuntimeError(f"Agent exceeded the {self.max_steps}-step limit")

