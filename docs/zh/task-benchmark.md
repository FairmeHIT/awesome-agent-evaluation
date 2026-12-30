# 📋 任务与基准

> 让 agent 做什么？任务如何版本化与审计？

- **[AICC Bench](https://arxiv.org/abs/2612.30293)** · `基准` · 2026 · arXiv
  *AICC Bench: Do Full-Duplex Assistants Search When Needed and Deliver Correct Answers in Time?*
  评测全双工语音助手在已有检索结果不足时是否会再次搜索，并根据来电者在各时限内听到的内容评分，区分开始说话和给出正确答案的时间。
- **[Multi-SWE-bench](https://arxiv.org/abs/2504.02605)** · `基准` · 2025
  *Multi-SWE-bench: A Multilingual Benchmark for Issue Resolving*
  把修题任务从 Python 扩展到 Java、TypeScript、JavaScript、Go、Rust、C 与 C++，由 68 位专家从 2,456 个候选中标注出 1,632 个高质量实例。用三种代表性脚手架（Agentless、SWE-agent、OpenHands）评测模型，并开源整套数据生产流水线。
- **[SWE-Lancer](https://arxiv.org/abs/2502.12115)** · `基准` · 2025
  *SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?*
  来自 Upwork 的 1,400 多个真实任务，真实报酬合计 100 万美元，从 50 美元的缺陷修复到 32,000 美元的功能实现，另含按原工程经理决策评分的管理类任务。独立任务由经验工程师三重核验的端到端测试判分，结果以金额口径呈现。
- **[AgentBoard](https://arxiv.org/abs/2401.13178)** · `基准` · 2024 · NeurIPS 2024 (Oral)
  *AgentBoard: An Analytical Evaluation Board of Multi-turn LLM Agents*
  面向分析式、多轮、部分可观测 Agent 评测的基准与开源框架。其度量贡献是细粒度进度率指标，捕捉增量推进而非仅看最终成功率，使部分能力可见，而不是塌缩成通过/失败。
- **[AndroidWorld](https://arxiv.org/abs/2405.14573)** · `基准` · 2024
  *AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents*
  可运行的 Android 环境，为 20 个真实应用中的 116 个程序化任务提供奖励信号。任务按自然语言动态构造与参数化，而非固定测试集；每题自带初始化、成功检查与清理逻辑。其鲁棒性分析表明，仅任务变体就能显著改变 Agent 分数。
- **[AssistantBench](https://arxiv.org/abs/2407.15711)** · `基准` · 2024
  *AssistantBench: Can Web Agents Solve Realistic and Time-Consuming Tasks?*
  214 个可自动判分的真实网页任务（如监测房产市场、查找附近商家）。没有任何模型超过 26 分；闭卷模型准确率尚可但精度低且编造事实，而当时的网页 Agent 得分接近零——清楚说明瓶颈在开放网页导航而非答案记忆。
- **[BALROG](https://arxiv.org/abs/2411.13543)** · `基准` · 2024 · ICLR 2025
  *BALROG: Benchmarking Agentic LLM and VLM Reasoning On Games*
  用难度横跨"非专家人类数秒"到"需数年掌握"的游戏（含 NetHack）考察空间推理、长期规划与探索能力。一个值得注意的反向结论：部分模型在提供视觉表示后表现更差，暴露的是视觉决策缺陷而非单纯感知缺陷。
- **[CORE-Bench](https://arxiv.org/abs/2409.11363)** · `基准` · 2024
  *CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark*
  基于 90 篇论文（计算机、社会科学、医学）的 270 个任务，要求 Agent 用论文的代码与数据复现结果。含三个难度层级、纯语言与视觉语言两种变体，并提供可并行的评测系统，每次运行节省数天。最强 Agent 在最难层级仅 21%。
- **[MLE-bench](https://arxiv.org/abs/2410.07095)** · `基准` · 2024 · ICLR 2025
  *MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering*
  精选 75 个 Kaggle 竞赛作为 ML 工程任务，人类基线取自公开排行榜。最佳组合（o1-preview + AIDE scaffold）在 16.9% 的竞赛中达到至少铜牌水平。它以"scaffold + 模型"为整体评估单元，并专门分析预训练数据污染的影响。
- **[OSWorld](https://arxiv.org/abs/2404.07972)** · `基准` · 2024 · NeurIPS 2024
  *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments*
  可扩展的真实操作系统环境（Ubuntu/Windows/macOS），369 个任务覆盖真实网页与桌面应用、文件 I/O 与跨应用工作流。每道题附带初始状态配置与执行式判分脚本以保证可复现。人类完成 72.36%，最佳模型仅 12.24%，主要卡在 GUI 定位与操作知识。
- **[tau-bench](https://arxiv.org/abs/2406.12045)** · `基准` · 2024
  *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*
  用语言模型模拟用户，与持有领域 API 与政策约束的 Agent 动态对话。判分比对对话结束时的数据库状态与标注目标状态，因此成功是结果而非轨迹匹配；并提出 pass^k 衡量多次试验的可靠性——GPT-4o 成功率不足 50%，零售域 pass^8 低于 25%。
- **[TheAgentCompany](https://arxiv.org/abs/2412.14161)** · `基准` · 2024
  *TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks*
  自包含环境，模拟一家小型软件公司（内部站点、数据与同事），按数字工作者的真实方式考核 Agent：浏览、编码、运行程序与沟通协作。最强 Agent 可自主完成 30% 的任务，说明简单任务已可自动化、长程任务仍不可及。
- **[VisualWebArena](https://arxiv.org/abs/2401.13649)** · `基准` · 2024 · ACL 2024
  *VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks*
  把网页 Agent 评测扩展到视觉接地任务：Agent 需同时处理图文输入与自然语言指令。分析量化了纯文本 Agent 的局限与现有多模态 Agent 的差距，使"观测模态"本身成为可评测变量。
- **[WorkArena](https://arxiv.org/abs/2403.07718)** · `基准` · 2024
  *WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?*
  基于企业级 ServiceNow 平台的 33 个任务的远程托管基准，瞄准知识工作者的日常工作而非合成站点。配套 BrowserGym 用于 Agent 设计与评测；评测结果暴露出开源与闭源模型在企业工作流上的显著差距。
- **[AgentBench](https://arxiv.org/abs/2308.03688)** · `基准` · 2023 · ICLR 2024
  *AgentBench: Evaluating LLMs as Agents*
  8 个不同的交互环境，测 LLM 作为 Agent 的推理与决策。核心结论是顶尖商用模型与 70B 以下开源模型差距显著，主因是长程推理、决策与指令遵循能力弱；此外代码训练对不同 Agent 任务的影响是双向的，而非普遍正向。
- **[GAIA](https://arxiv.org/abs/2311.12983)** · `基准` · 2023
  *GAIA: a benchmark for General AI Assistants*
  466 个需要推理、多模态、浏览与工具使用的真实问题——对人类概念上简单（成功率 92%），对先进 AI 却很难（GPT-4 加插件仅 15%）。它刻意反转"题目越难越好"的趋势，主张通用助手应对标普通人的稳健度；保留 300 题答案用于榜单。
- **[Mind2Web](https://arxiv.org/abs/2306.06070)** · `基准` · 2023 · NeurIPS 2023
  *Mind2Web: Towards a Generalist Agent for the Web*
  覆盖 31 个领域、137 个真实网站的 2,000 多个开放任务及众包动作序列，目标是测对未见站点的泛化而非固定站点上的表现。同时证明先用小模型过滤原始 HTML 能显著提升 LLM 网页 Agent 的效果与效率。
- **[SWE-bench](https://arxiv.org/abs/2310.06770)** · `基准` · 2023 · ICLR 2024
  *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*
  取自 12 个主流 Python 仓库的真实 GitHub issue 与对应 PR，共 2,294 道修题任务；需跨函数、类与文件协调修改。发布时最强模型（Claude 2）仅解决 1.96%，由此成为编码 Agent 评测的参考任务族。
- **[WebArena](https://arxiv.org/abs/2307.13854)** · `基准` · 2023 · ICLR 2024
  *WebArena: A Realistic Web Environment for Building Autonomous Agents*
  自托管可复现环境，含电商、社交论坛、协作开发与内容管理四类功能完整站点，并配备地图与手册等工具。任务为长程任务，按功能正确性判定：最佳 GPT-4 Agent 端到端成功率 14.41%，人类为 78.24%。
- **[Accio-org/RealReplicaBench](https://github.com/Accio-org/RealReplicaBench)** · `基准`
  阿里国际的长程 Agent 基准：107 个任务覆盖 CLI/浏览器/文件/API-MCP，在真实在线服务的高保真有状态副本中运行，由确定性或 LLM 辅助验证器在全新容器中判分；可复现契约含 mock 服务、可审计轨迹与容器元数据。
- **[Claw-Eval](https://github.com/claw-eval/claw-eval)** · `基准`
  9 大类 300 个人工验证任务，评完成度、安全性与鲁棒性，采用 Pass^3（需三次独立试验全部成功）。
- **[ComplexMCP](https://arxiv.org/abs/2605.10787)** · `论文`
  ICML 2026 基准：7 个有状态沙箱派生 300+ 工具，种子驱动架构模拟动态环境状态与不可预测 API 失败；顶级模型成功率仍低于 60%（人类 90%），失败分析点名三类 Harness 层瓶颈——工具检索饱和、过度自信（跳过环境验证）、战略性放弃。
- **[LevelBench-100](https://github.com/levelcfo/levelbench-100)** · `基准`
  分离基础模型能力与 CLI Harness 架构（Claude Code、Codex CLI、Gemini CLI、Antigravity CLI）及确定性验证清单：100 项多文件会计结账检查；裸模型最高 71.0%（错误录入率 28.6%），多文件 CLI Harness 84.0%，配合确定性验证清单与人工把关可达 100.0%（0 错误录入）。
- **[OccuBench: Evaluating AI Agents on Real-World Professional Tasks via Language World Models](https://arxiv.org/abs/2604.10866)** · `论文`
  用语言世界模型模拟真实工作环境，评 12 类职业任务（软件工程师、数据科学家、金融分析师等），按完成度、效率与职业规范打分；提出“环境即评测器”模式。
- **[SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384)** · `论文`
  把编码任务拆成规格、可见验证测试与留出测试，测量 Agent 优化可见测试而非规格的程度（reward hacking）。
- **[StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/abs/2606.19613)** · `论文`
  亚马逊科学的黑盒基准：测编码 Agent 能连续承受多少轮变更请求；测试反馈与重试能力可提升通过数最多 12%，强模型在最好与最差 Harness 之间相差 6%。
- **[STATE-Bench](https://github.com/microsoft/STATE-Bench)** · `基准`
  微软开源（2026-05）：450 个企业任务（客服、旅行、购物），首个把记忆当自变量并设学习轨道的评测，可比较不同记忆架构。
- **[SWE-bench](https://www.swebench.com)** · `基准`
  编码 Agent 的基准样板，是理解“验证可用”含义的必读参考。
- **[tau-bench](https://github.com/sierra-research/tau-bench)** · `基准`
  评测 Agent 在“用户-工具-策略”三方交互中的行为，覆盖 SWE-bench 不涉及的失败模式；适合验证 Harness 是否在多轮有状态对话中正确执行业务规则。
- **[Terminal-Bench](https://github.com/laude-institute/terminal-bench)** · `基准`
  终端 Agent 的事实标准基准与执行 Harness：真实沙箱 shell 任务 + 确定性测试脚本验证，2.x 已迁到 Harbor 框架；是各类“只改 Harness”结论的标尺。

---

[← 返回索引](../../README.zh-CN.md) · [English](../en/task-benchmark.md)
