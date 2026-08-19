import argparse
import os
from pathlib import Path

from coding_agent_harness.agent import AgentLoop
from coding_agent_harness.providers import OllamaProvider
from coding_agent_harness.tools import ToolRegistry
from coding_agent_harness.verification import VerificationLoop


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a local coding agent")
    parser.add_argument("task", help="Coding task for the agent")
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--model", default=os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b"))
    parser.add_argument("--host", default=os.getenv("OLLAMA_HOST", "http://localhost:11434"))
    parser.add_argument("--max-steps", type=int, default=20)
    parser.add_argument("--max-repairs", type=int, default=2)
    parser.add_argument("--verify-command", default="pytest -q")
    parser.add_argument("--no-verify", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    tools = ToolRegistry(args.workspace)
    provider = OllamaProvider(model=args.model, host=args.host)
    agent = AgentLoop(provider, tools, max_steps=args.max_steps)

    if args.no_verify:
        print(agent.run(args.task))
        return 0

    result = VerificationLoop(
        agent, tools, command=args.verify_command, max_repairs=args.max_repairs
    ).run(args.task)
    print(result.summary)
    print(f"\nVerification ({'passed' if result.success else 'failed'}):")
    print(result.verification_output)
    return 0 if result.success else 1


if __name__ == "__main__":
    raise SystemExit(main())

