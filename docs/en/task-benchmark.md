# 📋 Tasks & Benchmarks

> What do we ask the agent to do, and how are tasks versioned and audited?

- **[AICC Bench](https://arxiv.org/abs/2612.30293)** · `Benchmark` · 2026 · arXiv
  *AICC Bench: Do Full-Duplex Assistants Search When Needed and Deliver Correct Answers in Time?*
  Tests whether a full-duplex assistant searches when earlier results lack the answer. It scores the words a caller has heard by each deadline, separating speech onset from the delivery of a correct answer.
- **[Multi-SWE-bench](https://arxiv.org/abs/2504.02605)** · `Benchmark` · 2025
  *Multi-SWE-bench: A Multilingual Benchmark for Issue Resolving*
  Extends issue resolving beyond Python to Java, TypeScript, JavaScript, Go, Rust, C and C++, with 1,632 high-quality instances curated from 2,456 candidates by 68 expert annotators. Evaluates models through three representative scaffolds (Agentless, SWE-agent, OpenHands) and open-sources the whole data-production pipeline.
- **[SWE-Lancer](https://arxiv.org/abs/2502.12115)** · `Benchmark` · 2025
  *SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?*
  Over 1,400 real Upwork tasks worth $1M in actual payouts, spanning $50 bug fixes to $32,000 feature work, plus managerial decisions scored against the choices of the original engineering managers. Independent tasks are graded by end-to-end tests triple-verified by experienced engineers; results are reported in monetary terms.
- **[AgentBoard](https://arxiv.org/abs/2401.13178)** · `Benchmark` · 2024 · NeurIPS 2024 (Oral)
  *AgentBoard: An Analytical Evaluation Board of Multi-turn LLM Agents*
  A benchmark plus open-source evaluation framework for analytical, multi-turn, partially-observable agent evaluation. Its contribution to measurement is a fine-grained progress-rate metric that captures incremental advancement, rather than only final success rate, so partial capability is visible instead of collapsing into pass/fail.
- **[AndroidWorld](https://arxiv.org/abs/2405.14573)** · `Benchmark` · 2024
  *AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents*
  A functional Android environment giving reward signals for 116 programmatic tasks across 20 real apps. Tasks are dynamically constructed and parameterized in natural language rather than fixed, and each carries its own initialization, success-checking and tear-down logic. The robustness analysis shows task variations alone significantly shift agent scores.
- **[AssistantBench](https://arxiv.org/abs/2407.15711)** · `Benchmark` · 2024
  *AssistantBench: Can Web Agents Solve Realistic and Time-Consuming Tasks?*
  214 automatically evaluable realistic web tasks such as monitoring real-estate markets or locating nearby businesses. No model exceeded 26 accuracy points; closed-book models score well on accuracy but with low precision and hallucinated facts, while state-of-the-art web agents score near zero — a clean demonstration that open-web navigation, not answer recall, is the bottleneck.
- **[BALROG](https://arxiv.org/abs/2411.13543)** · `Benchmark` · 2024 · ICLR 2025
  *BALROG: Benchmarking Agentic LLM and VLM Reasoning On Games*
  Uses games spanning difficulty from seconds for a non-expert human to years to master (including NetHack) to probe spatial reasoning, long-term planning and exploration. A notable negative finding: several models perform worse when given visual representations, exposing a deficiency in vision-based decision-making rather than in perception alone.
- **[CORE-Bench](https://arxiv.org/abs/2409.11363)** · `Benchmark` · 2024
  *CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark*
  270 tasks based on 90 papers across computer science, social science and medicine, asking agents to reproduce a study from its code and data. Three difficulty levels, language-only and vision-language variants, and a parallel evaluation system that saves days per run. The best agent reached 21% on the hardest level.
- **[MLE-bench](https://arxiv.org/abs/2410.07095)** · `Benchmark` · 2024 · ICLR 2025
  *MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering*
  75 Kaggle competitions curated into ML-engineering tasks with human baselines taken from public leaderboards. The best setup (o1-preview with the AIDE scaffold) reached at least Kaggle bronze-medal level in 16.9% of competitions. Notably it evaluates scaffold-plus-model as a unit and studies contamination from pre-training.
- **[OSWorld](https://arxiv.org/abs/2404.07972)** · `Benchmark` · 2024 · NeurIPS 2024
  *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments*
  A scalable real-OS environment (Ubuntu, Windows, macOS) with 369 tasks over real web and desktop apps, OS file I/O and cross-application workflows. Each task ships an initial-state configuration and a custom execution-based evaluation script for reproducibility. Humans complete 72.36% of tasks; the best model reached 12.24%, failing mainly on GUI grounding and operational knowledge.
- **[tau-bench](https://arxiv.org/abs/2406.12045)** · `Benchmark` · 2024
  *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*
  Emulates dynamic conversations between a simulated user and an agent given domain-specific API tools and policy guidelines. Grading compares the final database state against an annotated goal state, so success is an outcome rather than a transcript match. Also introduces pass^k for reliability across trials — even GPT-4o succeeds on under 50% of tasks and pass^8 falls below 25% in retail.
- **[TheAgentCompany](https://arxiv.org/abs/2412.14161)** · `Benchmark` · 2024
  *TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks*
  A self-contained environment mimicking a small software company — internal sites, data and coworkers — to test agents on the way digital workers actually operate: browsing, coding, running programs and communicating. The most competitive agent completes 30% of tasks autonomously, suggesting simple tasks are automatable while long-horizon work is not.
- **[VisualWebArena](https://arxiv.org/abs/2401.13649)** · `Benchmark` · 2024 · ACL 2024
  *VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks*
  Extends web-agent evaluation to visually grounded tasks, where agents must process image-text inputs as well as instructions. Its analysis quantifies the limits of text-only agents and the remaining gaps of state-of-the-art multimodal agents, making the observation modality itself an evaluation variable.
- **[WorkArena](https://arxiv.org/abs/2403.07718)** · `Benchmark` · 2024
  *WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?*
  A remote-hosted benchmark of 33 tasks on the enterprise ServiceNow platform, targeting the everyday work of knowledge workers rather than synthetic sites. It ships with BrowserGym for agent design and evaluation, and its evaluation exposes a wide open-vs-closed model gap on enterprise workflows.
- **[AgentBench](https://arxiv.org/abs/2308.03688)** · `Benchmark` · 2023 · ICLR 2024
  *AgentBench: Evaluating LLMs as Agents*
  Eight distinct interactive environments for measuring LLM-as-agent reasoning and decision-making. The headline result is a large gap between top commercial models and open models up to 70B, with the dominant failure causes identified as weak long-term reasoning, decision-making and instruction following; code training has ambivalent rather than uniformly positive effects across agent tasks.
- **[GAIA](https://arxiv.org/abs/2311.12983)** · `Benchmark` · 2023
  *GAIA: a benchmark for General AI Assistants*
  466 real-world questions requiring reasoning, multi-modality, web browsing and tool use — conceptually simple for humans (92% success) yet hard for advanced AIs (15% for GPT-4 with plugins). Deliberately inverts the trend of chasing tasks that are hard for humans, arguing that general assistants should be as robust as an average human; answers to 300 questions are withheld to power a leaderboard.
- **[Mind2Web](https://arxiv.org/abs/2306.06070)** · `Benchmark` · 2023 · NeurIPS 2023
  *Mind2Web: Towards a Generalist Agent for the Web*
  Over 2,000 open-ended tasks from 137 real websites across 31 domains with crowdsourced action sequences, built to test generalization to unseen sites rather than performance on a fixed site. Also shows that pre-filtering raw HTML with a small model markedly improves both effectiveness and efficiency of LLM web agents.
- **[SWE-bench](https://arxiv.org/abs/2310.06770)** · `Benchmark` · 2023 · ICLR 2024
  *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*
  2,294 issue-resolution problems from real GitHub issues and pull requests across 12 popular Python repositories. Given a codebase and an issue description, the model must edit the codebase; resolving usually requires coordinating changes across functions, classes and files. The best model at release (Claude 2) solved only 1.96%, which is why this became the reference task family for coding-agent evaluation.
- **[WebArena](https://arxiv.org/abs/2307.13854)** · `Benchmark` · 2023 · ICLR 2024
  *WebArena: A Realistic Web Environment for Building Autonomous Agents*
  A self-hosted, reproducible environment of fully functional websites across e-commerce, social forums, collaborative software development and content management, plus maps and manuals as tools. Tasks are long-horizon and scored on functional correctness: the best GPT-4 agent reached 14.41% end-to-end success against 78.24% human performance.
- **[Accio-org/RealReplicaBench](https://github.com/Accio-org/RealReplicaBench)** · `Benchmark`
  Alibaba International's benchmark for long-horizon agents in high-fidelity, stateful replicas of real online services: 107 tasks spanning CLI, browser, file, and API/MCP workflows, each graded by deterministic or LLM-assisted verifiers in a fresh container. The reproducibility contract — mock services, auditable trajectories, and container metadata — makes it the right eval harness for agents that must drive real business workflows rather than answer questions about them.
- **[Claw-Eval](https://github.com/claw-eval/claw-eval)** · `Benchmark`
  300 human-verified tasks across 9 categories evaluating LLM-as-agent performance on completion, safety, and robustness with a Pass^3 methodology that requires success across three independent trials. Referenced by Meta, Kimi, Qwen, and Tencent as a trustworthy benchmark for general agentic capabilities — the most rigorous community-verified eval harness published in 2026.
- **[ComplexMCP](https://arxiv.org/abs/2605.10787)** · `Paper`
  ICML 2026 benchmark (code: [ATH-MaaS/complex-mcp](https://github.com/ATH-MaaS/complex-mcp), MIT) for agent tool use in realistic MCP ecosystems: 300+ tools derived from 7 stateful sandboxes, with a seed-driven architecture that simulates dynamic environment state and unpredictable API failures for deterministic yet diverse runs.
- **[LevelBench-100](https://github.com/levelcfo/levelbench-100)** · `Benchmark`
  Empirical benchmark isolating base model capability vs. CLI harness architecture (Claude Code, Codex CLI, Gemini CLI, Antigravity CLI) and deterministic verification playbooks across 100 multi-file accounting close checks, 15 SMB close workbooks, and 14 browser-automation portal gates.
- **[OccuBench: Evaluating AI Agents on Real-World Professional Tasks via Language World Models](https://arxiv.org/abs/2604.10866)** · `Paper`
  April 2026 benchmark that evaluates agents on 12 real-world professional occupations (software engineer, data scientist, financial analyst, etc.) using language world models to simulate realistic work environments. Agents are scored on task completion, efficiency, and professional standards adherence.
- **[SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384)** · `Paper`
  Benchmark that splits coding tasks into a spec, visible validation tests and held-out tests that compose the same features, to measure how far agents optimise the visible tests instead of the spec. Code: https://github.com/WecoAI/SpecBench
- **[StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/abs/2606.19613)** · `Paper`
  Amazon Science's black-box benchmark for measuring how many consecutive change-request turns a coding agent can sustain before failing. The core finding — test feedback and retry capability improve pass counts by up to 12×, while stronger models show a 6× gap between their best and worst harness — makes long-horizon stamina an explicit eval target rather than an afterthought.
- **[STATE-Bench](https://github.com/microsoft/STATE-Bench)** · `Benchmark`
  Microsoft's open-source benchmark (May 2026) measuring whether agents actually improve with experience on 450 realistic enterprise tasks across customer support, travel, and shopping. The first eval to treat memory as an independent variable with explicit learning tracks, providing a concrete way to compare memory architectures beyond simple recall metrics.
- **[SWE-bench](https://www.swebench.com)** · `Benchmark`
  The canonical benchmark for coding agents. Essential reference for understanding what "verified working" means for harness outputs.
- **[tau-bench](https://github.com/sierra-research/tau-bench)** · `Benchmark`
  Benchmarks agent behavior in three-way user-tool-policy interactions — the failure mode SWE-bench doesn't cover. Useful for validating that a harness correctly enforces business rules across multi-turn, stateful conversations.
- **[Terminal-Bench](https://github.com/laude-institute/terminal-bench)** · `Benchmark`
  The de facto benchmark and execution harness for terminal agents: real sandboxed shell tasks verified by deterministic test scripts, now at 2.x on the Harbor framework. Cited throughout this list because it is the yardstick every harness-only improvement claims against — from LangChain's rank-30-to-top-5 harness changes to Self-Harness and Beagle's evolution loops — making it essential infrastructure for evidence-based harness engineering.

---

[← Back to index](../../README.md) · [简体中文](../zh/task-benchmark.md)
