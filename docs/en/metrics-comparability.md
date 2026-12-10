# 📐 Metrics, Statistics & Comparability

> How are numbers computed, and when may two results be compared?

- **[Harness Tax for GUI Agents](https://arxiv.org/abs/2611.36377)** · `Paper` · 2026
  Cross-harness GUI agent evaluation quantifying the performance cost of the harness layer.
- **[Harness-Bench](https://arxiv.org/abs/2605.27922)** · `Paper` · 2026
  *Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows*
  Agent harnesses shape how language models turn instructions into completed work by governing tool use, context management, and execution. Choosing a harness requires knowing what harnesses enable the same model to deliver, and at what cost. We introduce Harness-Bench, a benchmark and reusable evaluation pipeline for comparing native harnesses on realistic work tasks.
- **[HarnessTax](https://harnesstax.github.io/)** · `Report` · 2026
  *HarnessTax: How Much Does the Harness Matter for Coding Agents?*
  Project report quantifying how much the harness contributes to coding-agent performance relative to the underlying model.
- **[PRISM](https://arxiv.org/abs/2609.05736)** · `Paper` · 2026 · EMNLP 2026
  *Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses*
  LLM tool agents can be improved without retraining by modifying the runtime harness around a fixed model: prompts, tool interfaces, middleware, state handling, and recovery logic. We study this setting as resource-bounded harness selection for fixed-model multi-turn tool agents, with the search surface scoped to prompts and tool-boundary middleware: edits are guarded intercepts at the tool boundary, not arbitrary rewriting of agent execution logic.
- **[HAL](https://arxiv.org/abs/2510.11977)** · `Paper` · 2025 · ICLR 2026
  *Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation*
  AI agents have been developed for complex real-world tasks from coding to customer service. But AI agent evaluations suffer from many challenges that undermine our understanding of how well agents really work (Figure 1). We introduce the Holistic Agent Leaderboard (HAL) to address these challenges. We make three main contributions.
- **[The Leaderboard Illusion](https://arxiv.org/abs/2504.20879)** · `Paper` · 2025
  Documents how a prominent leaderboard's playing field gets distorted: undisclosed private testing lets a handful of providers try multiple variants before release and retract scores, so the ranking reflects access to the arena as much as model capability. A concrete, measured case for treating leaderboard position as a claim requiring disclosure of testing conditions.
- **[Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640)** · `Paper` · 2024
  *Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations*
  Treats evaluation as an experiment and imports the statistical literature evaluations had been ignoring. By conceptualizing evaluation questions as drawn from an unseen super-population, it gives formulas for variance, standard errors and the sample sizes needed to detect a given effect — the basis for saying whether two scores actually differ.
- **[tinyBenchmarks](https://arxiv.org/abs/2402.14992)** · `Paper` · 2024 · ICML 2024
  *tinyBenchmarks: evaluating LLMs with fewer examples*
  Shows how to estimate benchmark performance from far fewer examples — for example reproducing MMLU-level estimates with a small subset — which turns evaluation cost into a controllable sampling-design variable rather than a fixed expense. The direct counterweight to "more items is always better".
- **[PPI](https://arxiv.org/abs/2301.09633)** · `Paper` · 2023 · Science 2023
  *Prediction-Powered Inference*
  Prediction-powered inference is a framework for performing valid statistical inference when an experimental dataset is supplemented with predictions from a machine-learning system. The framework yields simple algorithms for computing provably valid confidence intervals for quantities such as means, quantiles, and linear and logistic regression coeficients, without making any assumptions on the machine learning algorithm that supplies the predictions.
- **[PPI-PlusPlus](https://arxiv.org/abs/2311.01453)** · `Paper` · 2023
  *PPI++: Efficient Prediction-Powered Inference*
  We present PPI++: a computationally lightweight methodology for estimation and inference based on a small labeled dataset and a typically much larger dataset of machine-learning predictions. The methods automatically adapt to the quality of available predictions, yielding easy-to-compute confidence sets—for parameters of any dimensionality—that always improve on classical intervals using only the labeled data.
- **[Quantifying Infrastructure Noise in Agentic Coding Evals](https://www.anthropic.com/engineering/infrastructure-noise)** · `Article`
  Anthropic's empirical study showing container resource configuration alone produces 6+ percentage point benchmark swings — often exceeding model-to-model gaps. The 3x threshold finding is the key practical result: scores are stable up to 3x specified resources, but above that agents shift strategy entirely (lean tools vs. heavy dependencies), meaning tight and generous resource limits measure fundamentally different behaviors. Essential reading before interpreting any agentic eval.
- **[Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950)** · `Paper`
  May 2026 position paper formalizing the "Binding Constraint Thesis": for long-horizon tasks among frontier models, harness configuration — context construction, tool interaction, orchestration, verification — binds performance more strongly than model choice, so leaderboard gains get misattributed to the model.
- **[The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules](https://arxiv.org/abs/2611.06116)** · `Paper`
  November 2026 pre-registered study (4 open-weight models × 5 harness configurations × 156 cases, 3,120 episodes scored deterministically from executed tool traces) extending the harness-effect literature from capability to *compliance*: pooled across models the harness moved correct-case rates modestly (87.3–92.1%), but within one model the best-to-worst harness spread was 11.5pp — enough to move it from first to last among the four — while for.
- **[Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666)** · `Paper`
  Proposes twelve concrete reliability metrics across four dimensions (consistency, robustness, predictability, safety), evaluated against 14 agentic models. The central finding — that recent capability gains yield only modest reliability improvements — is the empirical case for investing in harness-layer reliability engineering as a discipline distinct from model selection.

---

[← Back to index](../../README.md) · [简体中文](../zh/metrics-comparability.md)
