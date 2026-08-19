from dataclasses import dataclass

from coding_agent_harness.agent import AgentLoop
from coding_agent_harness.tools import ToolRegistry


@dataclass(frozen=True)
class VerificationResult:
    success: bool
    attempts: int
    summary: str
    verification_output: str


class VerificationLoop:
    def __init__(
        self,
        agent: AgentLoop,
        tools: ToolRegistry,
        command: str = "pytest -q",
        max_repairs: int = 2,
    ) -> None:
        self.agent = agent
        self.tools = tools
        self.command = command
        self.max_repairs = max_repairs

    def run(self, task: str) -> VerificationResult:
        summary = self.agent.run(task)
        for attempt in range(self.max_repairs + 1):
            output = self.tools.execute("run_command", {"command": self.command})
            if output.startswith("exit_code=0\n"):
                return VerificationResult(True, attempt + 1, summary, output)
            if attempt == self.max_repairs:
                return VerificationResult(False, attempt + 1, summary, output)
            summary = self.agent.run(
                "The verification command failed after your previous work. Fix the problem, then "
                f"run relevant tests.\n\nCommand: {self.command}\nOutput:\n{output}"
            )
        raise AssertionError("unreachable")
