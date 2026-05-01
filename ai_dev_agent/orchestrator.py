from __future__ import annotations

from datetime import datetime
from pathlib import Path

from ai_dev_agent.agents import CoderAgent, DocAgent, PlannerAgent, ReviewerAgent, TesterAgent
from ai_dev_agent.core.config import Settings
from ai_dev_agent.core.llm import build_llm
from ai_dev_agent.core.logger import RunLogger
from ai_dev_agent.core.models import AgentResult, TaskContext
from ai_dev_agent.core.repo import format_snapshots_for_prompt, read_relevant_files
from ai_dev_agent.tools.report import write_report
from ai_dev_agent.tools.shell import run_pytest


class AgentOrchestrator:
    def __init__(self, repo_root: Path, settings: Settings) -> None:
        self.repo_root = repo_root
        self.settings = settings
        self.llm = build_llm(
            mode=settings.mode,
            base_url=settings.base_url,
            api_key=settings.api_key,
            model=settings.model,
        )

        self.planner = PlannerAgent(name="planner", llm=self.llm)
        self.coder = CoderAgent(name="coder", llm=self.llm)
        self.tester = TesterAgent(name="tester", llm=self.llm)
        self.reviewer = ReviewerAgent(name="reviewer", llm=self.llm)
        self.doc = DocAgent(name="doc", llm=self.llm)

    def run(self, task: str, mode: str | None = None) -> Path:
        actual_mode = mode or self.settings.mode
        timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
        run_dir = self.repo_root / "runs" / timestamp
        ctx = TaskContext(
            task=task,
            repo_root=self.repo_root,
            run_dir=run_dir,
            mode=actual_mode,  # type: ignore[arg-type]
            max_file_chars=self.settings.max_file_chars,
        )

        logger = RunLogger(run_dir)
        logger.log("task_started", {"task": task, "mode": actual_mode})

        snapshots = read_relevant_files(self.repo_root, max_chars=self.settings.max_file_chars)
        repo_context = format_snapshots_for_prompt(snapshots)
        logger.log("repo_context_loaded", {"files": [s.path for s in snapshots]})

        results: list[AgentResult] = []

        planner_prompt = f"用户需求：{task}\n\n代码仓库上下文：\n{repo_context}"
        planner_result = self.planner.run(ctx, planner_prompt)
        results.append(planner_result)
        logger.log("agent_result", planner_result.model_dump())

        coder_prompt = (
            f"用户需求：{task}\n\n"
            f"Planner 输出：\n{planner_result.content}\n\n"
            f"代码仓库上下文：\n{repo_context}"
        )
        coder_result = self.coder.run(ctx, coder_prompt)
        results.append(coder_result)
        logger.log("agent_result", coder_result.model_dump())

        test_result = run_pytest(self.repo_root)
        logger.log("pytest_result", test_result.model_dump())

        tester_prompt = (
            f"用户需求：{task}\n\n"
            f"Coder 输出：\n{coder_result.content}\n\n"
            f"测试命令：{test_result.command}\n"
            f"返回码：{test_result.return_code}\n"
            f"stdout：\n{test_result.stdout}\n"
            f"stderr：\n{test_result.stderr}\n"
        )
        tester_result = self.tester.run(ctx, tester_prompt)
        results.append(tester_result)
        logger.log("agent_result", tester_result.model_dump())

        reviewer_prompt = (
            f"用户需求：{task}\n\n"
            f"Planner 输出：\n{planner_result.content}\n\n"
            f"Coder 输出：\n{coder_result.content}\n\n"
            f"Tester 输出：\n{tester_result.content}\n\n"
            f"测试结果：{test_result.model_dump_json(indent=2)}"
        )
        reviewer_result = self.reviewer.run(ctx, reviewer_prompt)
        results.append(reviewer_result)
        logger.log("agent_result", reviewer_result.model_dump())

        doc_prompt = (
            f"用户需求：{task}\n\n"
            f"Planner 输出：\n{planner_result.content}\n\n"
            f"Coder 输出：\n{coder_result.content}\n\n"
            f"Tester 输出：\n{tester_result.content}\n\n"
            f"Reviewer 输出：\n{reviewer_result.content}\n"
        )
        doc_result = self.doc.run(ctx, doc_prompt)
        results.append(doc_result)
        logger.log("agent_result", doc_result.model_dump())

        report_path = write_report(ctx, results, test_result)
        logger.log("task_finished", {"report_path": str(report_path), "test_success": test_result.success})

        return report_path
