import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

from .read_file import SCHEMA as READ_FILE_SCHEMA
from .read_file import read_file
from .run_command import SCHEMA as RUN_COMMAND_SCHEMA
from .run_command import run_command
from .write_file import SCHEMA as WRITE_FILE_SCHEMA
from .write_file import write_file


class ToolRegistry:
    def __init__(self, workspace: Path) -> None:
        self.workspace = workspace.resolve()
        self.workspace.mkdir(parents=True, exist_ok=True)
        self._tools: dict[str, Callable[..., str]] = {
            "read_file": read_file,
            "write_file": write_file,
            "run_command": run_command,
        }
        self.schemas = [READ_FILE_SCHEMA, WRITE_FILE_SCHEMA, RUN_COMMAND_SCHEMA]

    def execute(self, name: str, arguments: dict[str, Any]) -> str:
        tool = self._tools.get(name)
        if tool is None:
            return json.dumps({"error": f"Unknown tool: {name}"})
        try:
            return tool(self.workspace, **arguments)
        except (OSError, TypeError, UnicodeError, ValueError) as exc:
            return json.dumps({"error": f"{type(exc).__name__}: {exc}"})
