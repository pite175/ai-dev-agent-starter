from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, Field


AgentName = Literal["planner", "coder", "tester", "reviewer", "doc"]


class AgentMessage(BaseModel):
    agent: AgentName
    role: Literal["system", "user", "assistant"]
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class AgentResult(BaseModel):
    agent: AgentName
    success: bool = True
    summary: str
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class TaskContext(BaseModel):
    task: str
    repo_root: Path
    run_dir: Path
    created_at: datetime = Field(default_factory=datetime.utcnow)
    mode: Literal["mock", "api"] = "mock"
    max_file_chars: int = 12000


class FileSnapshot(BaseModel):
    path: str
    language: str = "text"
    content: str


class TestResult(BaseModel):
    success: bool
    command: str
    return_code: int
    stdout: str
    stderr: str
