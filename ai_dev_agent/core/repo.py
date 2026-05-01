from __future__ import annotations

from pathlib import Path

from ai_dev_agent.core.models import FileSnapshot


IGNORE_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    "runs",
    "dist",
    "build",
    ".mypy_cache",
    ".ruff_cache",
}

TEXT_EXTENSIONS = {
    ".py": "python",
    ".md": "markdown",
    ".txt": "text",
    ".toml": "toml",
    ".yml": "yaml",
    ".yaml": "yaml",
    ".json": "json",
}


def iter_project_files(repo_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in repo_root.rglob("*"):
        if path.is_dir():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_EXTENSIONS:
            files.append(path)
    return sorted(files)


def read_relevant_files(repo_root: Path, max_chars: int = 12000) -> list[FileSnapshot]:
    snapshots: list[FileSnapshot] = []
    used = 0

    priority_names = {
        "README.md",
        "pyproject.toml",
        "requirements.txt",
        "calculator.py",
        "test_calculator.py",
    }

    files = iter_project_files(repo_root)
    files = sorted(files, key=lambda p: (p.name not in priority_names, str(p)))

    for path in files:
        rel = path.relative_to(repo_root).as_posix()
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        remaining = max_chars - used
        if remaining <= 0:
            break

        if len(content) > remaining:
            content = content[:remaining] + "\n...[TRUNCATED]..."

        used += len(content)
        snapshots.append(
            FileSnapshot(
                path=rel,
                language=TEXT_EXTENSIONS.get(path.suffix.lower(), "text"),
                content=content,
            )
        )

    return snapshots


def format_snapshots_for_prompt(snapshots: list[FileSnapshot]) -> str:
    blocks: list[str] = []
    for item in snapshots:
        blocks.append(
            f"## File: {item.path}\n"
            f"```{item.language}\n{item.content}\n```"
        )
    return "\n\n".join(blocks)
