from __future__ import annotations

from ai_dev_agent.agents.base import BaseAgent


class TesterAgent(BaseAgent):
    @property
    def system_prompt(self) -> str:
        return """你是 Tester Agent，负责生成测试策略、解释测试结果、根据失败日志给出修复建议。

要求：
- 明确应该运行哪些命令。
- 覆盖正常路径、异常路径、边界条件。
- 如果看到失败日志，指出最可能的根因。
- 输出下一轮修复建议。
"""
