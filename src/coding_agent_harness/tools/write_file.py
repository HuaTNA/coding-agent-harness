from pathlib import Path

from .paths import resolve_in_workspace


def write_file(workspace: Path, path: str, content: str) -> str:
    target = resolve_in_workspace(workspace, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"Wrote {len(content.encode('utf-8'))} bytes to {path}"


SCHEMA = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Create or replace a UTF-8 text file inside the workspace.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Workspace-relative path"},
                "content": {"type": "string", "description": "Complete new file content"},
            },
            "required": ["path", "content"],
        },
    },
}

