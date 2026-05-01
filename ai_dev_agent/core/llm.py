from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Protocol

import requests


class LLMClient(Protocol):
    def complete(self, system: str, user: str) -> str:
        ...


@dataclass
class MockLLM:
    """Deterministic mock client for demos and CI.

    It intentionally returns practical, structured outputs so the project can be
    shown without spending API credits.
    """

    def complete(self, system: str, user: str) -> str:
        lower = (system + "\n" + user).lower()

        if "planner" in lower:
            return json.dumps(
                {
                    "summary": "将需求拆成代码、测试、审查、文档四个阶段。",
                    "steps": [
                        "扫描项目结构并识别相关模块",
                        "生成最小代码修改方案",
                        "补充 pytest 测试覆盖正常路径和异常路径",
                        "运行测试并收集日志",
                        "审查代码质量并输出文档更新建议",
                    ],
                    "likely_files": [
                        "src/sample_app/calculator.py",
                        "tests/test_calculator.py",
                        "docs/agent_report.md",
                        "CHANGELOG.md",
                    ],
                    "risk": "自动修改代码需要人工复核后再合并。",
                },
                ensure_ascii=False,
                indent=2,
            )

        if "coder" in lower:
            return """建议代码变更：

1. 在 `src/sample_app/calculator.py` 中新增 `safe_divide(a, b)`。
2. 当除数为 0 时抛出 `ValueError("division by zero is not allowed")`。
3. 在 `tests/test_calculator.py` 中增加正常除法和除零异常测试。
4. 不直接覆盖业务文件，先输出 patch，等待人工 review。

示例 patch:

```diff
+def safe_divide(a: float, b: float) -> float:
+    if b == 0:
+        raise ValueError("division by zero is not allowed")
+    return a / b
```
"""

        if "tester" in lower:
            return """测试计划：

- 运行 `pytest -q`
- 覆盖 add/subtract/multiply 的回归测试
- 覆盖 safe_divide 的正常路径
- 覆盖 safe_divide 的除零异常路径
- 如果失败，将 stderr 和失败用例交给 Coder Agent 进行下一轮修复
"""

        if "reviewer" in lower:
            return """代码审查结论：

- 修改范围较小，适合人工 review 后合并。
- 除零异常需要明确错误消息，便于调用方定位。
- 建议保留类型标注，提升可维护性。
- 建议 README 中加入运行方式和示例任务，方便评审复现。
"""

        if "doc" in lower:
            return """文档更新建议：

- 在 README 中新增“Agent 工作流说明”。
- 在 docs/agent_report.md 中记录本次任务目标、执行步骤、测试结果和后续计划。
- 在 CHANGELOG.md 中记录新增自动化研发 Agent Demo。
"""

        return "Mock response: no specialized behavior matched."


@dataclass
class OpenAICompatibleClient:
    base_url: str
    api_key: str
    model: str

    def complete(self, system: str, user: str) -> str:
        if not self.api_key:
            raise RuntimeError("AI_API_KEY is required when using api mode.")

        url = self.base_url.rstrip("/") + "/chat/completions"
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.2,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        response = requests.post(url, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]


def build_llm(mode: str, base_url: str, api_key: str, model: str) -> LLMClient:
    if mode == "api":
        return OpenAICompatibleClient(base_url=base_url, api_key=api_key, model=model)
    return MockLLM()
