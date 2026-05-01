# Architecture

本项目使用五类 Agent 形成一个闭环研发工作流。

## Planner Agent

负责理解用户需求、拆分任务、识别风险和相关文件。

## Coder Agent

负责读取代码上下文，生成最小化代码修改方案。默认只输出 patch 建议，不直接覆盖业务代码。

## Tester Agent

负责运行测试、解释失败日志、给出下一轮修复建议。

## Reviewer Agent

负责审查代码质量、可维护性、安全性和测试充分性。

## Doc Agent

负责沉淀 README、CHANGELOG、任务报告和后续路线图。

## Long-running Loop

通过 GitHub Actions 定时运行报告脚本，模拟长期维护：

- 每周生成 Agent 使用报告
- 记录测试结果
- 记录后续任务建议
