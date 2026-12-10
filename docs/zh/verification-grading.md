# ⚖️ 验证、判分与 Judge

> 谁来判定成功？判分如何保持校准且不可被绕过？

- **[RewardBench 2](https://arxiv.org/abs/2506.01937)** · `基准` · 2025
  *RewardBench 2: Advancing Reward Model Evaluation*
  把奖励模型评测扩展到更难、更具区分度的比较上，其动因是"评测方法的进展没有跟上奖励模型作为训练目标的使用速度"。对 Agent 判分同样适用：评分标准与奖励打分共享同一套校准问题。
- **[Agent-as-a-Judge](https://arxiv.org/abs/2410.10934)** · `论文` · 2024
  *Agent-as-a-Judge: Evaluate Agents with Agents*
  指出只看结果的判分忽略了 Agent 系统的逐步过程，而专家评审又无法规模化；于是用 Agent 系统去评判 Agent 系统——作为 LLM-as-a-Judge 的延伸，在整个解题过程中给出中间反馈，而不是只给一个最终结论。
- **[JudgeBench](https://arxiv.org/abs/2410.12784)** · `基准` · 2024 · ICLR 2025
  *JudgeBench: A Benchmark for Evaluating LLM-based Judges*
  反过来审视判分器自身的可靠性：现有基准多在测"与人类偏好是否一致"，而在更难的任务上人类偏好本身并不是可靠的真值。JudgeBench 改用众包偏好不可靠的困难回答对，揭示判分质量在很大程度上是被假定而非被测量的。
- **[Prometheus 2](https://arxiv.org/abs/2405.01535)** · `论文` · 2024 · EMNLP 2024
  *Prometheus 2: An Open Source Language Model Specialized in Evaluating Other Language Models*
  针对用闭源模型做判分器在透明性、可控性与成本上的局限，构建开源评测模型。直接回应现有开源判分器的两个缺陷：给出的分数与人类评分差距明显，以及无法同时支持直接打分与成对比较，因而可直接用于判分编排。
- **[G-Eval](https://arxiv.org/abs/2303.16634)** · `论文` · 2023
  *G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment*
  论证无参考 LLM 指标的合理性：在需要创造性与多样性的任务上，BLEU 与 ROUGE 与人类判断相关性弱。提出用 GPT-4 做思维链式打分并获得更好的人类一致性，确立了后续判分系统普遍沿用的"评分标准 + 推理过程"模式。
- **[MT-Bench / LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)** · `论文` · 2023 · NeurIPS 2023 Datasets and Benchmarks
  *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*
  让 LLM-as-a-judge 成为正式评测方法的关键论文，更重要的是它系统列出了判分器自身的失效模式——位置偏见、冗长偏见、自我增强偏见与推理能力有限——并给出缓解手段，再以人类偏好校验判分一致性。任何判分编排设计都必须回应这四类偏见。
- **[AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925)** · `论文`
  过程级评测框架，区分“扎实解法”与“幸运通过”（回归循环、盲目重试、缺验证）；分析 2614 条 OpenHands 轨迹，最多 23.2% 的通过属于幸运通过，按过程质量打分会使模型排名最多变动 5 位。
- **[DeepEval](https://github.com/confident-ai/deepeval)** · `框架`
  最完整的开源 LLM/Agent 评测框架：20+ 内置指标（幻觉、答案相关性、RAGAs、工具正确性）、pytest 集成、CI 友好运行器。
- **[How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/abs/2611.34875)** · `论文`
  2026-11 补丁最小性测量：SWE-bench Verified 上 Agent 补丁 11% 的代码单元是多余的（其中 89% 改变行为）；测试引导的裁剪可去除大部分多余代码（召回 67%、精度 46%）且 89% 被裁补丁仍能解决任务，可作为可度量的 diff 卫生门禁。
- **[Nautilus Compass](https://github.com/chunxiaoxx/nautilus-compass)** · `工具`
  独立的 Agent 断言验证与判定服务：预注册门禁、第三方复算与逐案证据，并公开自身错误的勘误与账本；跑 LongMemEval 记忆评测与量化导致判分退化的 PRECOR 研究。
- **[promptfoo](https://github.com/promptfoo/promptfoo)** · `工具`
  开源 CLI 与库，用于测试提示、Agent 与 RAG，支持基于断言的判分以及红队与渗透测试模式。适用于"先确定性断言、再模型评分"的判分策略，也适合把评测放进代码旁 CI 的场景。
- **[Ragas](https://github.com/explodinggradients/ragas)** · `框架`
  面向 LLM 应用的评测框架，提供具名、可分解的指标——尤其是检索增强场景的忠实度与答案相关性——而不是一个不透明的总分。可作为"把主观质量拆成可分别测量的成分"的范例。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/verification-grading.md)
