# 💸 成本、时延与效率

> 一个结果要花多少时间、token 与金钱？

- **[Cost-Efficient-Harness](https://arxiv.org/abs/2611.12122)** · `论文` · 2026
  *System Optimizations for Cost-Efficient Agent Harnesses*
  系统层 Harness 降本优化（高达 2.6×）
- **[ParetoSaddler](https://arxiv.org/abs/2611.02079)** · `论文` · 2026
  *ParetoSaddler: Pareto-Guided Optimization of Agent Harnesses for Quality and Cost*
  二维质量-成本帕累托优化
- **[Shared-Prompt-KVCache](https://arxiv.org/abs/2612.00909)** · `论文` · 2026
  *Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt*
  实证共享 System Prompt 对 KV 缓存的核心影响
- **[StepKV](https://arxiv.org/abs/2609.22158)** · `论文` · 2026
  *StepKV: Step-Aware KV Cache Compression for LLM Agents*
  按步压缩 Agent KV-Cache
- **[Agentic Plan Caching](https://arxiv.org/abs/2506.14852)** · `论文` · 2025 · NeurIPS 2025
  *Agentic Plan Caching: Test-Time Memory for Fast and Cost-Efficient LLM Agents*
  说明面向聊天机器人的缓存（上下文缓存、语义缓存）为何不适用于 Agent——其输出依赖外部数据与环境上下文；进而提出把"计划"抽取、存储、适配并复用于测试时记忆，以降低时延与成本。这是时延与 Token 指标背后的一种具体机制。
- **[Agentic-ROI](https://arxiv.org/abs/2505.17767)** · `论文` · 2025
  *Position: The Real Barrier to LLM Agent Usability is Agentic ROI*
  智能体投资回报率（含人工监督成本）
- **[Efficient Agents](https://arxiv.org/abs/2508.02694)** · `论文` · 2025
  *Efficient Agents: Building Effective Agents While Reducing Cost*
  系统研究 Agent 系统中的效率—效果权衡：Agent 任务本身需要多少复杂度、新增组件何时才值回成本、开销究竟产生在哪里。它把效率当作 Agent 质量的被测维度，而不是上线后的运维杂项。
- **[KVFlow](https://arxiv.org/abs/2507.07400)** · `论文` · 2025
  *KVFlow: Efficient Prefix Caching for Accelerating LLM-Based Multi-Agent Workflows*
  工作流感知前缀缓存加速

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/efficiency-cost.md)
