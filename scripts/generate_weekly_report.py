from __future__ import annotations

from datetime import datetime
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "runs" / "weekly"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    completed = subprocess.run(
        "pytest -q",
        cwd=ROOT,
        shell=True,
        capture_output=True,
        text=True,
        timeout=120,
    )

    report = REPORT_DIR / f"weekly-report-{datetime.utcnow().strftime('%Y%m%d')}.md"
    report.write_text(
        "\n".join(
            [
                "# Weekly AI Dev Agent Report",
                "",
                f"- Generated at: {datetime.utcnow().isoformat()}Z",
                f"- Test success: {completed.returncode == 0}",
                f"- Return code: {completed.returncode}",
                "",
                "## Test stdout",
                "",
                "```text",
                completed.stdout.strip() or "(empty)",
                "```",
                "",
                "## Test stderr",
                "",
                "```text",
                completed.stderr.strip() or "(empty)",
                "```",
                "",
                "## Next Agent Tasks",
                "",
                "- 分析最近失败测试并生成修复建议。",
                "- 检查 README 和 docs 是否与代码保持一致。",
                "- 总结本周自动化研发流程中的高频问题。",
            ]
        ),
        encoding="utf-8",
    )
    print(f"Generated {report}")


if __name__ == "__main__":
    main()
