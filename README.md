# AI Dev Agent Starter

一个可上传到 GitHub 的 **多 Agent 自动化研发助手**模板项目，覆盖：

- 需求拆解：Planner Agent
- 代码修改：Coder Agent
- 代码审查：Reviewer Agent
- 自动测试：Tester Agent
- 文档维护：Doc Agent
- 长期运行：GitHub Actions 定时生成周报 / 维护日志

它适合作为申请 token 赠送计划时的展示项目：能说明你在做一个“Agent + 代码 + 自动测试 + 文档 + 长期运行”的真实工作流，而不是一次性聊天 Demo。

---

## 1. 项目核心思路

用户输入一个开发任务，例如：

> 给 `src/sample_app/calculator.py` 增加除法功能，并补充测试和 README 文档。

系统会自动执行以下流程：

```text
用户需求
  ↓
Planner Agent：拆解任务、判断需要修改哪些文件
  ↓
Coder Agent：基于代码上下文生成修改补丁或文件内容
  ↓
Tester Agent：运行 pytest，收集错误日志
  ↓
Reviewer Agent：审查代码质量、安全性、可维护性
  ↓
Doc Agent：更新 README / CHANGELOG / docs
  ↓
输出运行日志、测试结果、任务报告
```

默认提供一个 `mock` 模式，不需要真实大模型 API 也能跑通完整流程；配置环境变量后可切换到 OpenAI-compatible API。

---

## 2. 快速开始

### 2.1 安装

```bash
git clone https://github.com/your-name/ai-dev-agent-starter.git
cd ai-dev-agent-starter

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### 2.2 本地跑通 Demo

```bash
python -m ai_dev_agent.cli run \
  --task "给 sample_app 增加安全除法函数，并补充测试与文档" \
  --mode mock
```

运行结束后你会看到：

- `runs/<timestamp>/trace.jsonl`：多 Agent 执行日志
- `runs/<timestamp>/report.md`：任务报告
- pytest 测试结果
- 自动生成的文档更新建议

### 2.3 运行测试

```bash
pytest -q
```

---

## 3. 使用真实模型

本项目支持 OpenAI-compatible Chat Completions 接口。配置：

```bash
cp .env.example .env
```

填写：

```bash
AI_AGENT_MODE=api
AI_BASE_URL=https://api.openai.com/v1
AI_API_KEY=你的_API_Key
AI_MODEL=gpt-4.1-mini
```

然后运行：

```bash
python -m ai_dev_agent.cli run \
  --task "重构 calculator 模块，增加异常处理、测试与文档" \
  --mode api
```

> 如果你使用其他兼容 OpenAI 格式的平台，通常只需要替换 `AI_BASE_URL`、`AI_API_KEY` 和 `AI_MODEL`。

---

## 4. GitHub Actions 长期运行

项目内置两个 workflow：

1. `.github/workflows/ci.yml`  
   每次 push / PR 自动运行测试。

2. `.github/workflows/weekly-agent-report.yml`  
   每周自动生成 Agent 运行报告，模拟长期维护和持续消耗场景。

这能向评审证明：项目不是一次性 Demo，而是可以长期运行的研发自动化系统。

---

## 5. 适合提交给 token 计划的描述

你可以在申请表中这样描述：

> 我构建了一个面向个人开发者和小型团队的多 Agent 自动化研发助手，目标是把需求分析、代码生成、代码审查、自动测试和文档维护串成完整的 AI 驱动研发流水线。系统包含 Planner、Coder、Tester、Reviewer、Doc 五类 Agent。每次任务会读取项目结构、相关代码、测试文件和历史运行日志，经过多轮规划、代码修改、测试反馈和审查后输出最终报告。  
>
> 该项目解决的核心痛点是：个人或小团队在开发过程中需要大量重复完成代码理解、测试补全、文档维护、错误日志分析等工作，这些任务消耗时间且容易遗漏。通过 Agent 工作流，可以将这些任务自动化，并保留人工复核闭环。  
>
> 项目对 token 的需求较高，因为每次任务都需要读取代码上下文、测试日志和文档内容，并由多个 Agent 进行多轮推理与互相审查。未来会继续扩展 GitHub Issue 自动分析、PR 自动生成、CI 日志诊断、代码规范检查和项目周报生成。

---

## 6. 目录结构

```text
ai-dev-agent-starter/
├── ai_dev_agent/
│   ├── agents/
│   ├── core/
│   ├── tools/
│   └── cli.py
├── src/sample_app/
├── tests/
├── docs/
├── scripts/
├── .github/workflows/
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## 7. 注意

这个仓库是一个可运行的 Starter。为了安全，默认不会真的自动覆盖业务代码，而是输出 patch 和建议报告。你可以在人工 review 后再合并。
