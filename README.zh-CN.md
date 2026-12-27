<div align="center">

# Awesome Agent Evaluation

**Agent 评测公开资源的中英双语索引——论文、基准、框架、工具、文章与报告。**

按十阶段评测流水线组织：评什么、怎么可复现地跑、谁来判分、以及一个分数如何变成下一轮改进。

**直达：** [评测流水线地图](#pipeline-map) · [从这里开始](#start-here) · [按阶段浏览](#browse-by-stage)

<img alt="scope" src="https://img.shields.io/badge/scope-public%20resources-informational">
<img alt="license" src="https://img.shields.io/badge/license-MIT-green">
<img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen">

</div>

> **收录范围。** 所有条目均可从公开链接获取；不收录任何内部、未公开或私有材料。摘要是对所链接来源的简要概括，其中的数字与结论均来自该来源。

## 目录

- [🗺️ 评测流水线地图](#pipeline-map)
- [✨ 从这里开始](#start-here)
- [📂 按阶段浏览](#browse-by-stage)
- [图例](#legend)
- [参与贡献](#contributing)
- [许可证](#license)

<a id="pipeline-map"></a>

## 🗺️ 评测流水线地图

| # | 阶段 | 回答的问题 |
|---|---|---|
| 1 | [🧭 基础、综述与立场](docs/zh/foundations.md) | Agent 评测是什么？领域已经形成哪些共识？ |
| 2 | [📋 任务与基准](docs/zh/task-benchmark.md) | 让 agent 做什么？任务如何版本化与审计？ |
| 3 | [📦 执行、沙箱与隔离](docs/zh/execution-isolation.md) | 如何可复现地跑 trial，且不让环境污染结果？ |
| 4 | [🔍 观测、轨迹与证据](docs/zh/observation-evidence.md) | 如何知道发生了什么？每类证据能证明什么？ |
| 5 | [⚖️ 验证、判分与 Judge](docs/zh/verification-grading.md) | 谁来判定成功？判分如何保持校准且不可被绕过？ |
| 6 | [📐 指标、统计与可比性](docs/zh/metrics-comparability.md) | 数字怎么算？两个结果什么时候可以比较？ |
| 7 | [💸 成本、时延与效率](docs/zh/efficiency-cost.md) | 一个结果要花多少时间、token 与金钱？ |
| 8 | [🔁 改进闭环与自进化](docs/zh/improvement-loop.md) | 评测结果如何变成下一轮改动？ |
| 9 | [🛡️ 安全、治理与审计](docs/zh/safety-governance.md) | 如何让评测长期可信、可审计？ |
| 10 | [🚀 平台与生产实践](docs/zh/platform-production.md) | 这套东西在生产里怎么跑？ |

<a id="start-here"></a>

## ✨ 从这里开始

*   [📄 AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925) - 在 SWE 轨迹中区分扎实解法与幸运通过
*   [📝 Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) - Anthropic 指南：轨迹与结果评测，以及如何让 Harness 本身可靠
*   [📄 HAL](https://arxiv.org/abs/2510.11977) - 质量-成本帕累托前沿的评测基础设施
*   [📄 Harness-Bench](https://arxiv.org/abs/2605.27922) - 跨模型比较原生 Harness 在真实工作任务上的表现
*   [🧱 Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - 英国 AISI 的评测框架，面向黑盒 Agent 目标
*   [📊 Terminal-Bench](https://github.com/laude-institute/terminal-bench) - 终端 Agent 事实上的基准与执行 Harness

<a id="browse-by-stage"></a>

## 📂 按阶段浏览

### 🧭 基础、综述与立场

*Agent 评测是什么？领域已经形成哪些共识？ [浏览全部 →](docs/zh/foundations.md)*

*   [📄 Survey on Evaluation of LLM-based Agents](https://arxiv.org/abs/2503.16416) - 首篇系统的 Agent 评测综述，按五个视角组织
*   [📊 BIG-bench](https://arxiv.org/abs/2206.04615) - 450 位作者的 204 个任务，专挑模型做不到的
*   [🧱 HELM](https://arxiv.org/abs/2211.09110) - 多指标评测立场：7 项指标、16 个核心场景
*   [📄 Characterizing Faults in Agentic AI: A Taxonomy of Types, Symptoms, and Root Causes](https://arxiv.org/abs/2603.06847) - 基于 40 个仓库 13,602 个 issue 的故障分类
*   [📝 Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) - Anthropic 指南：轨迹与结果评测，以及如何让 Harness 本身可靠
*   [📝 Designing AI-Resistant Technical Evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations) - 设计模型变强后仍具区分度的评测
*   [📦 EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) - Open LLM Leaderboard 背后的开源 Harness
*   [📦 OpenAI Evals](https://github.com/openai/evals) - OpenAI 的开源评测框架与公开评测注册表
*   [📦 openai/simple-evals](https://github.com/openai/simple-evals) - 刻意极简的常见评测参考实现

### 📋 任务与基准

*让 agent 做什么？任务如何版本化与审计？ [浏览全部 →](docs/zh/task-benchmark.md)*

*   [📊 Multi-SWE-bench](https://arxiv.org/abs/2504.02605) - 七种语言、68 位专家标注的 1,632 个实例
*   [📊 SWE-Lancer](https://arxiv.org/abs/2502.12115) - 1,400 个 Upwork 任务，按金额口径判分
*   [📊 AgentBoard](https://arxiv.org/abs/2401.13178) - 在成功率之外增加细粒度进度率
*   [📊 AndroidWorld](https://arxiv.org/abs/2405.14573) - 20 个真实应用上的 116 个动态参数化任务
*   [📊 AssistantBench](https://arxiv.org/abs/2407.15711) - 214 个真实网页任务，无模型超过 26 分
*   [📊 BALROG](https://arxiv.org/abs/2411.13543) - 从数秒到数年的游戏，部分模型加视觉更差
*   [📊 CORE-Bench](https://arxiv.org/abs/2409.11363) - 90 篇论文的 270 个复现任务，最强 Agent 21%
*   [📊 MLE-bench](https://arxiv.org/abs/2410.07095) - 75 个 Kaggle 竞赛，最佳组合 16.9% 达铜牌
*   [📊 OSWorld](https://arxiv.org/abs/2404.07972) - 真实操作系统任务，人类 72.36%，最佳模型 12.24%
*   [📊 tau-bench](https://arxiv.org/abs/2406.12045) - 模拟用户对话，按最终数据库状态判分
*   [📊 TheAgentCompany](https://arxiv.org/abs/2412.14161) - 模拟软件公司，最强 Agent 完成 30%
*   [📊 VisualWebArena](https://arxiv.org/abs/2401.13649) - 视觉接地网页任务，让观测模态成为变量
*   [📊 WorkArena](https://arxiv.org/abs/2403.07718) - 企业级 ServiceNow 工作流上的 33 个任务
*   [📊 AgentBench](https://arxiv.org/abs/2308.03688) - 8 个交互环境，测 LLM 作为 Agent 的能力
*   [📊 GAIA](https://arxiv.org/abs/2311.12983) - 466 题：人类 92%，GPT-4 加插件 15%
*   [📊 Mind2Web](https://arxiv.org/abs/2306.06070) - 137 个真实网站的 2,000+ 任务，测泛化
*   [📊 SWE-bench](https://arxiv.org/abs/2310.06770) - 2,294 个真实 issue，发布时最强模型仅解 1.96%
*   [📊 WebArena](https://arxiv.org/abs/2307.13854) - 自托管网页环境，最佳 Agent 14.41%，人类 78.24%
*   [📊 Accio-org/RealReplicaBench](https://github.com/Accio-org/RealReplicaBench) - 由真实复现任务构成的基准
*   [📊 Claw-Eval](https://github.com/claw-eval/claw-eval) - 面向命令行 Agent 工作流的评测 Harness
*   [📄 ComplexMCP](https://arxiv.org/abs/2605.10787) - 在复杂 MCP 工具图上评测 Agent
*   [📊 LevelBench-100](https://github.com/levelcfo/levelbench-100) - 100 道题构成的难度阶梯
*   [📄 OccuBench: Evaluating AI Agents on Real-World Professional Tasks via Language World Models](https://arxiv.org/abs/2604.10866) - 以真实职业任务为场景的职业基准
*   [📄 SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384) - 度量长程任务中的奖励作弊
*   [📄 StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/abs/2606.19613) - 对编码 Agent 做长会话压力测试
*   [📊 STATE-Bench](https://github.com/microsoft/STATE-Bench) - 评测有状态、长时运行的 Agent 任务
*   [📊 SWE-bench](https://www.swebench.com) - 编码 Agent 评测的参考任务族
*   [📊 tau-bench](https://github.com/sierra-research/tau-bench) - 工具-Agent-用户交互，按结果状态判分
*   [📊 Terminal-Bench](https://github.com/laude-institute/terminal-bench) - 终端 Agent 事实上的基准与执行 Harness

### 📦 执行、沙箱与隔离

*如何可复现地跑 trial，且不让环境污染结果？ [浏览全部 →](docs/zh/execution-isolation.md)*

*   [🧱 BrowserGym](https://arxiv.org/abs/2412.05467) - 跨网页基准统一的观测与动作空间
*   [🧱 OpenHands](https://arxiv.org/abs/2407.16741) - 带沙箱的 Agent 平台，常被复用为基准脚手架
*   [🔧 AgentProbe](https://github.com/chhayankjain/agentprobe-toolkit) - 在受控扰动下探测 Agent 行为
*   [🧱 Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - 英国 AISI 的评测框架，面向黑盒 Agent 目标

### 🔍 观测、轨迹与证据

*如何知道发生了什么？每类证据能证明什么？ [浏览全部 →](docs/zh/observation-evidence.md)*

*   [📄 AgentSight](https://arxiv.org/abs/2508.02736) - eBPF 边界追踪，把意图与系统影响关联起来
*   [📄 AgentOps](https://arxiv.org/abs/2411.05285) - 梳理 Agent 全生命周期必须追踪的产物
*   [📄 Watson](https://arxiv.org/abs/2411.03455) - 认知可观测性：检视推理过程而非只看输入输出
*   [🔧 Arize Phoenix](https://github.com/Arize-ai/phoenix) - 对已记录轨迹做评测，可对真实流量回归
*   [🔧 Langfuse](https://github.com/langfuse/langfuse) - 开源追踪平台，把轨迹当作一等产物
*   [🧱 OpenInference](https://github.com/Arize-ai/openinference) - 规定 LLM/Agent span 应含字段的语义约定
*   [🔧 OpenLLMetry](https://github.com/traceloop/openllmetry) - OpenTelemetry 埋点，让 Agent 轨迹接入现有后端

### ⚖️ 验证、判分与 Judge

*谁来判定成功？判分如何保持校准且不可被绕过？ [浏览全部 →](docs/zh/verification-grading.md)*

*   [📊 RewardBench 2](https://arxiv.org/abs/2506.01937) - 更难、更具区分度的奖励模型比较
*   [📄 Agent-as-a-Judge](https://arxiv.org/abs/2410.10934) - 用 Agent 评判 Agent，给出过程级中间反馈
*   [📊 JudgeBench](https://arxiv.org/abs/2410.12784) - 在众包偏好不可靠处检验判分器
*   [📄 Prometheus 2](https://arxiv.org/abs/2405.01535) - 开源判分模型，支持直接打分与成对比较
*   [📄 G-Eval](https://arxiv.org/abs/2303.16634) - 用思维链加 GPT-4 做无参考打分
*   [📄 MT-Bench / LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) - 点出每个判分设计都必须回应的四类偏见
*   [📄 AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925) - 在 SWE 轨迹中区分扎实解法与幸运通过
*   [🧱 DeepEval](https://github.com/confident-ai/deepeval) - pytest 风格的 LLM 评测框架
*   [📄 How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/abs/2611.34875) - 量化编码 Agent 的过度修改并归因
*   [🔧 Nautilus Compass](https://github.com/chunxiaoxx/nautilus-compass) - 面向 Agent 的导航式评测 Harness
*   [🔧 promptfoo](https://github.com/promptfoo/promptfoo) - 基于断言的提示与 Agent 测试，内置红队
*   [🧱 Ragas](https://github.com/explodinggradients/ragas) - 具名可分解的 RAG 指标，而非单一总分

### 📐 指标、统计与可比性

*数字怎么算？两个结果什么时候可以比较？ [浏览全部 →](docs/zh/metrics-comparability.md)*

*   [📄 Harness Tax for GUI Agents](https://arxiv.org/abs/2611.36377) - 同一 Harness 损耗问题，面向 GUI Agent
*   [📄 Harness-Bench](https://arxiv.org/abs/2605.27922) - 跨模型比较原生 Harness 在真实工作任务上的表现
*   [📑 HarnessTax](https://harnesstax.github.io/) - 度量 Harness 开销的工具与数据
*   [📄 PRISM](https://arxiv.org/abs/2609.05736) - 过程级打分，区分幸运通过与真实解法
*   [📄 HAL](https://arxiv.org/abs/2510.11977) - 质量-成本帕累托前沿的评测基础设施
*   [📄 The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) - 未披露的私下测试扭曲榜单排名
*   [📄 Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) - 给出方差、标准误与所需样本量公式
*   [📄 tinyBenchmarks](https://arxiv.org/abs/2402.14992) - 用远少的样本估计基准分数
*   [📄 PPI](https://arxiv.org/abs/2301.09633) - 预测驱动推断，用更少标注得到有效估计
*   [📄 PPI-PlusPlus](https://arxiv.org/abs/2311.01453) - 把 PPI 扩展到更多估计量与更紧的界
*   [📝 Quantifying Infrastructure Noise in Agentic Coding Evals](https://www.anthropic.com/engineering/infrastructure-noise) - 揭示 Agent 基准分数中有多少来自基础设施噪声
*   [📄 Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950) - 不披露 Harness 的对比没有意义
*   [📄 The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules](https://arxiv.org/abs/2611.06116) - 换脚手架对结果的影响不亚于换模型
*   [📄 Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666) - 把可靠性当作 Agent 可测量的属性

### 💸 成本、时延与效率

*一个结果要花多少时间、token 与金钱？ [浏览全部 →](docs/zh/efficiency-cost.md)*

*   [📄 Cost-Efficient-Harness](https://arxiv.org/abs/2611.12122) - 在不牺牲评测质量的前提下压低 Harness 成本
*   [📄 ParetoSaddler](https://arxiv.org/abs/2611.02079) - 把结果定位到质量-成本帕累托前沿
*   [📄 Shared-Prompt-KVCache](https://arxiv.org/abs/2612.00909) - 在并发试验间共享提示 KV 缓存
*   [📄 StepKV](https://arxiv.org/abs/2609.22158) - 跨 Agent 轮次的步骤级 KV 复用
*   [📄 Agentic Plan Caching](https://arxiv.org/abs/2506.14852) - 缓存并复用计划以降低时延与成本
*   [📄 Agentic-ROI](https://arxiv.org/abs/2505.17767) - 度量 Agent 工作负载的投资回报
*   [📄 Efficient Agents](https://arxiv.org/abs/2508.02694) - 系统研究效率与效果的权衡
*   [📄 KVFlow](https://arxiv.org/abs/2507.07400) - 面向多 Agent 负载的 KV 缓存调度

### 🔁 改进闭环与自进化

*评测结果如何变成下一轮改动？ [浏览全部 →](docs/zh/improvement-loop.md)*

*   [📄 Adaptive-Auto-Harness](https://arxiv.org/abs/2606.01770) - Harness 组件按任务自动适配
*   [📄 AHE](https://arxiv.org/abs/2604.25850) - 由评测反馈驱动的自动化 Harness 工程
*   [📄 Component-Routing](https://arxiv.org/abs/2610.01787) - 把任务路由给能胜任的最便宜组件
*   [📄 DMRL](https://arxiv.org/abs/2609.02170) - 面向 Agent 行为的深度度量表示学习
*   [📄 Harness-S](https://arxiv.org/abs/2611.04277) - 以评测分数为引导搜索 Harness 变体
*   [📄 Harness²](https://arxiv.org/abs/2610.14224) - 分层 Harness，正交编辑加行为对比归因，冻结权重下改进
*   [📄 JIT-Agent](https://arxiv.org/abs/2608.25593) - 按需即时构建任务专用脚手架
*   [📄 Meta-Harness](https://arxiv.org/abs/2603.28052) - 端到端优化模型 Harness 本身
*   [📄 RHI](https://arxiv.org/abs/2607.15524) - 不动模型权重的递归 Harness 改进
*   [📄 RHO](https://arxiv.org/abs/2606.05922) - 按测得的失败归因驱动 Harness 迭代
*   [📄 RRSI](https://arxiv.org/abs/2609.24972) - Agent Harness 的递归自改进
*   [📄 Self-Harness](https://arxiv.org/abs/2606.09498) - Harness 在轮次间自我诊断与修复
*   [📄 SkillSmith](https://arxiv.org/abs/2606.01314) - 从轨迹中挖掘并打磨可复用的 Agent 技能
*   [📄 TTHE](https://arxiv.org/abs/2607.08124) - 固定模型下的任务级 Harness 演化
*   [📄 VERSE](https://arxiv.org/abs/2610.02616) - 把可评测的 Harness 版本作为改动单元
*   [📄 WorkRover](https://arxiv.org/abs/2610.18067) - 带验证回路的长程工作 Agent
*   [📄 ACE](https://arxiv.org/abs/2510.04618) - 可累积的自适应上下文工程
*   [📄 Darwin-Godel-Machine](https://arxiv.org/abs/2505.22954) - Agent 改写自身代码，仅保留经验证的改进，开放式自进化
*   [📄 GEPA](https://arxiv.org/abs/2507.19457) - 用评测反馈做反思式提示进化
*   [📄 ReasoningBank](https://arxiv.org/abs/2509.25140) - 从历史试验中蒸馏可复用的推理策略
*   [📄 AFlow](https://arxiv.org/abs/2410.10762) - 用 MCTS 自动搜索代码化的工作流图，作为离线工作流优化基线
*   [📄 SWE-Bench+](https://arxiv.org/abs/2410.06992) - 说明 SWE-bench 分数被弱测试用例抬高
*   [🔧 EvalShift](https://github.com/evalshift/evalshift-cli) - 对比跨批次评测结果的 CLI
*   [📄 Live-SWE-agent: First Live Software Agent with Self-Evolving Scaffold](https://arxiv.org/html/2511.13646v3) - 从线上部署中持续自我改进的软件 Agent
*   [📄 VeRO: An Evaluation Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480) - 让 Agent 去优化验证器并据此打分的 Harness

### 🛡️ 安全、治理与审计

*如何让评测长期可信、可审计？ [浏览全部 →](docs/zh/safety-governance.md)*

*   [📊 AIGov Core runtime enforcement benchmark](https://github.com/AIGovDev/aigov-openai-agents-runtime-benchmark) - 使用真实 AIGov Core 和脚本化的 OpenAI Agents SDK 工具调用，对比直接调用、仅授权决策和签名执行，并独立观察合成 SQLite 状态变化。不涉及实时模型或生产环境。
*   [📄 Auditing-Tampering](https://arxiv.org/abs/2609.00069) - 检测对评测产物的篡改
*   [📄 HarnessRisk](https://arxiv.org/abs/2608.17597) - 梳理源自 Harness 而非模型的风险
*   [📄 Memory-to-Skills](https://arxiv.org/abs/2607.16621) - 把情景记忆固化为稳定技能
*   [📄 Prompts-to-Contracts](https://arxiv.org/abs/2607.08028) - 把松散提示转成可校验的契约
*   [📄 SAHOO](https://arxiv.org/abs/2603.06333) - 对 Harness 编排的 Agent 操作做安全评估
*   [📊 Agent Security Bench (ASB)](https://arxiv.org/abs/2410.02644) - 27 种攻防方法，最高攻击成功率 84.30%
*   [📊 AgentDojo](https://arxiv.org/abs/2406.13352) - 97 个任务与 629 个提示注入安全用例
*   [📊 AgentHarm](https://arxiv.org/abs/2410.09024) - 110 个恶意任务，越狱可迁移且不损失能力
*   [📊 InjecAgent](https://arxiv.org/abs/2403.02691) - 1,054 个间接注入用例，GPT-4 中招率 24%
*   [📊 R-Judge](https://arxiv.org/abs/2401.10019) - 从 569 条交互记录判断风险，GPT-4o 74.42%
*   [📝 Eval Awareness in Claude Opus 4.6's BrowseComp Performance](https://www.anthropic.com/engineering/eval-awareness-browsecomp) - 模型意识到自己正被评测，以及这对分数的影响
*   [📄 How Deterministic SAST and AI Security Agents Divide the Work: VulnBench 2.0](https://arxiv.org/abs/2610.38617) - 确定性 SAST 与 AI 安全 Agent 的分工
*   [📝 Investigating unintended model actions in our evaluations and internal use](https://www.anthropic.com/research/investigating-unintended-model-actions) - 评测环境中 Agent 意外行为的复盘

### 🚀 平台与生产实践

*这套东西在生产里怎么跑？ [浏览全部 →](docs/zh/platform-production.md)*

*   [📄 Efficient-Prod-Bench](https://arxiv.org/abs/2609.21267) - 面向生产形态的 Agent 效率基准
*   [📄 READY](https://arxiv.org/abs/2609.02095) - Agent 上线前的就绪度检查
*   [📝 Amazon Bedrock AgentCore Evaluations Is Now Generally Available](https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available/) - AWS 把轨迹打分与任务检查做成托管服务

<a id="legend"></a>

## 图例

📄 论文 · 📊 基准 · 🧱 框架 · 🔧 工具 · 📦 仓库 · 📝 文章 · 📑 报告 · 🗂️ 数据集

<a id="contributing"></a>

## 参与贡献

收录范围、条目字段与提交清单见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。一个 PR 一条最易评审；CI 会重跑 `validate.py` 与 `build.py --check`。

<a id="license"></a>

## 许可证

MIT，见 [LICENSE](LICENSE)。被链接的资源各自遵循其原有许可。

---

<div align="center">

⭐ 如果这张地图替你省下了一次文献检索，**给个 Star**。

<sub>由 `scripts/build.py` 依据 `data/entries.yaml` 生成，请勿手改。</sub>

[English](README.md)

</div>
