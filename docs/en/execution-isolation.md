# 📦 Execution, Sandboxes & Isolation

> How do we run trials reproducibly without the environment contaminating results?

- **[BrowserGym](https://arxiv.org/abs/2412.05467)** · `Framework` · 2024
  *The BrowserGym Ecosystem for Web Agent Research*
  A unified gym-like environment with well-defined observation and action spaces, plus AgentLab for agent creation, testing and analysis, built explicitly to fix fragmentation and inconsistent evaluation methodology across web-agent benchmarks. Demonstrates the payoff with the first large-scale multi-benchmark run: 6 LLMs across 6 benchmarks under one harness.
- **[OpenHands](https://arxiv.org/abs/2407.16741)** · `Framework` · 2024 · ICLR 2025
  *OpenHands: An Open Platform for AI Software Developers as Generalist Agents*
  A platform (formerly OpenDevin) where agents act like a human developer — writing code, driving a command line, browsing the web — with sandboxed execution, multi-agent coordination and built-in evaluation benchmarks. Evaluates agents on 15 challenging tasks spanning software engineering and web browsing, and is widely reused as the agent scaffold in benchmark comparisons.
- **[AgentProbe](https://github.com/chhayankjain/agentprobe-toolkit)** · `Tool`
  Python fault-injection testing for the tool-failure path of an agent harness, which happy-path evals rarely exercise. It wraps tools with deterministic failures or substituted responses, records call evidence, and fails tests when a required fault scenario never fired or a user-defined assertion fails, so an agent that skips the tool cannot pass silently.
- **[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)** · `Framework`
  UK AI Security Institute's eval framework with native support for evaluating external agents (Claude Code, Codex CLI) as black-box targets, plus built-in bash/python/web browsing tools. Built for safety-grade rigor; the right foundation for harness-level eval infrastructure.

---

[← Back to index](../../README.md) · [简体中文](../zh/execution-isolation.md)
