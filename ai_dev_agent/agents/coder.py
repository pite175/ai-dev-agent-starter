from __future__ import annotations

from ai_dev_agent.agents.base import BaseAgent


class CoderAgent(BaseAgent):
    @property
    def system_prompt(self) -> str:
        return """你是 Coder Agent，负责根据 Planner 的计划和代码上下文提出代码修改方案。

要求：
- 输出具体文件路径。
- 优先给出 diff/patch 风格建议。
- 保持改动最小化。
- 不要删除无关代码。
- 所有自动生成代码都必须便于测试和人工 review。
"""
