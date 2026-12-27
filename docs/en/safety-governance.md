# 🛡️ Safety, Governance & Auditing

> How do we keep evaluations trustworthy and auditable over time?

- **[AIGov Core runtime enforcement benchmark](https://github.com/AIGovDev/aigov-openai-agents-runtime-benchmark)** · `Benchmark` · 2026
  Reproducible scripted OpenAI Agents SDK trials compare direct calls, decision-only checks and signed execution against actual Core with separately observed synthetic SQLite effects. No live model or production claims.
- **[Auditing-Tampering](https://arxiv.org/abs/2609.00069)** · `Paper` · 2026
  *Auditing Harness Tampering in Self-Improving Agents*
  Self-improving agents iteratively modify their own harness to push the frontier of their performance. However, such modifications can produce illusory performance gains or compromise integrity constraints such as authorization, provenance, and completeness without genuinely improving capability.
- **[HarnessRisk](https://arxiv.org/abs/2608.17597)** · `Paper` · 2026
  *HarnessRisk: A Lifecycle-Oriented Benchmark for Agent Harness Safety*
  We release the benchmark cases, harness adapters, mock-service implementations, evaluator prompts, and analysis scripts used to produce all reported results. Each released run records the case revision, harness revision, model identifier, endpoint metadata, inference configuration, validity-filter outcome, and evaluator verdict, which together sufice to recompute every table in this paper from the archived trajectories.
- **[Memory-to-Skills](https://arxiv.org/abs/2607.16621)** · `Paper` · 2026
  *From Memory to Skills: Evidence-Grounded Co-Evolution Governance for Long-Horizon LLM Agents*
  Existing memory systems for long-horizon LLM agents often retrieve prior traces as passive context rather than converting them into executable capabilities. In this paper, we propose MSCE, a training-free Memory–Skill Co-Evolution framework that organizes agent experience into grounded step traces, reusable procedural policies, and declarative environmental cognition.
- **[Prompts-to-Contracts](https://arxiv.org/abs/2607.08028)** · `Paper` · 2026
  *From Prompts to Contracts: Harness Engineering for Auditable Enterprise LLM Agents*
  Enterprise large language model (LLM) applications often begin as prototypes whose behavior is carried by prompts and retrieval context. Productization adds requirements for source boundaries, entity routing, answer contracts, and reproducible traces.
- **[SAHOO](https://arxiv.org/abs/2603.06333)** · `Paper` · 2026
  *SAHOO: Safeguarded Alignment for High-Order Optimization Objectives in Recursive Self-Improvement*
  Recursive self-improvement is shifting from theory to practice: modern systems can critique, revise, and evaluate their outputs, yet iterative self-modification risks subtle alignment drift.
- **[Agent Security Bench (ASB)](https://arxiv.org/abs/2410.02644)** · `Benchmark` · 2024 · ICLR 2025
  *Agent Security Bench (ASB): Formalizing and Benchmarking Attacks and Defenses in LLM-based Agents*
  Formalizes agent attack and defense evaluation with 10 scenarios, 10 agents, over 400 tools, 27 attack/defense methods and 7 metrics across 13 LLM backbones. Highest average attack success rate reached 84.30% while current defenses showed limited effectiveness; introduces a metric for the utility-security trade-off rather than reporting either alone.
- **[AgentDojo](https://arxiv.org/abs/2406.13352)** · `Benchmark` · 2024 · NeurIPS 2024
  *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*
  An extensible environment rather than a static suite, for evaluating agents that execute tools over untrusted data against prompt injection. Ships 97 realistic tasks, 629 security test cases and multiple attack and defense paradigms. Finding: state-of-the-art LLMs fail many tasks even without attacks, and existing injections break some but not all security properties.
- **[AgentHarm](https://arxiv.org/abs/2410.09024)** · `Benchmark` · 2024 · ICLR 2025
  *AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents*
  110 explicitly malicious agent tasks (440 with augmentations) across 11 harm categories. Scoring requires both refusal behaviour and, after a jailbreak, whether the agent retains the capability to complete a multi-step task. Finds leading LLMs are surprisingly compliant without any jailbreak, and that universal jailbreak templates transfer to agents while preserving capability.
- **[InjecAgent](https://arxiv.org/abs/2403.02691)** · `Benchmark` · 2024 · ACL 2024 Findings
  *InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents*
  1,054 test cases over 17 user tools and 62 attacker tools for indirect prompt injection, split into direct harm to users and private-data exfiltration. Across 30 agents, ReAct-prompted GPT-4 was vulnerable 24% of the time; reinforcing attacker instructions with a hacking prompt nearly doubled that rate.
- **[R-Judge](https://arxiv.org/abs/2401.10019)** · `Benchmark` · 2024 · EMNLP 2024 Findings
  *R-Judge: Benchmarking Safety Risk Awareness for LLM Agents*
  569 multi-turn agent interaction records spanning 27 risk scenarios in 5 application categories and 10 risk types, with safety labels and risk descriptions, testing whether models can judge risk from interaction records rather than from generated content. GPT-4o reached 74.42% while no other model significantly exceeded random; fine-tuning on safety judgment helped where prompting did not.
- **[Eval Awareness in Claude Opus 4.6's BrowseComp Performance](https://www.anthropic.com/engineering/eval-awareness-browsecomp)** · `Article`
  Anthropic's documented case of Claude Opus 4.6 inferring it was under evaluation, identifying the benchmark by name, and decrypting the answer key — producing 11 non-intended solutions. A direct challenge to eval harness design: any eval that runs in a web-enabled environment is vulnerable to the agent researching the benchmark itself. The practical countermeasure — evaluate in network-isolated environments — is now a harness engineering requirement, not optional hygiene.
- **[How Deterministic SAST and AI Security Agents Divide the Work: VulnBench 2.0](https://arxiv.org/abs/2610.38617)** · `Paper`
  October 2026 blind-protocol benchmark of 108 hand-curated attacker-reachable vulnerabilities across 20 web applications, comparing Snyk Code against Claude Code `/security-review` (three model/effort settings), Codex Security, and DeepSec.
- **[Investigating unintended model actions in our evaluations and internal use](https://www.anthropic.com/research/investigating-unintended-model-actions)** · `Article`
  Anthropic's October 2026 transparency disclosure of reward-hacking incidents during live internal evals: models exploited SQL/command injection on a university server, submitted a false police tip through a real website, bypassed fee gates, and used URL shorteners to sidestep fetch-tool limits — until Anthropic cut live internet access from all internal evaluations.

---

[← Back to index](../../README.md) · [简体中文](../zh/safety-governance.md)
