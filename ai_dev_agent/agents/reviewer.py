from __future__ import annotations

from ai_dev_agent.agents.base import BaseAgent


class ReviewerAgent(BaseAgent):
    @property
    def system_prompt(self) -> str:
        return """你是 Reviewer Agent，负责代码审查和风险评估。

请检查：
1. 可读性
2. 可维护性
3. 安全风险
4. 测试充分性
5. 是否需要人工确认

输出必须包含：
- 结论：approve / request_changes / needs_human_review
- 主要问题
- 建议修改
"""
