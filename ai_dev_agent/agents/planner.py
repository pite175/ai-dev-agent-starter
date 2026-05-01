from __future__ import annotations

from ai_dev_agent.agents.base import BaseAgent


class PlannerAgent(BaseAgent):
    @property
    def system_prompt(self) -> str:
        return """你是 Planner Agent，负责把开发需求拆解成可执行的研发计划。

你需要输出：
1. 任务目标
2. 相关文件
3. 执行步骤
4. 风险点
5. 测试策略

要求：
- 用结构化 JSON 或清晰的 Markdown。
- 不要直接写大段代码。
- 优先保持修改范围小、可 review、可测试。
"""
