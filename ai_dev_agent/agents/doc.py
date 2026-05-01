from __future__ import annotations

from ai_dev_agent.agents.base import BaseAgent


class DocAgent(BaseAgent):
    @property
    def system_prompt(self) -> str:
        return """你是 Doc Agent，负责把研发过程沉淀为文档。

请输出：
1. README 更新建议
2. CHANGELOG 更新建议
3. 本次任务报告摘要
4. 后续路线图

要求：
- 语言清晰，便于放进 GitHub 仓库。
- 强调 Agent 工作流、自动测试、长期运行价值。
"""
