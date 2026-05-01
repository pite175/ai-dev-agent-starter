from __future__ import annotations

from pathlib import Path

import click
from rich.console import Console
from rich.panel import Panel

from ai_dev_agent.core.config import load_settings
from ai_dev_agent.orchestrator import AgentOrchestrator


console = Console()


@click.group()
def cli() -> None:
    """AI Dev Agent command line interface."""


@cli.command()
@click.option("--task", required=True, help="Development task for the multi-agent workflow.")
@click.option("--mode", type=click.Choice(["mock", "api"]), default=None, help="Override AI_AGENT_MODE.")
@click.option("--repo-root", default=".", help="Repository root path.")
def run(task: str, mode: str | None, repo_root: str) -> None:
    settings = load_settings()
    if mode is not None:
        settings = settings.__class__(
            mode=mode,
            base_url=settings.base_url,
            api_key=settings.api_key,
            model=settings.model,
            max_file_chars=settings.max_file_chars,
            max_repair_rounds=settings.max_repair_rounds,
        )

    orchestrator = AgentOrchestrator(repo_root=Path(repo_root).resolve(), settings=settings)
    report_path = orchestrator.run(task=task, mode=settings.mode)

    console.print(
        Panel.fit(
            f"Agent run completed.\nReport: [bold]{report_path}[/bold]",
            title="AI Dev Agent",
        )
    )


@cli.command()
def doctor() -> None:
    """Check local environment."""
    settings = load_settings()
    console.print("[bold]AI Dev Agent environment[/bold]")
    console.print(f"- mode: {settings.mode}")
    console.print(f"- base_url: {settings.base_url}")
    console.print(f"- model: {settings.model}")
    console.print(f"- api_key configured: {bool(settings.api_key)}")


if __name__ == "__main__":
    cli()
