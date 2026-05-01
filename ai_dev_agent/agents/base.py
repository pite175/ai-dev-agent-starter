from __future__ import annotations

from dataclasses import dataclass

from ai_dev_agent.core.llm import LLMClient
from ai_dev_agent.core.models import AgentName, AgentResult, TaskContext


@dataclass
class BaseAgent:
    name: AgentName
    llm: LLMClient

    @property
    def system_prompt(self) -> str:
        raise NotImplementedError

    def run(self, ctx: TaskContext, user_prompt: str) -> AgentResult:
        content = self.llm.complete(system=self.system_prompt, user=user_prompt)
        return AgentResult(
            agent=self.name,
            success=True,
            summary=f"{self.name} completed",
            content=content,
        )
