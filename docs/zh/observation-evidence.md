# 🔍 观测、轨迹与证据

> 如何知道发生了什么？每类证据能证明什么？

- **[agentest](https://github.com/srpadmanabhuni/agentest)** · `工具` · 2026
  开源命令行工具与 pytest 插件，以确定性规则离线检查已记录的 Agent 轨迹（包括 OpenTelemetry GenAI 轨迹），涵盖工具调用、关键操作前的审批以及回复是否与工具实际执行结果一致；每项检查给出 pass、fail 或 n/a 及证据说明，不使用 LLM 评审。
- **[AgentSight](https://arxiv.org/abs/2508.02736)** · `论文` · 2025
  *AgentSight: System-Level Observability for AI Agents Using eBPF*
  点出破坏 Agent 可观测性的语义断层——工具要么看到高层意图（提示词），要么看到底层动作（系统调用），无法关联两者。用 eBPF 做边界追踪：拦截 TLS 加密的 LLM 流量获取意图、监听内核事件获取实际影响，再因果关联两条流，无需改造被测 Agent，开销低于 3%。可检出提示注入、浪费型推理循环与多 Agent 瓶颈。
- **[AgentOps](https://arxiv.org/abs/2411.05285)** · `论文` · 2024
  *AgentOps: Enabling Observability of LLM Agents*
  基于对现有工具的系统映射研究提出的 AgentOps 分类体系，逐项列出为实现可观测性必须在 Agent 全生命周期追踪的产物与关联数据。它可作为设计监控、日志与分析基础设施的参照模板，并把可观测性定位为安全前提而非调试便利。
- **[Watson](https://arxiv.org/abs/2411.03455)** · `论文` · 2024
  *Watson: A Cognitive Observability Framework for the Reasoning of LLM-Powered Agents*
  提出"认知可观测性"——恢复并检视 Agent 推理过程的能力——作为独立于运行时可观测性的需求。指出 Agent 的高自主性与不透明推理使传统软件可观测性方法失效，并提供检视推理过程（而非只看输入输出）的框架。
- **[Arize Phoenix](https://github.com/Arize-ai/phoenix)** · `工具`
  以 trace 与 span 为中心的开源 AI 可观测性与评测工具，基于 OpenTelemetry 埋点。其特点是把评测施加于已记录的轨迹，而不只是新发起的运行——这正是能对生产流量做回归分析的前提。
- **[Langfuse](https://github.com/langfuse/langfuse)** · `工具`
  开源 AI 工程平台，提供 Agent 可观测性与链路追踪，并集成评测能力。其相关性在于把轨迹当作一等产物：span、提示与输出都被记录，使一个分数日后能回溯到产生它的那次运行。
- **[OpenInference](https://github.com/Arize-ai/openinference)** · `框架`
  面向 AI 可观测性的 OpenTelemetry 语义约定，规范一条 LLM 或 Agent span 应包含什么。它对评测的贡献是定义性的：只有当承载证据的字段事先取得一致，轨迹才是可审计的。
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** · `工具`
  面向生成式 AI 与 LLM 应用的开源 OpenTelemetry 埋点，使 Agent 运行输出标准轨迹，现有可观测性后端即可消费。其互操作性主张是：Agent 证据不应强依赖一套自建的存储与查询栈。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/observation-evidence.md)
