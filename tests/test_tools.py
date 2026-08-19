import shlex
import sys
from pathlib import Path

from coding_agent_harness.tools import ToolRegistry


def test_read_write_and_workspace_boundary(tmp_path: Path) -> None:
    tools = ToolRegistry(tmp_path)
    assert "Wrote" in tools.execute("write_file", {"path": "src/hello.txt", "content": "hi"})
    assert tools.execute("read_file", {"path": "src/hello.txt"}) == "hi"
    assert "escapes workspace" in tools.execute("read_file", {"path": "../secret"})


def test_run_command(tmp_path: Path) -> None:
    output = ToolRegistry(tmp_path).execute(
        "run_command", {"command": f"{shlex.quote(sys.executable)} -c 'print(2 + 2)'"}
    )
    assert "exit_code=0" in output
    assert "4" in output
