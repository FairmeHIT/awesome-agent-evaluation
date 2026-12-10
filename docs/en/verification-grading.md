# ⚖️ Verification, Grading & Judges

> Who decides success, and how do graders stay calibrated and ungameable?

- **[RewardBench 2](https://arxiv.org/abs/2506.01937)** · `Benchmark` · 2025
  *RewardBench 2: Advancing Reward Model Evaluation*
  Extends reward-model evaluation to harder, more discriminative comparisons, motivated by the observation that progress in evaluation has not kept pace with the use of reward models as training targets. Relevant to agent grading because rubric and reward scoring share the same calibration problem.
- **[Agent-as-a-Judge](https://arxiv.org/abs/2410.10934)** · `Paper` · 2024
  *Agent-as-a-Judge: Evaluate Agents with Agents*
  Argues that outcome-only grading ignores the step-by-step nature of agentic systems while expert review does not scale, then uses agentic systems to grade agentic systems — an extension of LLM-as-a-Judge that yields intermediate feedback across the whole task-solving process rather than a single final verdict.
- **[JudgeBench](https://arxiv.org/abs/2410.12784)** · `Benchmark` · 2024 · ICLR 2025
  *JudgeBench: A Benchmark for Evaluating LLM-based Judges*
  Scrutinizes the reliability of judges themselves, noting that existing benchmarks mostly test alignment with human preference — which is a poor ground truth on harder tasks. JudgeBench instead targets challenging response pairs where crowdsourced preference is unreliable, exposing how much judge quality is assumed rather than measured.
- **[Prometheus 2](https://arxiv.org/abs/2405.01535)** · `Paper` · 2024 · EMNLP 2024
  *Prometheus 2: An Open Source Language Model Specialized in Evaluating Other Language Models*
  Builds an open evaluator model in response to transparency, controllability and affordability limits of using proprietary models as judges. Addresses two concrete defects of existing open evaluators — scores diverging substantially from human scores, and inability to do both direct assessment and pairwise ranking — making it a practical drop-in for judge orchestration.
- **[G-Eval](https://arxiv.org/abs/2303.16634)** · `Paper` · 2023
  *G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment*
  Makes the case for reference-free LLM metrics: BLEU and ROUGE correlate weakly with human judgment on tasks needing creativity and diversity. Proposes chain-of-thought style scoring with GPT-4 and reports better human alignment, establishing the rubric-plus-reasoning pattern later judge systems build on.
- **[MT-Bench / LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)** · `Paper` · 2023 · NeurIPS 2023 Datasets and Benchmarks
  *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*
  The paper that made LLM-as-a-judge a first-class evaluation method and, crucially, catalogued its failure modes — position bias, verbosity bias, self-enhancement bias and limited reasoning — with mitigations, then checked judge agreement against human preferences. Any judge-orchestration design has to answer these four biases.
- **[AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925)** · `Paper`
  Process-level evaluation framework that separates solid solutions from "lucky passes" (regression cycles, blind retries, missing verification) in SWE agent trajectories.
- **[DeepEval](https://github.com/confident-ai/deepeval)** · `Framework`
  The most complete open-source LLM/agent eval framework: 20+ built-in metrics (hallucination, answer relevancy, RAGAs, tool correctness), pytest integration, and a CI-friendly runner. Removes the need to hand-roll eval infrastructure when you need structured, repeatable agent quality gates.
- **[How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/abs/2611.34875)** · `Paper`
  November 2026 measurement of patch minimality: on SWE-bench Verified 11% of an agent patch's code units are unneeded (89% of those alter behavior), with the surplus dominated by tests and docs there but by real code on DeepSWE, varying strongly by model and — on DeepSWE — negatively correlated with resolve rate.
- **[Nautilus Compass](https://github.com/chunxiaoxx/nautilus-compass)** · `Tool`
  Independent verification & judging service for AI-agent claims: preregistered gates, third-party recomputation with per-case evidence, and a public errata/ledger of its own published mistakes. Runs LongMemEval-based memory evals and the PRECOR study on quantization-induced judge degradation.
- **[promptfoo](https://github.com/promptfoo/promptfoo)** · `Tool`
  An open CLI and library for testing prompts, agents and RAGs, with assertion-based grading plus red-teaming and pentesting modes. Practical when the grader should be deterministic assertions first and model-graded rubrics second, and when eval needs to live in CI next to the code.
- **[Ragas](https://github.com/explodinggradients/ragas)** · `Framework`
  An evaluation framework for LLM applications that supplies named, decomposable metrics — notably faithfulness and answer relevance for retrieval-augmented systems — instead of a single opaque score. Useful as a worked example of turning a subjective quality into explicit, separately measurable components.

---

[← Back to index](../../README.md) · [简体中文](../zh/verification-grading.md)
