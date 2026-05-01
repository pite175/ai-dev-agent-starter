# Token Plan Pitch

## 项目名称

AI Dev Agent Starter：多 Agent 自动化研发助手

## 项目解决的痛点

个人开发者和小团队在日常开发中，会反复遇到以下低效问题：

1. 新需求需要先理解旧代码和模块依赖。
2. 修改代码后需要补充测试，但手写测试耗时。
3. CI 报错后需要阅读日志、定位根因。
4. README、CHANGELOG、接口说明经常滞后。
5. Code Review 需要消耗大量注意力检查边界条件和可维护性。

本项目希望用 Agent 工作流把这些重复性工程任务自动化，同时保留人工复核。

## Agent 工作流

系统包含五类 Agent：

- Planner Agent：需求理解和任务拆解。
- Coder Agent：代码修改建议和 patch 生成。
- Tester Agent：自动测试执行和失败分析。
- Reviewer Agent：代码审查和风险评估。
- Doc Agent：文档更新和任务报告生成。

## 为什么需要较高 token 额度

这个项目不是单轮问答，而是长上下文、多 Agent、多轮推理工作流。一次任务通常需要读取：

- README
- 项目目录结构
- 源代码文件
- 测试文件
- pytest 输出
- 历史运行报告
- 文档和 changelog

每个 Agent 都需要基于前一个 Agent 的输出继续推理，因此 token 消耗会随着项目规模和任务复杂度增长。

## 后续计划

1. 接入 GitHub Issues，自动分析 issue 并生成修复计划。
2. 接入 Pull Request，自动生成 PR 描述和 Review checklist。
3. 接入 CI 日志，自动定位失败原因。
4. 增加真实代码 patch 应用能力。
5. 支持 RAG 检索大型代码仓库上下文。
6. 生成每周研发效率报告。
