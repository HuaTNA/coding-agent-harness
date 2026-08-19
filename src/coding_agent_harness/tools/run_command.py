import subprocess
from pathlib import Path


def run_command(workspace: Path, command: str, timeout: int = 60) -> str:
    try:
        result = subprocess.run(
            command,
            cwd=workspace.resolve(),
            shell=True,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return f"Command timed out after {timeout}s\n{exc.stdout or ''}\n{exc.stderr or ''}".strip()
    output = f"exit_code={result.returncode}\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    return output[-20_000:]


SCHEMA = {
    "type": "function",
    "function": {
        "name": "run_command",
        "description": "Run a shell command from the workspace and return exit code and output.",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {"type": "string"},
                "timeout": {"type": "integer", "minimum": 1, "maximum": 300},
            },
            "required": ["command"],
        },
    },
}
