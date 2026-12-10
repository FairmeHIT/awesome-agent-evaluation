#!/usr/bin/env python3
"""由 data/entries.yaml + data/taxonomy.yaml 生成双语 README 与阶段分类页。

README 排版参照 awesome-llm-apps 风格：居中标题 + 徽章、emoji 分区、
`*   [emoji Name](url) - 一句话简介` 的单行条目、底部居中收尾。

用法：
    python scripts/build.py            # 生成 README.md、README.zh-CN.md、docs/{en,zh}/*.md
    python scripts/build.py --check    # 仅校验生成物是否为最新（CI 用，不写文件）
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
README_PATH = {"en": ROOT / "README.md", "zh": ROOT / "README.zh-CN.md"}
CONTRIB = {"en": "CONTRIBUTING.md", "zh": "CONTRIBUTING.zh-CN.md"}
OTHER_LANG = {"en": ("简体中文", "README.zh-CN.md"), "zh": ("English", "README.md")}


BADGE = "https://img.shields.io/badge"

# 阶段图标：让流水线地图和分区标题一眼可辨
STAGE_ICON = {
    "foundations": "🧭",
    "task-benchmark": "📋",
    "execution-isolation": "📦",
    "observation-evidence": "🔍",
    "verification-grading": "⚖️",
    "metrics-comparability": "📐",
    "efficiency-cost": "💸",
    "improvement-loop": "🔁",
    "safety-governance": "🛡️",
    "platform-production": "🚀",
}

TYPE_ICON = {
    "paper": "📄",
    "benchmark": "📊",
    "framework": "🧱",
    "tool": "🔧",
    "repo": "📦",
    "article": "📝",
    "report": "📑",
    "dataset": "🗂️",
}

TEXT = {
    "en": {
        "title": "Awesome Agent Evaluation",
        "tagline": "A curated, bilingual index of public resources for evaluating AI agents — papers, benchmarks, frameworks, tools, articles and reports.",
        "hook": "Organised as a ten-stage evaluation pipeline: what to measure, how to run it reproducibly, who grades it, and how the number becomes the next improvement.",
        "quick": "**Jump to:** [Pipeline map](#pipeline-map) · [Start here](#start-here) · [Browse by stage](#browse-by-stage)",
        "scope": "**Scope.** Every entry is reachable from a public URL. Nothing internal, unpublished or private is listed. Summaries are short condensations of the linked source; numbers and claims come from that source.",
        "contents": "Contents",
        "map": "The evaluation pipeline map",
        "map_cols": ("#", "Stage", "Question it answers"),
        "start": "Start here",
        "gaps": "Where contributions are needed",
        "gaps_note": "These stages currently have no entries. Suggestions are especially welcome.",
        "browse": "Browse by stage",
        "legend": "Legend",
        "contributing": "Contributing",
        "contributing_body": "See [{contrib}]({contrib}) for the scope, entry fields and submission checklist. One entry per PR is easiest to review; CI re-runs `validate.py` and `build.py --check`.",
        "license": "License",
        "license_body": "MIT — see [LICENSE](LICENSE). Linked resources remain under their own licenses.",
        "generated": "Generated from `data/entries.yaml` by `scripts/build.py`. Do not edit by hand.",
        "entries": "entries",
        "none": "No entries yet.",
        "back": "Back to index",
        "pending_zh": "(Chinese summary pending)",
        "type": "Type",
        "star": "⭐ **Star this repo** if the map saves you a literature hunt.",
        "browse_all": "Browse all →",
    },
    "zh": {
        "title": "Awesome Agent Evaluation",
        "tagline": "Agent 评测公开资源的中英双语索引——论文、基准、框架、工具、文章与报告。",
        "hook": "按十阶段评测流水线组织：评什么、怎么可复现地跑、谁来判分、以及一个分数如何变成下一轮改进。",
        "quick": "**直达：** [评测流水线地图](#pipeline-map) · [从这里开始](#start-here) · [按阶段浏览](#browse-by-stage)",
        "scope": "**收录范围。** 所有条目均可从公开链接获取；不收录任何内部、未公开或私有材料。摘要是对所链接来源的简要概括，其中的数字与结论均来自该来源。",
        "contents": "目录",
        "map": "评测流水线地图",
        "map_cols": ("#", "阶段", "回答的问题"),
        "start": "从这里开始",
        "gaps": "急需补充的部分",
        "gaps_note": "以下阶段目前没有条目，尤其欢迎补充。",
        "browse": "按阶段浏览",
        "legend": "图例",
        "contributing": "参与贡献",
        "contributing_body": "收录范围、条目字段与提交清单见 [{contrib}]({contrib})。一个 PR 一条最易评审；CI 会重跑 `validate.py` 与 `build.py --check`。",
        "license": "许可证",
        "license_body": "MIT，见 [LICENSE](LICENSE)。被链接的资源各自遵循其原有许可。",
        "generated": "由 `scripts/build.py` 依据 `data/entries.yaml` 生成，请勿手改。",
        "entries": "条",
        "none": "暂无条目。",
        "back": "返回索引",
        "pending_zh": "（中文摘要待补）",
        "type": "类型",
        "star": "⭐ 如果这张地图替你省下了一次文献检索，**给个 Star**。",
        "browse_all": "浏览全部 →",
    },
}


def load() -> tuple[dict, list[dict]]:
    taxonomy = yaml.safe_load((DATA / "taxonomy.yaml").read_text(encoding="utf-8"))
    entries = yaml.safe_load((DATA / "entries.yaml").read_text(encoding="utf-8")) or []
    return taxonomy, entries


def summary_of(entry: dict, lang: str) -> str:
    s = entry.get("summary") or {}
    text = (s.get(lang) or "").strip()
    if text:
        return text
    fallback = (s.get("en") or "").strip()
    if lang == "zh" and fallback:
        return f"{fallback} {TEXT['zh']['pending_zh']}"
    return fallback


def blurb_of(entry: dict, lang: str) -> str:
    """One-line description for the README; falls back to the full summary."""
    b = entry.get("blurb") or {}
    text = (b.get(lang) or "").strip()
    return text or summary_of(entry, lang)


def anchor(text: str) -> str:
    """GitHub heading anchor for mixed CJK/ASCII headings.

    GitHub drops punctuation and emoji variation selectors, turns spaces and
    dashes into hyphens, and keeps emoji and CJK.  Must stay in sync with the
    heading text that actually gets rendered.
    """
    out: list[str] = []
    for ch in text.strip().lower():
        if ch in " -\u2014\u2013":
            out.append("-")
        elif ch == "\ufe0f":
            continue
        elif ch.isalnum() or unicodedata.category(ch)[0] in {"L", "N", "M"}:
            out.append(ch)
        elif unicodedata.category(ch) == "So":
            out.append(ch)
    return re.sub(r"-{2,}", "-", "".join(out)).strip("-")


def type_name(entry: dict, lang: str, taxonomy: dict) -> str:
    return next(
        (t["name"][lang] for t in taxonomy["types"] if t["id"] == entry["type"]),
        entry["type"],
    )


def one_line(entry: dict, lang: str, taxonomy: dict) -> str:
    """awesome-llm-apps 风格单行条目：*   [emoji Name](url) - 一句话简介"""
    icon = TYPE_ICON.get(entry["type"], "•")
    return f"*   [{icon} {entry['name']}]({entry['url']}) - {blurb_of(entry, lang)}"


def render_entry(entry: dict, lang: str, taxonomy: dict) -> str:
    """阶段页用的多行条目：保留类型、年份、venue 与完整标题。"""
    meta = [f"`{type_name(entry, lang, taxonomy)}`"]
    if entry.get("year"):
        meta.append(str(entry["year"]))
    if entry.get("venue"):
        meta.append(entry["venue"])
    lines = [f"- **[{entry['name']}]({entry['url']})** · " + " · ".join(meta)]
    title = (entry.get("title") or "").strip()
    if title and title != entry["name"]:
        lines.append(f"  *{title}*")
    summary = summary_of(entry, lang)
    if summary:
        lines.append(f"  {summary}")
    return "\n".join(lines)


def render_stage_page(stage: dict, entries: list[dict], lang: str, taxonomy: dict) -> str:
    t = TEXT[lang]
    other = "zh" if lang == "en" else "en"
    other_label = OTHER_LANG[lang][0]
    icon = STAGE_ICON.get(stage["id"], "")
    head = [
        f"# {icon} {stage['name'][lang]}",
        "",
        f"> {stage['question'][lang]}",
        "",
    ]
    body = [render_entry(e, lang, taxonomy) for e in entries] or [t["none"]]
    tail = [
        "",
        "---",
        "",
        f"[← {t['back']}](../../{README_PATH[lang].name}) · [{other_label}](../{other}/{stage['id']}.md)",
        "",
    ]
    return "\n".join(head + body + tail)


def render_readme(lang: str, taxonomy: dict, entries: list[dict]) -> str:
    t = TEXT[lang]
    other_label, other_file = OTHER_LANG[lang]
    stages = taxonomy["stages"]
    by_stage: dict[str, list[dict]] = {s["id"]: [] for s in stages}
    for e in entries:
        by_stage.setdefault(e["stage"], []).append(e)
    for items in by_stage.values():
        items.sort(key=lambda x: (-(x.get("year") or 0), x["name"].lower()))

    empty = [s for s in stages if not by_stage.get(s["id"])]


    # Explicit <a id> anchors: emoji heading slugs are not portable across
    # renderers, so the TOC points at ids we control instead.
    map_title = f"🗺️ {t['map']}"
    start_title = f"✨ {t['start']}"
    browse_title = f"📂 {t['browse']}"
    gaps_title = f"🤝 {t['gaps']}"
    A_MAP, A_START, A_BROWSE, A_GAPS = "pipeline-map", "start-here", "browse-by-stage", "gaps"
    A_CONTRIB, A_LICENSE = "contributing", "license"
    A_LEGEND = "legend"
    out: list[str] = [
        '<div align="center">',
        "",
        f"# {t['title']}",
        "",
        f"**{t['tagline']}**",
        "",
        t["hook"],
        "",
        t["quick"],
        "",
        f'<img alt="scope" src="{BADGE}/scope-public%20resources-informational">',
        f'<img alt="license" src="{BADGE}/license-MIT-green">',
        f'<img alt="PRs welcome" src="{BADGE}/PRs-welcome-brightgreen">',
        "",
        "</div>",
        "",
        f"> {t['scope']}",
        "",
        f"## {t['contents']}",
        "",
        f"- [{map_title}](#{A_MAP})",
        f"- [{start_title}](#{A_START})",
        f"- [{browse_title}](#{A_BROWSE})",
        f"- [{t['legend']}](#{A_LEGEND})",
        # Only list the gaps section when it will actually be rendered.
        *([f"- [{gaps_title}](#{A_GAPS})"] if empty else []),
        f"- [{t['contributing']}](#{A_CONTRIB})",
        f"- [{t['license']}](#{A_LICENSE})",
        "",
        f'<a id="{A_MAP}"></a>',
        "",
        f"## {map_title}",
        "",
        "| " + " | ".join(t["map_cols"]) + " |",
        "|---|---|---|",
    ]
    for i, stage in enumerate(stages, 1):
        icon = STAGE_ICON.get(stage["id"], "")
        link = f"[{icon} {stage['name'][lang]}](docs/{lang}/{stage['id']}.md)"
        out.append(f"| {i} | {link} | {stage['question'][lang]} |")

    # Start here —— 精选条目，同样用单行风格
    out += ["", f'<a id="{A_START}"></a>', "", f"## {start_title}", ""]
    featured = [e for e in entries if e.get("featured")]
    featured.sort(key=lambda x: x["name"].lower())
    out += [one_line(e, lang, taxonomy) for e in featured] or [t["none"]]

    # Browse by stage —— 每个阶段一个小节，条目单行呈现
    out += ["", f'<a id="{A_BROWSE}"></a>', "", f"## {browse_title}", ""]

    for stage in stages:
        items = by_stage.get(stage["id"], [])
        if not items:
            continue
        icon = STAGE_ICON.get(stage["id"], "")
        page = f"docs/{lang}/{stage['id']}.md"
        out += [
            f"### {icon} {stage['name'][lang]}",
            "",
            f"*{stage['question'][lang]} [{t['browse_all']}]({page})*",
            "",
        ]
        out += [one_line(e, lang, taxonomy) for e in items]
        out.append("")

    if empty:
        out += [f'<a id="{A_GAPS}"></a>', "", f"## {gaps_title}", "", t["gaps_note"], ""]
        out += [f"- **{s['name'][lang]}** — {s['question'][lang]}" for s in empty]
        out.append("")

    # 类型只作为图标图例出现，不做计数。
    out += [
        f'<a id="{A_LEGEND}"></a>',
        "",
        f"## {t['legend']}",
        "",
        " · ".join(
            f"{TYPE_ICON.get(ty['id'], '')} {ty['name'][lang]}" for ty in taxonomy["types"]
        ),
        "",
    ]

    out += [
        f'<a id="{A_CONTRIB}"></a>',
        "",
        f"## {t['contributing']}",
        "",
        t["contributing_body"].format(contrib=CONTRIB[lang]),
        "",
        f'<a id="{A_LICENSE}"></a>',
        "",
        f"## {t['license']}",
        "",
        t["license_body"],
        "",
        "---",
        "",
        '<div align="center">',
        "",
        t["star"],
        "",
        f"<sub>{t['generated']}</sub>",
        "",
        f"[{other_label}]({other_file})",
        "",
        "</div>",
        "",
    ]
    return "\n".join(out)


def build_all() -> dict[Path, str]:
    taxonomy, entries = load()
    outputs: dict[Path, str] = {}
    for lang in ("en", "zh"):
        outputs[README_PATH[lang]] = render_readme(lang, taxonomy, entries)
        for stage in taxonomy["stages"]:
            items = [e for e in entries if e["stage"] == stage["id"]]
            items.sort(key=lambda x: (-(x.get("year") or 0), x["name"].lower()))
            outputs[DOCS / lang / f"{stage['id']}.md"] = render_stage_page(stage, items, lang, taxonomy)
    return outputs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="校验生成物是否为最新，不写文件")
    args = ap.parse_args()

    outputs = build_all()
    if args.check:
        stale = []
        for path, content in outputs.items():
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT).as_posix())
        if stale:
            print("生成物已过期，请运行 python scripts/build.py：")
            for s in stale:
                print("  -", s)
            return 1
        print(f"生成物为最新（{len(outputs)} 个文件）")
        return 0

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"已生成 {len(outputs)} 个文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
