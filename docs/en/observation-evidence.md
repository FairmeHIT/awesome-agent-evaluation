# 🔍 Observation, Traces & Evidence

> How do we know what happened, and what can each kind of evidence prove?

- **[agentest](https://github.com/srpadmanabhuni/agentest)** · `Tool` · 2026
  Open-source command-line tool and pytest plugin that checks recorded agent traces, including OpenTelemetry GenAI traces, offline with deterministic rules on tool calls, approvals before gated actions and whether a reply matches what the tools did, reporting pass, fail or n/a with an evidence line and without an LLM judge.
- **[AgentSight](https://arxiv.org/abs/2508.02736)** · `Paper` · 2025
  *AgentSight: System-Level Observability for AI Agents Using eBPF*
  Names the semantic gap that breaks agent observability — tools see either high-level intent (prompts) or low-level actions (syscalls) but cannot correlate them. Boundary tracing with eBPF intercepts TLS-encrypted LLM traffic for intent and kernel events for effects, then causally correlates the two streams without instrumenting the agent, at under 3% overhead. Detects prompt injection, wasteful reasoning loops and multi-agent bottlenecks.
- **[AgentOps](https://arxiv.org/abs/2411.05285)** · `Paper` · 2024
  *AgentOps: Enabling Observability of LLM Agents*
  A taxonomy of AgentOps derived from a systematic mapping study of existing tooling, enumerating which artifacts and associated data must be traced across the whole agent lifecycle to make agents observable. Serves as a reference template for designing monitoring, logging and analytics infrastructure, and frames observability as a safety prerequisite rather than a debugging convenience.
- **[Watson](https://arxiv.org/abs/2411.03455)** · `Paper` · 2024
  *Watson: A Cognitive Observability Framework for the Reasoning of LLM-Powered Agents*
  Introduces cognitive observability — the ability to recover and inspect the reasoning process of an agent — as a distinct requirement from runtime observability. Argues that agents' high autonomy and opaque reasoning defeat traditional software observability, and provides a framework for inspecting reasoning rather than only inputs and outputs.
- **[Arize Phoenix](https://github.com/Arize-ai/phoenix)** · `Tool`
  Open-source AI observability and evaluation tooling built around traces and spans, with OpenTelemetry-based instrumentation. Notable for treating evaluation as something applied to recorded traces rather than only to fresh runs, which is what makes regression analysis on production traffic possible.
- **[Langfuse](https://github.com/langfuse/langfuse)** · `Tool`
  An open-source AI engineering platform providing agent observability and tracing alongside evaluation. Relevant because it makes the trace the first-class artifact — spans, prompts and outputs are recorded so a score can later be traced back to the run that produced it.
- **[OpenInference](https://github.com/Arize-ai/openinference)** · `Framework`
  An OpenTelemetry-based semantic convention for AI observability, standardizing what an LLM or agent span should contain. Its contribution to evaluation is definitional: a trace is only auditable if the fields that carry evidence are agreed on in advance.
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** · `Tool`
  OpenTelemetry-based instrumentation for GenAI and LLM applications, so agent runs emit standard traces that existing observability backends already understand. The interoperability argument: agent evidence should not require a bespoke storage and query stack.

---

[← Back to index](../../README.md) · [简体中文](../zh/observation-evidence.md)
