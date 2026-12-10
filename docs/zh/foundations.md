# 🧭 基础、综述与立场

> Agent 评测是什么？领域已经形成哪些共识？

- **[Survey on Evaluation of LLM-based Agents](https://arxiv.org/abs/2503.16416)** · `论文` · 2025 · ACL 2025 Findings
  首篇系统的 Agent 评测综述，按五个视角组织：规划与工具使用等核心能力、Web 与 SWE 等应用类基准、通用 Agent 评测、基准的核心维度、评测框架与工具；并指出成本效率、安全与鲁棒性是尚未补足的缺口。
- **[BIG-bench](https://arxiv.org/abs/2206.04615)** · `基准` · 2022
  *Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models*
  450 位作者、132 家机构贡献 204 个任务，刻意瞄准当前模型做不到的事。其结论至今影响基准设计：性能与校准随规模改善但绝对值仍差；渐进提升来自知识型任务，而"突破式"跃升出现在多步任务或脆弱指标上；歧义上下文下的社会偏见通常随规模上升。
- **[HELM](https://arxiv.org/abs/2211.09110)** · `框架` · 2022
  *Holistic Evaluation of Language Models*
  确立多指标评测立场：在 16 个核心场景上同时测 7 项指标（准确率、校准、鲁棒、公平、偏见、毒性、效率），而不只看准确率。此前模型对核心场景的平均覆盖率仅 17.9%，此后达 96.0%，30 个模型在同一场景与指标下标准化对比；并公开全部原始 prompt 与输出。
- **[Characterizing Faults in Agentic AI: A Taxonomy of Types, Symptoms, and Root Causes](https://arxiv.org/abs/2603.06847)** · `论文`
  首个大规模 Agent 故障分类：来自 40 个开源仓库 13602 个 issue，37 类故障、13 类症状、12 类根因；多数失败源于概率生成产物与确定性接口约束不匹配，是结构性 Harness 问题而非模型能力问题。
- **[Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)** · `文章`
  Anthropic 的 Agent 评测指南：轨迹评测、结果评测，以及如何构建本身可靠的评测 Harness。
- **[Designing AI-Resistant Technical Evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations)** · `文章`
  Anthropic 2026-01-21：有能力的模型会让测试本身失效；给出改造方法——转向更长程、需自建工具、需理解环境的任务。
- **[EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** · `仓库`
  语言模型少样本评测事实上的开源 Harness，也是 Open LLM Leaderboard 背后的引擎。它对本书单的价值在于让打分配置可跨团队复现：同一任务、同一提示格式与同一指标定义，任何人都能重跑。
- **[OpenAI Evals](https://github.com/openai/evals)** · `仓库`
  OpenAI 开源的 LLM 与 LLM 系统评测框架及注册表，含一批公开的基准式评测定义。历史上是许多团队搭建第一套内部评测 Harness 时参照的模板。
- **[openai/simple-evals](https://github.com/openai/simple-evals)** · `仓库`
  若干常见评测的刻意极简参考实现。其价值恰在于小：团队可以读完整个打分链路，看清一个基准结果在多大程度上取决于提示措辞、采样与判分选择。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/foundations.md)
