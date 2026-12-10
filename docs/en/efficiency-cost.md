# 💸 Cost, Latency & Efficiency

> What does a result cost in time, tokens and money?

- **[Cost-Efficient-Harness](https://arxiv.org/abs/2611.12122)** · `Paper` · 2026
  *System Optimizations for Cost-Efficient Agent Harnesses*
  AI agent harnesses play the critical role of providing LLMs with an interface to a computing environment. Recent studies show that AI agents’ task-execution accuracy depends mostly on the LLM used, while harness-side variances such as system prompts or tools have minimal impact. Rather, such harness-side variances show a larger impact on the cost of agent executions, achieving cost reductions up to 2.6× on the same model and task.
- **[ParetoSaddler](https://arxiv.org/abs/2611.02079)** · `Paper` · 2026
  *ParetoSaddler: Pareto-Guided Optimization of Agent Harnesses for Quality and Cost*
  Harness optimization can substantially improve LLM agents without modifying model weights, but existing methods primarily optimize response quality. Extending them to joint quality–cost optimization introduces a challenge: applying the deployment preference during intermediate updates can prematurely reject candidates that are valuable for later improvements.
- **[Shared-Prompt-KVCache](https://arxiv.org/abs/2612.00909)** · `Paper` · 2026
  *Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt*
  <table><tr><td rowspan="2">Model</td><td rowspan="2">Comparison</td><td rowspan="2">n</td><td colspan="2">Valid call</td><td colspan="2">Same command</td></tr><tr><td>1/8</td><td>1/4</td><td>1/8</td><td>1/4</td></tr><tr><td rowspan="2">Qwen2.5-1.5B</td><td>Equal memory, vs. published(b)</td><td>177</td><td>+19.1 [+15.7, +22.4]</td><td>+12.7 [+9.8, +15.3]</td><td>+4.8 [+3.1, +6.6]</td><td>+6.9 [+4.8, +9.0]</td></tr><tr><td>Equal entries, vs.
- **[StepKV](https://arxiv.org/abs/2609.22158)** · `Paper` · 2026
  *StepKV: Step-Aware KV Cache Compression for LLM Agents*
  Key-value (KV) caching is essential for eficient autoregressive large language model (LLM) inference, but the cache grows linearly with the accumulated context and increases the amount of KV data that must be stored and read during decoding. KV cache compression mitigates this cost by retaining only a subset of cached tokens.
- **[Agentic Plan Caching](https://arxiv.org/abs/2506.14852)** · `Paper` · 2025 · NeurIPS 2025
  *Agentic Plan Caching: Test-Time Memory for Fast and Cost-Efficient LLM Agents*
  Shows why chatbot-oriented caching (context caching, semantic caching) is insufficient for agents, whose outputs depend on external data and environmental context, then proposes extracting, storing, adapting and reusing plans as a test-time memory to cut cost and latency. A concrete mechanism behind latency and token metrics.
- **[Agentic-ROI](https://arxiv.org/abs/2505.17767)** · `Paper` · 2025
  *Position: The Real Barrier to LLM Agent Usability is Agentic ROI*
  Large Language Model (LLM) agents represent a promising shift in human-AI interaction, moving beyond passive prompt-response systems to autonomous agents capable of reasoning, planning, and goal-directed action. While LLM agents are technically capable of performing a broad range of tasks, not all of these capabilities translate into meaningful usability.
- **[Efficient Agents](https://arxiv.org/abs/2508.02694)** · `Paper` · 2025
  *Efficient Agents: Building Effective Agents While Reducing Cost*
  A systematic study of the efficiency-effectiveness trade-off in agent systems, asking how much complexity agentic tasks inherently require, when added components pay for themselves, and where cost actually accrues. Frames efficiency as a measured dimension of agent quality rather than an operational afterthought.
- **[KVFlow](https://arxiv.org/abs/2507.07400)** · `Paper` · 2025
  *KVFlow: Efficient Prefix Caching for Accelerating LLM-Based Multi-Agent Workflows*
  Large language model (LLM) based agentic workflows have become a popular paradigm for coordinating multiple specialized agents to solve complex tasks. To improve serving efficiency, existing LLM systems employ prefix caching to reuse key-value (KV) tensors corresponding to agents’ fixed prompts, thereby avoiding redundant computation across repeated invocations.

---

[← Back to index](../../README.md) · [简体中文](../zh/efficiency-cost.md)
