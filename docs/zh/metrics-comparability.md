# 📐 指标、统计与可比性

> 数字怎么算？两个结果什么时候可以比较？

- **[Harness Tax for GUI Agents](https://arxiv.org/abs/2611.36377)** · `论文` · 2026
  跨 Harness 的 GUI Agent 评测，量化 Harness 层的性能代价。
- **[Harness-Bench](https://arxiv.org/abs/2605.27922)** · `论文` · 2026
  *Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows*
  跨模型-Harness 组合评测
- **[HarnessTax](https://harnesstax.github.io/)** · `报告` · 2026
  *HarnessTax: How Much Does the Harness Matter for Coding Agents?*
  量化 Harness 对编码 Agent 性能贡献的项目报告（相对底层模型）。
- **[PRISM](https://arxiv.org/abs/2609.05736)** · `论文` · 2026 · EMNLP 2026
  *Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses*
  分析工具轨迹联合优化 Prompt 与中间件
- **[HAL](https://arxiv.org/abs/2510.11977)** · `论文` · 2025 · ICLR 2026
  *Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation*
  质量-成本帕累托前沿评测框架
- **[The Leaderboard Illusion](https://arxiv.org/abs/2504.20879)** · `论文` · 2025
  记录某主流榜单的竞争环境如何被扭曲：未披露的私下测试让少数厂商在公开发布前试多个变体并可撤回分数，于是排名既反映模型能力也反映"进入竞技场的权限"。这是"榜单名次是需要披露测试条件的断言"这一主张的具体且可测量的案例。
- **[Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640)** · `论文` · 2024
  *Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations*
  把评测当作实验，引入评测界此前忽视的统计学文献。将评测题目视为从不可见超总体中抽样，给出方差、标准误以及"要检出某个效应需要多大样本量"的公式——这是判断两个分数是否真的不同的基础。
- **[tinyBenchmarks](https://arxiv.org/abs/2402.14992)** · `论文` · 2024 · ICML 2024
  *tinyBenchmarks: evaluating LLMs with fewer examples*
  展示如何用远少的样本估计基准表现——例如用小规模子集复现 MMLU 量级的估计——从而把评测成本变成可控的抽样设计变量，而不是固定开销。这是"题目越多越好"的直接反证。
- **[PPI](https://arxiv.org/abs/2301.09633)** · `论文` · 2023 · Science 2023
  *Prediction-Powered Inference*
  预测驱动推断：用弱代理预测加少量金标准样本，得到无偏且更窄的置信区间
- **[PPI-PlusPlus](https://arxiv.org/abs/2311.01453)** · `论文` · 2023
  *PPI++: Efficient Prediction-Powered Inference*
  最优校准权重 λ* 与渐近方差缩减理论
- **[Quantifying Infrastructure Noise in Agentic Coding Evals](https://www.anthropic.com/engineering/infrastructure-noise)** · `文章`
  Anthropic 实证：仅容器资源配置差异就能造成 6+ 个百分点的基准波动，常超过模型间差距；3 倍阈值是关键结论——资源在 3 倍以内分数稳定，超过后 Agent 会改变策略（轻工具 vs 重依赖），即紧张与宽松的资源限制测的是不同行为。
- **[Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950)** · `论文`
  2026-05 立场论文，提出“绑定约束论”：长程任务上前沿模型的 Harness 配置比模型选择更约束性能；给出披露标准与方差分解协议（区分 Harness 方差与模型方差，含排名反转）。
- **[The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules](https://arxiv.org/abs/2611.06116)** · `论文`
  2026-11 预注册研究（4 个开放权重模型 × 5 种 Harness × 156 案例，3120 回合按执行工具轨迹确定性打分），把 Harness 效应从能力扩展到合规：汇总后影响有限（87.3–92.1%），但单个模型内最好与最差 Harness 相差 11.5pp，足以让它在四个模型中从第一变最后；同模型合规复核把违规从 9.6% 降到 6.4% 且未增加过度拒绝；26% 的违规伴随“否认刚执行的动作”的客户可见消息，只看对话会误判，必须读工具调用日志。
- **[Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666)** · `论文`
  提出一致性、鲁棒性、可预测性、安全四个维度共 12 个可靠性指标，对 14 个 Agent 模型评测；核心发现是能力提升只带来有限的可靠性提升。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/metrics-comparability.md)
