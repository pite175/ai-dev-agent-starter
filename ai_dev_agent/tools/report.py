from __future__ import annotations

from pathlib import Path

from ai_dev_agent.core.models import AgentResult, TestResult, TaskContext


def write_report(
    ctx: TaskContext,
    results: list[AgentResult],
    test_result: TestResult,
) -> Path:
    report_path = ctx.run_dir / "report.md"

    sections: list[str] = [
        "# AI Dev Agent Run Report",
        "",
        f"- Task: {ctx.task}",
        f"- Mode: {ctx.mode}",
        f"- Created at: {ctx.created_at.isoformat()}Z",
        "",
        "## Test Result",
        "",
        f"- Command: `{test_result.command}`",
        f"- Success: `{test_result.success}`",
        f"- Return code: `{test_result.return_code}`",
        "",
        "### stdout",
        "",
        "```text",
        test_result.stdout.strip() or "(empty)",
        "```",
        "",
        "### stderr",
        "",
        "```text",
        test_result.stderr.strip() or "(empty)",
        "```",
        "",
    ]

    for result in results:
        sections.extend(
            [
                f"## {result.agent.title()} Agent",
                "",
                f"- Success: `{result.success}`",
                f"- Summary: {result.summary}",
                "",
                result.content,
                "",
            ]
        )

    report_path.write_text("\n".join(sections), encoding="utf-8")
    return report_path
