# 参与贡献

感谢参与建设本仓库。本仓库是 **Agent 评测公开资源的索引**。

## 收录范围

**在范围内**——任何公开可达、对评测 agent 有帮助的资源：

- 论文、预印本、技术报告
- 基准与题集
- 评测框架、Harness 与工具
- 工程文章、复盘与方法论文章
- 数据集与公开报告

**不在范围内——硬性规则**

1. **公开可达。** 每条条目都必须能从公开链接获取；不接受 localhost、内网、`file://` 或需要私有账号才能访问的链接。
2. **不收私有或未公开材料。** 内部平台、未发表稿件、私有评测方案与内部报告一律不收，也不做"即将公开"预告。
3. **与 Agent 评测相关。** 资源必须关系到 agent 如何被度量、判分、比较，或通过度量得到改进。纯模型训练或纯应用类资源不在范围内。

## 条目格式

在 `data/entries.yaml` 中新增一条（这是唯一事实源，README 与分类页由脚本生成）：

```yaml
- id: short-kebab-id-2026          # 唯一
  name: "简称"                      # 展示名
  title: "完整标题（可选）"           # 与简称不同时填写
  type: paper                       # paper | benchmark | framework | tool | repo | article | report | dataset
  stage: metrics-comparability      # 见 data/taxonomy.yaml
  url: https://arxiv.org/abs/0000.00000
  access: open                      # open | paywalled
  year: 2026                        # 可选
  venue: "ICLR 2026"                # 可选
  featured: false                   # 可选，用于"从这里开始"
  summary:
    en: "One or two sentences in English."
    zh: "一两句中文摘要。"
  tags: [harness-effect, comparability]
  added: 2026-12-10
  verified: 2026-12-10              # 最近一次确认链接可访问的日期
  status: active                    # active | archived | deprecated
```

### 摘要规则

- 一到两句，说明该资源**做了什么**或**证明了什么**，不写"有多厉害"。
- 数字与结论必须来自所链接的来源，不得外推。
- 不使用营销语言；来源是厂商页面时请如实说明。
- 期望同时提供 `en` 与 `zh`；只能写一种时，另一种可留空，会被标记为待补。

## 提交方式

1. 编辑 `data/entries.yaml`（建议一个 PR 一条，便于评审）。
2. 本地运行检查：
   ```bash
   pip install pyyaml
   python scripts/validate.py     # 字段、重复、分类体系与红线校验
   python scripts/build.py        # 重新生成 README.md、README.zh-CN.md、docs/**
   ```
3. 提交 PR。CI 会重跑 `validate.py` 与 `build.py --check`。

请勿手改 `README.md`、`README.zh-CN.md` 与 `docs/**`，它们是生成物。

## 如何选择阶段

阶段按 `data/taxonomy.yaml` 中的评测流水线排列，选择该资源最能回答的那个问题：

`foundations` → `task-benchmark` → `execution-isolation` → `observation-evidence` → `verification-grading` → `metrics-comparability` → `efficiency-cost` → `improvement-loop` → `safety-governance` → `platform-production`

若资源横跨多个阶段，选它主要推进的那个，其余用 tags 标注。

## 问题反馈

链接失效、摘要与来源不符、条目应归档或移除，请提 issue。
