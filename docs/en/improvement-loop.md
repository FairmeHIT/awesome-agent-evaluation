# 🔁 Improvement Loops & Self-Evolution

> How do evaluation results turn into the next change?

- **[Adaptive-Auto-Harness](https://arxiv.org/abs/2606.01770)** · `Paper` · 2026
  *Adaptive Auto-Harness: Sustained Self-Improvement for Agentic System Deployment on Open-Ended Task Streams*
  Auto-harness systems improve LLM agents by adapting prompts, skills, tools, and supporting infrastructure from execution feedback. Sustaining these gains on open-ended task streams requires handling growing histories, heterogeneous tasks, and shifting distributions. We introduce Adaptive Auto-Harness, a unified framework that separates persistent evolution workspaces from deployable harnesses and supports interchangeable evolution procedures.
- **[AHE](https://arxiv.org/abs/2604.25850)** · `Paper` · 2026
  *Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses*
  Harnesses are now central to agent performance, mediating how models interact with tools and execution environments. Yet harness engineering remains a manual craft, because automating it faces a heterogeneous action space across editable components, voluminous trajectories that bury actionable signal, and edits whose effect is hard to attribute.
- **[Component-Routing](https://arxiv.org/abs/2610.01787)** · `Paper` · 2026
  *Not All Experience Belongs in the Weights: Component Routing for Self-Improving GUI Agents*
  Self-improving GUI agents keep the trajectories they produce and return them to the agent, by fine-tuning or by retrieval into the prompt, and studies that compare the two destinations disagree. We attribute this to the unit of experience: a trajectory bundles items with different properties, so a conclusion about the bundle depends on its mix.
- **[DMRL](https://arxiv.org/abs/2609.02170)** · `Paper` · 2026
  *DMRL: Document-Mediated Reinforcement Learning for Skill Optimization in Advertising Recommendation*
  Advertising recommendation requires continuously tuning complex system parameters while balancing commercial returns and user experience. Recent work has introduced large language models (LLMs) with skill documents to assist this labor-intensive process, but skill optimization remains largely prompt-driven, lacking a principled mechanism to attribute rewards to specific document edits.
- **[Harness-S](https://arxiv.org/abs/2611.04277)** · `Paper` · 2026
  *Harness-S: Learning from Sibling Harnesses for Generalizable Agent Training*
  Execution resources can evolve jointly with the policy or be allocated during its training. Co-Harness and WHALE alternate harness and model optimization, while HarnessForge evolves coupled harness–policy systems (Chen et al., 2026c; Kim et al., 2026; Chen et al., 2026a). HarnessBandit instead schedules one harness per optimizer step using learnability and cross-harness transferability signals (Wei et al., 2026).
- **[Harness²](https://arxiv.org/abs/2610.14224)** · `Paper` · 2026
  *Harness²: Recursive Agent Harnessing for an Open World*
  Recursive agent harnessing for an open world: a layered harness with orthogonal INV/DOM edits, behavioural contrast attribution and experience reuse under frozen model weights.
- **[JIT-Agent](https://arxiv.org/abs/2608.25593)** · `Paper` · 2026
  *JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution*
  Agent capability is not determined by the model alone. The agent harness, encompassing memory management, planning strategy, action protocol, and tool/skill orchestration, can dominate the contribution of the underlying foundation model. Yet harness design remains manual, task-specific, and fundamentally unscalable.
- **[Meta-Harness](https://arxiv.org/abs/2603.28052)** · `Paper` · 2026 · COLM 2026
  *Meta-Harness: End-to-End Optimization of Model Harnesses*
  The performance of large language model (LLM) systems depends not only on model weights, but also on their harness: the code that determines what information to store, retrieve, and present to the model. Yet harnesses are still designed largely by hand, and existing text optimizers are poorly matched to this setting because they compress feedback too aggressively: they are memoryless, condition only on scalar scores, or restrict feedback to short templates or summaries.
- **[RHI](https://arxiv.org/abs/2607.15524)** · `Paper` · 2026
  *Recursive Harness Self-Improvement*
  Figure 14 | Distributions of normalized cost, output tokens, and cache read/write across the 30 ML synthetic tasks. The boxplots show that the distributional trends are consistent with the mean values reported in Figures 5b, 6c, and 7e.
- **[RHO](https://arxiv.org/abs/2606.05922)** · `Paper` · 2026
  *Evolving Agents in the Dark: Retrospective Harness Optimization via Self-Preference*
  AI agents rely on a harness of skills, tools, and workflows to solve complex problems. Continually improving this harness is essential for adapting to new tasks.
- **[RRSI](https://arxiv.org/abs/2609.24972)** · `Paper` · 2026
  *RRSI: Regularized Recursive Self-Improvement of Agent Harnesses*
  Table 9 | The final harness of the two strongest prior harnesses against ours, all evolved on Harvey LAB from the same base harness under the same policy and budget.
- **[Self-Harness](https://arxiv.org/abs/2606.09498)** · `Paper` · 2026
  *Self-Harness: Harnesses That Improve Themselves*
  The erformance of LLM-based a ents is jointl sha ed b their base models and the harnesses that <sub>me</sub>di<sub>a</sub>t<sub>e</sub> th<sub>e</sub>i<sub>r</sub> i<sub>n</sub>t<sub>erac</sub>ti<sub>on</sub> <sub>w</sub>ith th<sub>e</sub> <sub>env</sub>i<sub>ronmen</sub>t<sub>.</sub> B<sub>ecause</sub> dif<sub>eren</sub>t <sub>mo</sub>d<sub>e</sub>l<sub>s</sub> <sub>ex</sub>hibit di<sub>s</sub>ti<sub>nc</sub>t.
- **[SkillSmith](https://arxiv.org/abs/2606.01314)** · `Paper` · 2026
  *SkillSmith: Co-Evolving Skills and Tools for Self-Improving Agent Systems*
  LLM agents increasingly store capabilities in external skill and tool libraries. Libraries can grow, but execution must fit a finite context window and improvement consumes a finite iteration budget. We formulate external-policy evolution under these two budgets and introduce SKILLSMITH. A skill ecosystem allocates context through replicator dynamics, using randomized masking and Bayesian estimation to learn skill effects and interactions.
- **[TTHE](https://arxiv.org/abs/2607.08124)** · `Paper` · 2026
  *TTHE: Test-Time Harness Evolution*
  The behavior of an LLM agent is determined not only by the underlying model, but also by its harness: the executable program that constructs context, invokes tools, verifies intermediate results, and recovers from failures. Existing approaches typically optimize harnesses on training or development data and freeze the resulting programs at test time, limiting adaptation to shifts in task distributions, failure modes, and tool interactions.
- **[VERSE](https://arxiv.org/abs/2610.02616)** · `Paper` · 2026
  *VERSE: Verified Self-Evolving Optimizer for Agent Harnesses*
  Harness evolution improves an LLM agent’s prompts, tools, and workflow, while the optimizer’s own tools and procedures often remain fixed. We study whether an optimizer can improve another agent more effectively by also improving how it diagnoses failures, develops edits, and tests their effects. Two observations guide our design.
- **[WorkRover](https://arxiv.org/abs/2610.18067)** · `Paper` · 2026
  *WorkRover: Scaling Long-Horizon Cowork Agent Training Via Recursive Environment Evolution*
  Scaling interactive environments has become increasingly important for training long-horizon agents through reinforcement learning. These environments often require further testing and refinement after initial generation, and correcting defects in a task may also require updating its work context and verifier.
- **[ACE](https://arxiv.org/abs/2510.04618)** · `Paper` · 2025 · ICLR 2026
  *Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models*
  Large language model (LLM) applications such as agents and domain-specific reasoning increasingly rely on context adaptation: modifying inputs with instructions, strategies, or evidence, rather than weight updates. Prior approaches improve usability but often suffer from brevity bias, which drops domain insights for concise summaries, and from context collapse, where iterative rewriting erodes details over time.
- **[Darwin-Godel-Machine](https://arxiv.org/abs/2505.22954)** · `Paper` · 2025 · ICLR 2026
  *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*
  Today's AI systems have human-designed, fixed architectures and cannot autonomously and continuously improve themselves. The advance of AI could itself be automated. If done safely, that would accelerate AI development and allow us to reap its benefits much sooner. Meta-learning can automate the discovery of novel algorithms, but is limited by first-order improvements and the human design of a suitable search space.
- **[GEPA](https://arxiv.org/abs/2507.19457)** · `Paper` · 2025 · ICLR 2026
  *GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning*
  Large language models (LLMs) are increasingly adapted to downstream tasks via reinforcement learning (RL) methods like Group Relative Policy Optimization (GRPO), which often require thousands of rollouts to learn new tasks. We argue that the interpretable nature of language often provides a much richer learning medium for LLMs, compared to policy gradients derived from sparse, scalar rewards.
- **[ReasoningBank](https://arxiv.org/abs/2509.25140)** · `Paper` · 2025 · ICLR 2026
  *ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory*
  We used LLMs as a general-purpose writing assist tool during the preparation of this submission. Specifically, LLMs were employed for polishing the clarity and readability of text (e.g., refining sentence structure, improving grammar, and shortening overly verbose phrasing). All research ideas, methodology design, experiments, analyses, and final writing decisions were conceived, implemented, and validated solely by the authors.
- **[AFlow](https://arxiv.org/abs/2410.10762)** · `Paper` · 2024 · ICLR 2025
  *AFlow: Automating Agentic Workflow Generation*
  Large language models (LLMs) have demonstrated remarkable potential in solving complex tasks across diverse domains, typically by employing agentic workflows that follow detailed instructions and operational sequences. However, constructing these workflows requires significant human effort, limiting scalability and generalizability.
- **[SWE-Bench+](https://arxiv.org/abs/2410.06992)** · `Paper` · 2024
  *SWE-Bench+: Enhanced Coding Benchmark for LLMs*
  Systematically audits the quality of SWE-bench itself and shows that reported solution rates are inflated by weak or leakage-prone test cases — the benchmark needed fixing before model progress on it could be trusted. The canonical example of a result that only improves because the measurement was repaired.
- **[EvalShift](https://github.com/evalshift/evalshift-cli)** · `Tool`
  Model-swap regression testing with the harness held fixed: replays recorded agent runs (model calls, tool calls, final output) on the current and a candidate model and reports per-case tool-call and output regressions with paired statistics. Useful when the harness stays and the model underneath it changes, the opposite case to harness-comparison studies; a GitHub Action can gate the switch in CI.
- **[Live-SWE-agent: First Live Software Agent with Self-Evolving Scaffold](https://arxiv.org/html/2511.13646v3)** · `Paper`
  Demonstrates end-to-end harness design for production software engineering: 77.4% solve rate on SWE-bench Verified (vs. 50% from human contractors). The key insight is the self-evolving scaffold — the harness itself adapts based on failure signals rather than requiring manual engineering each time a new task class emerges. Shows the upper-bound of what specialized harness design can achieve.
- **[VeRO: An Evaluation Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480)** · `Paper`
  Framework for evaluating agent-on-agent optimization cycles: a coding agent iteratively modifies a target agent's harness (prompts, tools, configuration) through edit-execute-evaluate loops while VeRO captures versioned agent snapshots, budget-controlled evaluation, and structured execution traces.

---

[← Back to index](../../README.md) · [简体中文](../zh/improvement-loop.md)
