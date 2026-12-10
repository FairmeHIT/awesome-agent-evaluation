#!/usr/bin/env python3
"""校验 data/entries.yaml 与 data/taxonomy.yaml。

错误（退出码 1）：字段缺失、id/url 重复、阶段或类型不在分类体系内、
URL 非公开可达形式、命中收录红线、日期格式错误。
警告（不影响退出码）：某语言摘要缺失、标签为空。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PRIVATE_HOSTS = {"localhost", "127.0.0.1", "0.0.0.0", "::1"}


def main() -> int:
    taxonomy = yaml.safe_load((DATA / "taxonomy.yaml").read_text(encoding="utf-8"))
    entries = yaml.safe_load((DATA / "entries.yaml").read_text(encoding="utf-8")) or []

    stage_ids = {s["id"] for s in taxonomy["stages"]}
    type_ids = {t["id"] for t in taxonomy["types"]}
    statuses = set(taxonomy.get("statuses", ["active"]))
    redlines = [(re.compile(r["pattern"]), r["reason"]) for r in taxonomy.get("redlines", [])]

    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: dict[str, int] = {}
    seen_urls: dict[str, int] = {}

    for i, e in enumerate(entries, 1):
        label = e.get("id") or f"#{i}"
        for field in ("id", "name", "type", "stage", "url", "added", "status"):
            if not e.get(field):
                errors.append(f"{label}: 缺少必填字段 {field}")

        eid, url = e.get("id"), e.get("url")
        if eid:
            if eid in seen_ids:
                errors.append(f"{label}: id 与第 {seen_ids[eid]} 条重复")
            seen_ids[eid] = i
        if url:
            if url in seen_urls:
                errors.append(f"{label}: url 与第 {seen_urls[url]} 条重复（{url}）")
            seen_urls[url] = i
            parsed = urlparse(url)
            if parsed.scheme not in ("http", "https"):
                errors.append(f"{label}: url 必须是 http(s)：{url}")
            elif (parsed.hostname or "").lower() in PRIVATE_HOSTS:
                errors.append(f"{label}: url 指向本机，非公开链接：{url}")

        if e.get("stage") and e["stage"] not in stage_ids:
            errors.append(f"{label}: stage 不在分类体系中：{e['stage']}")
        if e.get("type") and e["type"] not in type_ids:
            errors.append(f"{label}: type 不在分类体系中：{e['type']}")
        if e.get("status") and e["status"] not in statuses:
            errors.append(f"{label}: status 非法：{e['status']}")
        for field in ("added", "verified"):
            if e.get(field) and not DATE_RE.match(str(e[field])):
                errors.append(f"{label}: {field} 日期格式应为 YYYY-MM-DD：{e[field]}")

        summary = e.get("summary") or {}
        if not summary.get("en") and not summary.get("zh"):
            errors.append(f"{label}: summary 至少需要 en 或 zh")
        else:
            for lang in ("en", "zh"):
                if not (summary.get(lang) or "").strip():
                    warnings.append(f"{label}: 缺少 {lang} 摘要")

        if not isinstance(e.get("tags", []), list):
            errors.append(f"{label}: tags 必须是列表")
        elif not e.get("tags"):
            warnings.append(f"{label}: tags 为空")

        haystack = " ".join(
            str(e.get(k, "")) for k in ("id", "name", "title", "url")
        ) + " " + " ".join(str(v) for v in (e.get("summary") or {}).values())
        for pattern, reason in redlines:
            if pattern.search(haystack):
                errors.append(f"{label}: 命中收录红线（{reason['zh']}）：{pattern.pattern}")

    for w in warnings:
        print(f"WARN  {w}")
    for err in errors:
        print(f"ERROR {err}")

    print(f"\n条目 {len(entries)} 条；错误 {len(errors)}；警告 {len(warnings)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
