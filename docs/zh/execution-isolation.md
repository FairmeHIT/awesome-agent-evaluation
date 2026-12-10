# 📦 执行、沙箱与隔离

> 如何可复现地跑 trial，且不让环境污染结果？

- **[BrowserGym](https://arxiv.org/abs/2412.05467)** · `框架` · 2024
  *The BrowserGym Ecosystem for Web Agent Research*
  统一的类 gym 环境，具有明确定义的观测与动作空间，并配套 AgentLab 用于 Agent 创建、测试与分析；其目标正是解决网页 Agent 基准碎片化与评测口径不一致的问题。用首次大规模多基准实验验证收益：同一套 Harness 下 6 个模型跨 6 个基准对比。
- **[OpenHands](https://arxiv.org/abs/2407.16741)** · `框架` · 2024 · ICLR 2025
  *OpenHands: An Open Platform for AI Software Developers as Generalist Agents*
  原名 OpenDevin 的平台：Agent 像人类开发者那样写代码、操作命令行、浏览网页，并内置沙箱执行、多 Agent 协作与基准评测接入。在涵盖软件工程与网页浏览的 15 个挑战任务上评测 Agent，也常被其他基准复用为 Agent 脚手架。
- **[AgentProbe](https://github.com/chhayankjain/agentprobe-toolkit)** · `工具`
  针对工具失败路径的故障注入测试（happy-path 评测很少覆盖）：包装工具注入确定性失败或替代响应，记录调用证据；所需故障场景未触发或断言失败即判失败，防止“跳过工具也能通过”。
- **[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)** · `框架`
  英国 AI 安全研究所的评测框架，原生支持把外部 Agent（Claude Code、Codex CLI）当黑盒目标评测，内置 bash/python/浏览工具，按安全级严谨性构建。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/execution-isolation.md)
