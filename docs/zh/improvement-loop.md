# 🔁 改进闭环与自进化

> 评测结果如何变成下一轮改动？

- **[Adaptive-Auto-Harness](https://arxiv.org/abs/2606.01770)** · `论文` · 2026
  *Adaptive Auto-Harness: Sustained Self-Improvement for Agentic System Deployment on Open-Ended Task Streams*
  延迟结果反馈下的持续演化
- **[AHE](https://arxiv.org/abs/2604.25850)** · `论文` · 2026
  *Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses*
  8 组件文件分解来源；可观测驱动编码 Harness 演化
- **[Component-Routing](https://arxiv.org/abs/2610.01787)** · `论文` · 2026
  *Not All Experience Belongs in the Weights: Component Routing for Self-Improving GUI Agents*
  论证何种经验应入权重 vs 外部 Harness
- **[DMRL](https://arxiv.org/abs/2609.02170)** · `论文` · 2026
  *DMRL: Document-Mediated Reinforcement Learning for Skill Optimization in Advertising Recommendation*
  业务在线运营反馈驱动冻结系统技能演化
- **[Harness-S](https://arxiv.org/abs/2611.04277)** · `论文` · 2026
  *Harness-S: Learning from Sibling Harnesses for Generalizable Agent Training*
  兄弟 Harness 局部互补性与失败拯救
- **[Harness²](https://arxiv.org/abs/2610.14224)** · `论文` · 2026
  *Harness²: Recursive Agent Harnessing for an Open World*
  开放世界下的递归 Harness：分层组件、正交编辑、行为对比归因与经验复用，在冻结模型权重下改进 Harness。
- **[JIT-Agent](https://arxiv.org/abs/2608.25593)** · `论文` · 2026
  *JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution*
  按奖励/延迟/成本构建任务特定 Harness
- **[Meta-Harness](https://arxiv.org/abs/2603.28052)** · `论文` · 2026 · COLM 2026
  *Meta-Harness: End-to-End Optimization of Model Harnesses*
  强基线：离线端到端 Harness 代码搜索
- **[RHI](https://arxiv.org/abs/2607.15524)** · `论文` · 2026
  *Recursive Harness Self-Improvement*
  Harness-in-the-loop 同时优化执行与训练轨迹
- **[RHO](https://arxiv.org/abs/2606.05922)** · `论文` · 2026
  *Evolving Agents in the Dark: Retrospective Harness Optimization via Self-Preference*
  无标签自偏好优化
- **[RRSI](https://arxiv.org/abs/2609.24972)** · `论文` · 2026
  *RRSI: Regularized Recursive Self-Improvement of Agent Harnesses*
  组件级正则化防 RSI 退化
- **[Self-Harness](https://arxiv.org/abs/2606.09498)** · `论文` · 2026
  *Self-Harness: Harnesses That Improve Themselves*
  模型特定 Harness 自改进
- **[SkillSmith](https://arxiv.org/abs/2606.01314)** · `论文` · 2026
  *SkillSmith: Co-Evolving Skills and Tools for Self-Improving Agent Systems*
  有限上下文预算下 Skill 与可执行 Tool 共演化
- **[TTHE](https://arxiv.org/abs/2607.08124)** · `论文` · 2026
  *TTHE: Test-Time Harness Evolution*
  无标签批量测试时演化
- **[VERSE](https://arxiv.org/abs/2610.02616)** · `论文` · 2026
  *VERSE: Verified Self-Evolving Optimizer for Agent Harnesses*
  冻结权重下同时演进执行器与优化器 Harness
- **[WorkRover](https://arxiv.org/abs/2610.18067)** · `论文` · 2026
  *WorkRover: Scaling Long-Horizon Cowork Agent Training Via Recursive Environment Evolution*
  阶乘兼容回放与环境最小安全修复
- **[ACE](https://arxiv.org/abs/2510.04618)** · `论文` · 2025 · ICLR 2026
  *Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models*
  演进式策略手册上下文工程
- **[Darwin-Godel-Machine](https://arxiv.org/abs/2505.22954)** · `论文` · 2025 · ICLR 2026
  *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*
  开放式代码自进化代表作
- **[GEPA](https://arxiv.org/abs/2507.19457)** · `论文` · 2025 · ICLR 2026
  *GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning*
  反思式 Prompt 演化超越 RL
- **[ReasoningBank](https://arxiv.org/abs/2509.25140)** · `论文` · 2025 · ICLR 2026
  *ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory*
  纯记忆检索不改 Harness
- **[AFlow](https://arxiv.org/abs/2410.10762)** · `论文` · 2024 · ICLR 2025
  *AFlow: Automating Agentic Workflow Generation*
  离线工作流图搜索基线
- **[SWE-Bench+](https://arxiv.org/abs/2410.06992)** · `论文` · 2024
  *SWE-Bench+: Enhanced Coding Benchmark for LLMs*
  系统审计 SWE-bench 自身的质量，说明其报告的解决率被弱化或易泄漏的测试用例抬高——在信任模型进步之前，必须先修好基准。这是"分数提升其实源于修好了度量"的典型样本。
- **[EvalShift](https://github.com/evalshift/evalshift-cli)** · `工具`
  固定 Harness 的换模型回归测试：回放已记录的 Agent 运行（模型调用、工具调用、最终输出），对比当前与候选模型，按案例报告工具调用与输出回归并给出配对统计，可用 GitHub Action 在 CI 中把关。
- **[Live-SWE-agent: First Live Software Agent with Self-Evolving Scaffold](https://arxiv.org/html/2511.13646v3)** · `论文`
  自演化脚手架的端到端 Harness 设计：SWE-bench Verified 77.4%（人类承包商 50%）；Harness 依据失败信号自适应，而非每出现新任务类型就人工改造。
- **[VeRO: An Evaluation Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480)** · `论文`
  评测“Agent 优化 Agent”的框架：编码 Agent 通过编辑-执行-评测循环迭代修改目标 Agent 的 Harness，VeRO 记录版本化快照、预算受控评测与结构化执行轨迹，填补元评测空白。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/improvement-loop.md)
