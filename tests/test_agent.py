from pathlib import Path
from typing import Any

from coding_agent_harness.agent import AgentLoop
from coding_agent_harness.providers.base import LLMProvider
from coding_agent_harness.tools import ToolRegistry
from coding_agent_harness.types import AssistantMessage, ToolCall


class FakeProvider(LLMProvider):
    def __init__(self) -> None:
        self.turn = 0

    def chat(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]
    ) -> AssistantMessage:
        self.turn += 1
        if self.turn == 1:
            return AssistantMessage(tool_calls=[ToolCall("write_file", {"path": "done.txt", "content": "yes"})])
        assert messages[-1]["role"] == "tool"
        return AssistantMessage(content="Done")


def test_agent_executes_tool_then_finishes(tmp_path: Path) -> None:
    result = AgentLoop(FakeProvider(), ToolRegistry(tmp_path)).run("Create a marker")
    assert result == "Done"
    assert (tmp_path / "done.txt").read_text() == "yes"

