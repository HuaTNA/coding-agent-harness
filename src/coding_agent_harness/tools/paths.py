from pathlib import Path


def resolve_in_workspace(workspace: Path, requested: str) -> Path:
    root = workspace.resolve()
    candidate = (root / requested).resolve()
    if not candidate.is_relative_to(root):
        raise ValueError(f"Path escapes workspace: {requested}")
    return candidate

