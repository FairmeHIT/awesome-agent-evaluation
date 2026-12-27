<div align="center">

# Awesome Agent Evaluation

**A curated, bilingual index of public resources for evaluating AI agents — papers, benchmarks, frameworks, tools, articles and reports.**

Organised as a ten-stage evaluation pipeline: what to measure, how to run it reproducibly, who grades it, and how the number becomes the next improvement.

**Jump to:** [Pipeline map](#pipeline-map) · [Start here](#start-here) · [Browse by stage](#browse-by-stage)

<img alt="scope" src="https://img.shields.io/badge/scope-public%20resources-informational">
<img alt="license" src="https://img.shields.io/badge/license-MIT-green">
<img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen">

</div>

> **Scope.** Every entry is reachable from a public URL. Nothing internal, unpublished or private is listed. Summaries are short condensations of the linked source; numbers and claims come from that source.

## Contents

- [🗺️ The evaluation pipeline map](#pipeline-map)
- [✨ Start here](#start-here)
- [📂 Browse by stage](#browse-by-stage)
- [Legend](#legend)
- [Contributing](#contributing)
- [License](#license)

<a id="pipeline-map"></a>

## 🗺️ The evaluation pipeline map

| # | Stage | Question it answers |
|---|---|---|
| 1 | [🧭 Foundations, Surveys & Positions](docs/en/foundations.md) | What is agent evaluation, and what does the field already agree on? |
| 2 | [📋 Tasks & Benchmarks](docs/en/task-benchmark.md) | What do we ask the agent to do, and how are tasks versioned and audited? |
| 3 | [📦 Execution, Sandboxes & Isolation](docs/en/execution-isolation.md) | How do we run trials reproducibly without the environment contaminating results? |
| 4 | [🔍 Observation, Traces & Evidence](docs/en/observation-evidence.md) | How do we know what happened, and what can each kind of evidence prove? |
| 5 | [⚖️ Verification, Grading & Judges](docs/en/verification-grading.md) | Who decides success, and how do graders stay calibrated and ungameable? |
| 6 | [📐 Metrics, Statistics & Comparability](docs/en/metrics-comparability.md) | How are numbers computed, and when may two results be compared? |
| 7 | [💸 Cost, Latency & Efficiency](docs/en/efficiency-cost.md) | What does a result cost in time, tokens and money? |
| 8 | [🔁 Improvement Loops & Self-Evolution](docs/en/improvement-loop.md) | How do evaluation results turn into the next change? |
| 9 | [🛡️ Safety, Governance & Auditing](docs/en/safety-governance.md) | How do we keep evaluations trustworthy and auditable over time? |
| 10 | [🚀 Platforms & Production Practice](docs/en/platform-production.md) | How is all of this run in production? |

<a id="start-here"></a>

## ✨ Start here

*   [📄 AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925) - Separates solid solutions from lucky passes in SWE trajectories
*   [📝 Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) - Anthropic's guide: trajectory vs outcome evals, and reliable harnesses
*   [📄 HAL](https://arxiv.org/abs/2510.11977) - Holistic Agent Leaderboard: quality-cost Pareto evaluation infrastructure
*   [📄 Harness-Bench](https://arxiv.org/abs/2605.27922) - Compares native harnesses across models on realistic work tasks
*   [🧱 Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - UK AISI's eval framework, built for black-box agent targets
*   [📊 Terminal-Bench](https://github.com/laude-institute/terminal-bench) - De facto benchmark and execution harness for terminal agents

<a id="browse-by-stage"></a>

## 📂 Browse by stage

### 🧭 Foundations, Surveys & Positions

*What is agent evaluation, and what does the field already agree on? [Browse all →](docs/en/foundations.md)*

*   [📄 Survey on Evaluation of LLM-based Agents](https://arxiv.org/abs/2503.16416) - First comprehensive survey of agent evaluation, across five perspectives
*   [📊 BIG-bench](https://arxiv.org/abs/2206.04615) - 204 tasks from 450 authors, targeting what models cannot do
*   [🧱 HELM](https://arxiv.org/abs/2211.09110) - Multi-metric evaluation stance: 7 metrics, 16 core scenarios
*   [📄 Characterizing Faults in Agentic AI: A Taxonomy of Types, Symptoms, and Root Causes](https://arxiv.org/abs/2603.06847) - Fault taxonomy from 13,602 issues across 40 repositories
*   [📝 Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) - Anthropic's guide: trajectory vs outcome evals, and reliable harnesses
*   [📝 Designing AI-Resistant Technical Evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations) - Designing evals that stay discriminative as models get stronger
*   [📦 EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) - De facto open harness behind the Open LLM Leaderboard
*   [📦 OpenAI Evals](https://github.com/openai/evals) - Open framework and public eval registry from OpenAI
*   [📦 openai/simple-evals](https://github.com/openai/simple-evals) - Deliberately minimal reference implementations of common evals

### 📋 Tasks & Benchmarks

*What do we ask the agent to do, and how are tasks versioned and audited? [Browse all →](docs/en/task-benchmark.md)*

*   [📊 Multi-SWE-bench](https://arxiv.org/abs/2504.02605) - 1,632 expert-annotated instances across seven languages
*   [📊 SWE-Lancer](https://arxiv.org/abs/2502.12115) - 1,400 Upwork tasks worth $1M, scored in money
*   [📊 AgentBoard](https://arxiv.org/abs/2401.13178) - Adds a fine-grained progress rate alongside success rate
*   [📊 AndroidWorld](https://arxiv.org/abs/2405.14573) - 116 dynamically parameterised tasks across 20 real apps
*   [📊 AssistantBench](https://arxiv.org/abs/2407.15711) - 214 realistic web tasks; no model above 26 points
*   [📊 BALROG](https://arxiv.org/abs/2411.13543) - Games from seconds to years; some models get worse with vision
*   [📊 CORE-Bench](https://arxiv.org/abs/2409.11363) - 270 reproducibility tasks from 90 papers; best agent 21%
*   [📊 MLE-bench](https://arxiv.org/abs/2410.07095) - 75 Kaggle competitions; best setup hits bronze in 16.9%
*   [📊 OSWorld](https://arxiv.org/abs/2404.07972) - Real OS tasks; humans 72.36%, best model 12.24%
*   [📊 tau-bench](https://arxiv.org/abs/2406.12045) - Simulated user dialogue graded on final database state
*   [📊 TheAgentCompany](https://arxiv.org/abs/2412.14161) - A simulated software company; best agent completes 30%
*   [📊 VisualWebArena](https://arxiv.org/abs/2401.13649) - Visually grounded web tasks; modality becomes a variable
*   [📊 WorkArena](https://arxiv.org/abs/2403.07718) - 33 tasks on enterprise ServiceNow workflows
*   [📊 AgentBench](https://arxiv.org/abs/2308.03688) - Eight interactive environments for LLM-as-agent
*   [📊 GAIA](https://arxiv.org/abs/2311.12983) - 466 questions: humans 92%, GPT-4 with plugins 15%
*   [📊 Mind2Web](https://arxiv.org/abs/2306.06070) - 2,000+ tasks over 137 real sites, testing generalisation
*   [📊 SWE-bench](https://arxiv.org/abs/2310.06770) - 2,294 real GitHub issues; best model solved 1.96% at release
*   [📊 WebArena](https://arxiv.org/abs/2307.13854) - Self-hosted web environment; best agent 14.41% vs human 78.24%
*   [📊 Accio-org/RealReplicaBench](https://github.com/Accio-org/RealReplicaBench) - Benchmark built from real reproduced tasks
*   [📊 Claw-Eval](https://github.com/claw-eval/claw-eval) - Evaluation harness for command-line agent workflows
*   [📄 ComplexMCP](https://arxiv.org/abs/2605.10787) - Benchmarks agents over complex MCP tool graphs
*   [📊 LevelBench-100](https://github.com/levelcfo/levelbench-100) - Graded difficulty ladder across 100 tasks
*   [📄 OccuBench: Evaluating AI Agents on Real-World Professional Tasks via Language World Models](https://arxiv.org/abs/2604.10866) - Occupation-grounded benchmark of real professional tasks
*   [📄 SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384) - Measures reward hacking over long horizons
*   [📄 StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/abs/2606.19613) - Stress-tests coding agents over long sessions
*   [📊 STATE-Bench](https://github.com/microsoft/STATE-Bench) - Benchmarks stateful, long-running agent tasks
*   [📊 SWE-bench](https://www.swebench.com) - The reference task family for coding-agent evaluation
*   [📊 tau-bench](https://github.com/sierra-research/tau-bench) - Tool-agent-user interaction with outcome-based grading
*   [📊 Terminal-Bench](https://github.com/laude-institute/terminal-bench) - De facto benchmark and execution harness for terminal agents

### 📦 Execution, Sandboxes & Isolation

*How do we run trials reproducibly without the environment contaminating results? [Browse all →](docs/en/execution-isolation.md)*

*   [🧱 BrowserGym](https://arxiv.org/abs/2412.05467) - Unified observation/action space across web benchmarks
*   [🧱 OpenHands](https://arxiv.org/abs/2407.16741) - Sandboxed agent platform reused as a benchmark scaffold
*   [🔧 AgentProbe](https://github.com/chhayankjain/agentprobe-toolkit) - Probes agent behaviour under controlled perturbations
*   [🧱 Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - UK AISI's eval framework, built for black-box agent targets

### 🔍 Observation, Traces & Evidence

*How do we know what happened, and what can each kind of evidence prove? [Browse all →](docs/en/observation-evidence.md)*

*   [📄 AgentSight](https://arxiv.org/abs/2508.02736) - eBPF boundary tracing: correlates intent with system effects
*   [📄 AgentOps](https://arxiv.org/abs/2411.05285) - Taxonomy of what must be traced across the agent lifecycle
*   [📄 Watson](https://arxiv.org/abs/2411.03455) - Cognitive observability: inspect the reasoning, not just I/O
*   [🔧 Arize Phoenix](https://github.com/Arize-ai/phoenix) - Evaluates recorded traces, enabling regression on real traffic
*   [🔧 Langfuse](https://github.com/langfuse/langfuse) - Open tracing platform that makes the trace a first-class artifact
*   [🧱 OpenInference](https://github.com/Arize-ai/openinference) - Semantic conventions for what an LLM/agent span must contain
*   [🔧 OpenLLMetry](https://github.com/traceloop/openllmetry) - OpenTelemetry instrumentation so agent traces fit existing backends

### ⚖️ Verification, Grading & Judges

*Who decides success, and how do graders stay calibrated and ungameable? [Browse all →](docs/en/verification-grading.md)*

*   [📊 RewardBench 2](https://arxiv.org/abs/2506.01937) - Harder, more discriminative reward-model comparisons
*   [📄 Agent-as-a-Judge](https://arxiv.org/abs/2410.10934) - Agents grading agents with intermediate feedback
*   [📊 JudgeBench](https://arxiv.org/abs/2410.12784) - Tests judges where crowdsourced preference is unreliable
*   [📄 Prometheus 2](https://arxiv.org/abs/2405.01535) - Open evaluator model for direct assessment and pairwise ranking
*   [📄 G-Eval](https://arxiv.org/abs/2303.16634) - Reference-free scoring with chain-of-thought and GPT-4
*   [📄 MT-Bench / LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) - Named the four biases every judge design must answer
*   [📄 AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925) - Separates solid solutions from lucky passes in SWE trajectories
*   [🧱 DeepEval](https://github.com/confident-ai/deepeval) - Open framework for LLM evaluation with pytest-style tests
*   [📄 How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/abs/2611.34875) - Quantifies over-editing and attributes why it happens
*   [🔧 Nautilus Compass](https://github.com/chunxiaoxx/nautilus-compass) - Navigation-style evaluation harness for agents
*   [🔧 promptfoo](https://github.com/promptfoo/promptfoo) - Assertion-based prompt/agent testing with red-teaming built in
*   [🧱 Ragas](https://github.com/explodinggradients/ragas) - Named, decomposable RAG metrics instead of one opaque score

### 📐 Metrics, Statistics & Comparability

*How are numbers computed, and when may two results be compared? [Browse all →](docs/en/metrics-comparability.md)*

*   [📄 Harness Tax for GUI Agents](https://arxiv.org/abs/2611.36377) - Same harness-tax question, for GUI agents
*   [📄 Harness-Bench](https://arxiv.org/abs/2605.27922) - Compares native harnesses across models on realistic work tasks
*   [📑 HarnessTax](https://harnesstax.github.io/) - Tooling and data for measuring harness overhead
*   [📄 PRISM](https://arxiv.org/abs/2609.05736) - Process-level scoring that separates lucky passes from real solutions
*   [📄 HAL](https://arxiv.org/abs/2510.11977) - Holistic Agent Leaderboard: quality-cost Pareto evaluation infrastructure
*   [📄 The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) - Undisclosed private testing distorts leaderboard ranks
*   [📄 Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) - Variance, standard errors and the sample size you need
*   [📄 tinyBenchmarks](https://arxiv.org/abs/2402.14992) - Estimates benchmark scores from far fewer examples
*   [📄 PPI](https://arxiv.org/abs/2301.09633) - Prediction-powered inference for cheaper, valid estimates
*   [📄 PPI-PlusPlus](https://arxiv.org/abs/2311.01453) - Extends PPI to more estimators and tighter bounds
*   [📝 Quantifying Infrastructure Noise in Agentic Coding Evals](https://www.anthropic.com/engineering/infrastructure-noise) - Shows how much agent benchmark variance is infrastructure noise
*   [📄 Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950) - Comparisons are meaningless unless the harness is disclosed
*   [📄 The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules](https://arxiv.org/abs/2611.06116) - Scaffolding changes results as much as swapping the model
*   [📄 Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666) - Frames reliability as a measurable property of agents

### 💸 Cost, Latency & Efficiency

*What does a result cost in time, tokens and money? [Browse all →](docs/en/efficiency-cost.md)*

*   [📄 Cost-Efficient-Harness](https://arxiv.org/abs/2611.12122) - Cuts harness cost without giving up eval quality
*   [📄 ParetoSaddler](https://arxiv.org/abs/2611.02079) - Places results on a quality-cost Pareto frontier
*   [📄 Shared-Prompt-KVCache](https://arxiv.org/abs/2612.00909) - Shares prompt KV cache across concurrent trials
*   [📄 StepKV](https://arxiv.org/abs/2609.22158) - Step-level KV reuse across agent turns
*   [📄 Agentic Plan Caching](https://arxiv.org/abs/2506.14852) - Caches and reuses plans to cut agent latency and cost
*   [📄 Agentic-ROI](https://arxiv.org/abs/2505.17767) - Measures return on investment for agentic workloads
*   [📄 Efficient Agents](https://arxiv.org/abs/2508.02694) - Systematic study of the efficiency-effectiveness trade-off
*   [📄 KVFlow](https://arxiv.org/abs/2507.07400) - KV-cache flow scheduling for multi-agent workloads

### 🔁 Improvement Loops & Self-Evolution

*How do evaluation results turn into the next change? [Browse all →](docs/en/improvement-loop.md)*

*   [📄 Adaptive-Auto-Harness](https://arxiv.org/abs/2606.01770) - Harness components adapt automatically to the task at hand
*   [📄 AHE](https://arxiv.org/abs/2604.25850) - Automated harness engineering driven by evaluation feedback
*   [📄 Component-Routing](https://arxiv.org/abs/2610.01787) - Routes tasks to the cheapest component that can do them
*   [📄 DMRL](https://arxiv.org/abs/2609.02170) - Deep metric representation learning for agent behaviour
*   [📄 Harness-S](https://arxiv.org/abs/2611.04277) - Search over harness variants guided by eval scores
*   [📄 Harness²](https://arxiv.org/abs/2610.14224) - Layered harness with orthogonal edits and behavioural contrast attribution
*   [📄 JIT-Agent](https://arxiv.org/abs/2608.25593) - Builds task-specific agent scaffolds just in time
*   [📄 Meta-Harness](https://arxiv.org/abs/2603.28052) - End-to-end optimisation of the model harness itself
*   [📄 RHI](https://arxiv.org/abs/2607.15524) - Recursive harness improvement without touching model weights
*   [📄 RHO](https://arxiv.org/abs/2606.05922) - Harness refinement driven by measured failure attribution
*   [📄 RRSI](https://arxiv.org/abs/2609.24972) - Recursive self-improvement of the agent harness
*   [📄 Self-Harness](https://arxiv.org/abs/2606.09498) - The harness diagnoses and repairs itself across rounds
*   [📄 SkillSmith](https://arxiv.org/abs/2606.01314) - Mines and refines reusable agent skills from trajectories
*   [📄 TTHE](https://arxiv.org/abs/2607.08124) - Task-level harness evolution under a fixed model
*   [📄 VERSE](https://arxiv.org/abs/2610.02616) - Versioned, evaluated harness revisions as the unit of change
*   [📄 WorkRover](https://arxiv.org/abs/2610.18067) - Long-horizon work agent with verification in the loop
*   [📄 ACE](https://arxiv.org/abs/2510.04618) - Adaptive context engineering that compounds over runs
*   [📄 Darwin-Godel-Machine](https://arxiv.org/abs/2505.22954) - Agents that rewrite their own code and keep only empirically verified improvements
*   [📄 GEPA](https://arxiv.org/abs/2507.19457) - Reflective prompt evolution using evaluation feedback
*   [📄 ReasoningBank](https://arxiv.org/abs/2509.25140) - Distils reusable reasoning strategies from past trials
*   [📄 AFlow](https://arxiv.org/abs/2410.10762) - Automates agentic workflow generation via MCTS over code-represented workflows
*   [📄 SWE-Bench+](https://arxiv.org/abs/2410.06992) - Shows SWE-bench scores were inflated by weak tests
*   [🔧 EvalShift](https://github.com/evalshift/evalshift-cli) - CLI for diffing evaluation results across runs
*   [📄 Live-SWE-agent: First Live Software Agent with Self-Evolving Scaffold](https://arxiv.org/html/2511.13646v3) - A software agent that keeps improving from live deployment
*   [📄 VeRO: An Evaluation Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480) - Harness where agents optimise verifiers and are scored on it

### 🛡️ Safety, Governance & Auditing

*How do we keep evaluations trustworthy and auditable over time? [Browse all →](docs/en/safety-governance.md)*

*   [📊 AIGov Core runtime enforcement benchmark](https://github.com/AIGovDev/aigov-openai-agents-runtime-benchmark) - Reproducible scripted OpenAI Agents SDK trials compare direct calls, decision-only checks and signed execution against actual Core with separately observed synthetic SQLite effects. No live model or production claims.
*   [📄 Auditing-Tampering](https://arxiv.org/abs/2609.00069) - Detects tampering with evaluation artifacts
*   [📄 HarnessRisk](https://arxiv.org/abs/2608.17597) - Catalogues risks that originate in the harness, not the model
*   [📄 Memory-to-Skills](https://arxiv.org/abs/2607.16621) - Consolidates episodic memory into durable skills
*   [📄 Prompts-to-Contracts](https://arxiv.org/abs/2607.08028) - Turns loose prompts into checkable contracts
*   [📄 SAHOO](https://arxiv.org/abs/2603.06333) - Security assessment of harness-orchestrated agent operations
*   [📊 Agent Security Bench (ASB)](https://arxiv.org/abs/2410.02644) - 27 attack/defence methods; top attack success 84.30%
*   [📊 AgentDojo](https://arxiv.org/abs/2406.13352) - 97 tasks and 629 security cases for prompt injection
*   [📊 AgentHarm](https://arxiv.org/abs/2410.09024) - 110 malicious tasks; jailbreaks transfer and keep capability
*   [📊 InjecAgent](https://arxiv.org/abs/2403.02691) - 1,054 indirect-injection cases; GPT-4 vulnerable 24%
*   [📊 R-Judge](https://arxiv.org/abs/2401.10019) - Judges risk from 569 interaction records; GPT-4o 74.42%
*   [📝 Eval Awareness in Claude Opus 4.6's BrowseComp Performance](https://www.anthropic.com/engineering/eval-awareness-browsecomp) - A model recognising it is being evaluated, and what that does to scores
*   [📄 How Deterministic SAST and AI Security Agents Divide the Work: VulnBench 2.0](https://arxiv.org/abs/2610.38617) - Divides labour between deterministic SAST and AI security agents
*   [📝 Investigating unintended model actions in our evaluations and internal use](https://www.anthropic.com/research/investigating-unintended-model-actions) - Postmortem of unintended agent actions inside an evaluation environment

### 🚀 Platforms & Production Practice

*How is all of this run in production? [Browse all →](docs/en/platform-production.md)*

*   [📄 Efficient-Prod-Bench](https://arxiv.org/abs/2609.21267) - Production-shaped efficiency benchmark for agents
*   [📄 READY](https://arxiv.org/abs/2609.02095) - Readiness checks before an agent goes to production
*   [📝 Amazon Bedrock AgentCore Evaluations Is Now Generally Available](https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available/) - AWS ships trajectory scoring and task checks as a managed service

<a id="legend"></a>

## Legend

📄 Paper · 📊 Benchmark · 🧱 Framework · 🔧 Tool · 📦 Repository · 📝 Article · 📑 Report · 🗂️ Dataset

<a id="contributing"></a>

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the scope, entry fields and submission checklist. One entry per PR is easiest to review; CI re-runs `validate.py` and `build.py --check`.

<a id="license"></a>

## License

MIT — see [LICENSE](LICENSE). Linked resources remain under their own licenses.

---

<div align="center">

⭐ **Star this repo** if the map saves you a literature hunt.

<sub>Generated from `data/entries.yaml` by `scripts/build.py`. Do not edit by hand.</sub>

[简体中文](README.zh-CN.md)

</div>
