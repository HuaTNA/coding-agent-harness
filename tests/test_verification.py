import shlex
import sys
from pathlib import Path

from coding_agent_harness.tools import ToolRegistry
from coding_agent_harness.verification import VerificationLoop


class FakeAgent:
    def __init__(self) -> None:
        self.calls = 0

    def run(self, task: str) -> str:
        self.calls += 1
        return "finished"


def test_verification_passes_without_repair(tmp_path: Path) -> None:
    agent = FakeAgent()
    result = VerificationLoop(
        agent,  # type: ignore[arg-type]
        ToolRegistry(tmp_path),
        command=f"{shlex.quote(sys.executable)} -c 'raise SystemExit(0)'",
    ).run("task")
    assert result.success
    assert result.attempts == 1
    assert agent.calls == 1
