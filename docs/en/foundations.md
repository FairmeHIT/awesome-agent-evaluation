# 🧭 Foundations, Surveys & Positions

> What is agent evaluation, and what does the field already agree on?

- **[Survey on Evaluation of LLM-based Agents](https://arxiv.org/abs/2503.16416)** · `Paper` · 2025 · ACL 2025 Findings
  First comprehensive survey of agent evaluation methods, organized across five perspectives — core capabilities such as planning and tool use, application-specific benchmarks for web and SWE agents, generalist-agent evaluation, the core dimensions of agent benchmarks, and evaluation frameworks and tools. It names cost-efficiency, safety and robustness as the gaps later stages of this pipeline address.
- **[BIG-bench](https://arxiv.org/abs/2206.04615)** · `Benchmark` · 2022
  *Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models*
  204 tasks contributed by 450 authors across 132 institutions, deliberately targeting tasks believed beyond current models. Findings that still shape benchmark design — performance and calibration improve with scale but stay poor in absolute terms; gradual gains come from knowledge-heavy tasks while "breakthrough" behaviour appears on multi-step or brittle-metric tasks; social bias typically increases with scale under ambiguous context.
- **[HELM](https://arxiv.org/abs/2211.09110)** · `Framework` · 2022
  *Holistic Evaluation of Language Models*
  Establishes the multi-metric evaluation stance — 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency) across 16 core scenarios rather than accuracy alone. Before HELM, models averaged coverage of just 17.9% of core scenarios; after, 96.0%, so all 30 models are measured on the same scenarios and metrics under standardized conditions. Releases all raw prompts and completions.
- **[Characterizing Faults in Agentic AI: A Taxonomy of Types, Symptoms, and Root Causes](https://arxiv.org/abs/2603.06847)** · `Paper`
  The first large-scale empirical fault taxonomy for agent systems, derived from 13,602 issues across 40 open-source repositories: 37 fault types, 13 symptom classes, 12 root cause categories. Key finding: most failures originate from mismatches between probabilistically generated artifacts and deterministic interface constraints — a structural harness problem, not a model capability problem.
- **[Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)** · `Article`
  Anthropic's comprehensive guide to agent evaluation: trajectory evals, outcome evals, and how to build eval harnesses that are themselves reliable.
- **[Designing AI-Resistant Technical Evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations)** · `Article`
  Anthropic's January 21, 2026 write-up is the clearest account of a problem eval builders now have to treat as first-class: capable models can invalidate the test itself. The practical value is the redesign methodology — shift toward longer-horizon, tool-building, environment-understanding tasks that remain discriminative even as frontier models get better at short take-homes.
- **[EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** · `Repository`
  The de facto open harness for few-shot evaluation of language models, and the engine behind the Open LLM Leaderboard. Its value to this list is that it makes a scoring configuration reproducible across teams — the same task, prompt format and metric definition can be re-run by anyone.
- **[OpenAI Evals](https://github.com/openai/evals)** · `Repository`
  OpenAI's open framework and registry for evaluating LLMs and LLM systems, including a public collection of benchmark-style eval definitions. Historically the template that many teams copied when building their first in-house eval harness.
- **[openai/simple-evals](https://github.com/openai/simple-evals)** · `Repository`
  A deliberately minimal reference implementation of several common evals, useful precisely because it is small: teams can read the whole scoring path and see how much of a benchmark result depends on prompt wording, sampling and grading choices.

---

[← Back to index](../../README.md) · [简体中文](../zh/foundations.md)
