from __future__ import annotations

import subprocess
from pathlib import Path

from ai_dev_agent.core.models import TestResult


def run_pytest(repo_root: Path) -> TestResult:
    command = "pytest -q"
    completed = subprocess.run(
        command,
        cwd=repo_root,
        shell=True,
        capture_output=True,
        text=True,
        timeout=120,
    )
    return TestResult(
        success=completed.returncode == 0,
        command=command,
        return_code=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
    )
