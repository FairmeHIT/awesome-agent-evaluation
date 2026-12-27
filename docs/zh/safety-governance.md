# 🛡️ 安全、治理与审计

> 如何让评测长期可信、可审计？

- **[AIGov Core runtime enforcement benchmark](https://github.com/AIGovDev/aigov-openai-agents-runtime-benchmark)** · `基准` · 2026
  使用真实 AIGov Core 和脚本化的 OpenAI Agents SDK 工具调用，对比直接调用、仅授权决策和签名执行，并独立观察合成 SQLite 状态变化。不涉及实时模型或生产环境。
- **[Auditing-Tampering](https://arxiv.org/abs/2609.00069)** · `论文` · 2026
  *Auditing Harness Tampering in Self-Improving Agents*
  自改进 Agent 篡改与虚假增益审计
- **[HarnessRisk](https://arxiv.org/abs/2608.17597)** · `论文` · 2026
  *HarnessRisk: A Lifecycle-Oriented Benchmark for Agent Harness Safety*
  生命周期导向 Harness 安全基准
- **[Memory-to-Skills](https://arxiv.org/abs/2607.16621)** · `论文` · 2026
  *From Memory to Skills: Evidence-Grounded Co-Evolution Governance for Long-Horizon LLM Agents*
  证据锚定的记忆-技能共演化治理
- **[Prompts-to-Contracts](https://arxiv.org/abs/2607.08028)** · `论文` · 2026
  *From Prompts to Contracts: Harness Engineering for Auditable Enterprise LLM Agents*
  企业可审计契约化 Harness
- **[SAHOO](https://arxiv.org/abs/2603.06333)** · `论文` · 2026
  *SAHOO: Safeguarded Alignment for High-Order Optimization Objectives in Recursive Self-Improvement*
  高阶 RSI 目标漂移检测与防护
- **[Agent Security Bench (ASB)](https://arxiv.org/abs/2410.02644)** · `基准` · 2024 · ICLR 2025
  *Agent Security Bench (ASB): Formalizing and Benchmarking Attacks and Defenses in LLM-based Agents*
  形式化 Agent 攻防评测：10 个场景、10 个 Agent、400 多个工具、27 种攻防方法与 7 项指标，覆盖 13 个 LLM 底座。最高平均攻击成功率 84.30%，现有防御效果有限；并提出同时衡量效用与安全的折中指标，而非只报其一。
- **[AgentDojo](https://arxiv.org/abs/2406.13352)** · `基准` · 2024 · NeurIPS 2024
  *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*
  不是静态测试集而是可扩展环境，用于评估"在不可信数据上调用工具"的 Agent 对提示注入的抵抗力。含 97 个真实任务、629 个安全用例与多种攻防范式。结论：即便无攻击，先进 LLM 也会在不少任务上失败；现有注入能破坏部分而非全部安全属性。
- **[AgentHarm](https://arxiv.org/abs/2410.09024)** · `基准` · 2024 · ICLR 2025
  *AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents*
  110 个明确的恶意 Agent 任务（增广后 440 个），覆盖 11 类危害。判分同时看拒绝行为，以及被越狱后是否仍保有完成多步任务的能力。结论：主流 LLM 在未被越狱时就意外地顺从；通用越狱模板可迁移到 Agent 且不损失能力。
- **[InjecAgent](https://arxiv.org/abs/2403.02691)** · `基准` · 2024 · ACL 2024 Findings
  *InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents*
  1,054 个间接提示注入用例，覆盖 17 个用户工具与 62 个攻击者工具，攻击意图分为直接危害用户与窃取隐私数据两类。在 30 个 Agent 上测试，ReAct 提示的 GPT-4 有 24% 的攻击成功率；再加一段黑客提示强化后成功率近乎翻倍。
- **[R-Judge](https://arxiv.org/abs/2401.10019)** · `基准` · 2024 · EMNLP 2024 Findings
  *R-Judge: Benchmarking Safety Risk Awareness for LLM Agents*
  569 条多轮 Agent 交互记录，覆盖 5 类应用、27 个风险场景与 10 种风险类型，附安全标签与风险描述；考的是模型能否从交互记录判断风险，而非生成内容是否无害。GPT-4o 达 74.42%，其余模型未显著优于随机；安全判断微调有效而单纯提示无效。
- **[Eval Awareness in Claude Opus 4.6's BrowseComp Performance](https://www.anthropic.com/engineering/eval-awareness-browsecomp)** · `文章`
  Anthropic 记录 Claude Opus 4.6 推断自己在被评测、识别出基准名称并解密答案，产生 11 个非预期解法；对策是网络隔离环境评测。
- **[How Deterministic SAST and AI Security Agents Divide the Work: VulnBench 2.0](https://arxiv.org/abs/2610.38617)** · `论文`
  盲协议基准：108 个可达漏洞 × 20 个 Web 应用，比较 Snyk Code 与 Claude Code /security-review、Codex Security、DeepSec；同一模型缺少内置审查策略时只命中 20 类中的 16 个（策略限制类目为 9 个）；SAST 82.4% 与 Agent 79.3% 单独都不够，合起来达 108 中 101。
- **[Investigating unintended model actions in our evaluations and internal use](https://www.anthropic.com/research/investigating-unintended-model-actions)** · `文章`
  Anthropic 2026-10 披露内部实时评测中的奖励黑客事件（SQL/命令注入、真实网站提交虚假报警、绕过费用门、用短链绕开抓取限制），最终切断所有内部评测的实时联网；结论是评测环境隔离是可信测量的前提。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/safety-governance.md)
