#!/usr/bin/env python3
"""Turn daily brief JSON files into one AstroPaper Markdown post per day."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

DATA_DIR = Path("/workspace/digest-email/out")
POSTS_DIR = Path(__file__).resolve().parent / "src" / "content" / "posts"

# filename suffix -> (section heading, tag)
TOPICS = [
    ("ai", "AI", "AI"),
    ("hardware", "硬件", "硬件"),
    ("crypto", "Crypto", "Crypto"),
    ("realestate", "房地产", "房地产"),
]
TOPIC_BY_SUFFIX = {suffix: (heading, tag) for suffix, heading, tag in TOPICS}

FILE_RE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})-(?P<topic>ai|hardware|crypto|realestate)\.json$"
)


def yaml_quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def md_escape(text: str) -> str:
    """Escape Markdown special characters without changing visible text."""
    return (
        text.replace("\\", "\\\\")
        .replace("[", "\\[")
        .replace("]", "\\]")
        .replace("*", "\\*")
        .replace("_", "\\_")
        .replace("`", "\\`")
    )


def md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def md_link(title: str, url: str) -> str:
    safe_title = md_escape(title)
    # Angle-bracket destinations handle parentheses in URLs safely.
    return f"[{safe_title}](<{url}>)"


def chinese_title(date_str: str) -> str:
    year, month, day = (int(p) for p in date_str.split("-"))
    return f"{month} 月 {day} 日情报汇总"


def load_briefs() -> dict[str, dict[str, dict]]:
    if not DATA_DIR.is_dir():
        raise SystemExit(f"data dir not found: {DATA_DIR}")

    by_date: dict[str, dict[str, dict]] = defaultdict(dict)
    for path in sorted(DATA_DIR.glob("*.json")):
        match = FILE_RE.match(path.name)
        if not match:
            continue
        date_str = match.group("date")
        topic = match.group("topic")
        with path.open(encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            raise SystemExit(f"unexpected JSON in {path}")
        by_date[date_str][topic] = data
    return dict(sorted(by_date.items()))


def combine_summary(day_briefs: dict[str, dict]) -> str:
    parts: list[str] = []
    for suffix, heading, _tag in TOPICS:
        brief = day_briefs.get(suffix)
        if not brief:
            continue
        intro = (brief.get("intro") or "").strip()
        if intro:
            parts.append(f"{heading}：{intro}")
    return " ".join(parts)


def render_stats(stats: list) -> str:
    lines = [
        "| 指标 | 数值 | 变动 |",
        "| --- | --- | --- |",
    ]
    for row in stats:
        if not isinstance(row, dict):
            continue
        label = md_cell(str(row.get("label") or ""))
        value = md_cell(str(row.get("value") or ""))
        change = md_cell(str(row.get("change") or ""))
        lines.append(f"| {label} | {value} | {change} |")
    return "\n".join(lines) + "\n"


def render_items(items: list) -> str:
    lines: list[str] = []
    n = 0
    for item in items:
        if not isinstance(item, dict):
            continue
        title = item.get("title") or ""
        url = item.get("url") or ""
        summary = item.get("summary") or ""
        source = item.get("sourceName") or ""
        n += 1
        if url:
            head = f"{n}. **{md_link(title, url)}**"
        else:
            head = f"{n}. **{md_escape(title)}**"
        extra = md_escape(summary)
        if source:
            extra = f"{extra}（{md_escape(source)}）" if extra else f"（{md_escape(source)}）"
        if extra:
            lines.append(f"{head}  \n   {extra}")
        else:
            lines.append(head)
    return "\n\n".join(lines) + ("\n" if lines else "")


def render_section(heading: str, brief: dict) -> str:
    parts = [f"## {heading}", ""]
    intro = brief.get("intro")
    if intro:
        parts.append(str(intro).strip())
        parts.append("")
    stats = brief.get("stats") or []
    if stats:
        parts.append(render_stats(stats))
        parts.append("")
    items = brief.get("items") or []
    if items:
        parts.append(render_items(items))
        parts.append("")
    return "\n".join(parts).rstrip() + "\n"


def build_sections(day_briefs: dict[str, dict]) -> list[dict]:
    """Structured copy of the briefs (exact text) for the custom post layout."""
    sections: list[dict] = []
    for suffix, heading, _tag in TOPICS:
        brief = day_briefs.get(suffix)
        if not brief:
            continue
        stats = []
        for row in brief.get("stats") or []:
            if isinstance(row, dict):
                stats.append(
                    {
                        "label": str(row.get("label") or ""),
                        "value": str(row.get("value") or ""),
                        "change": str(row.get("change") or ""),
                    }
                )
        items = []
        for item in brief.get("items") or []:
            if isinstance(item, dict):
                items.append(
                    {
                        "title": str(item.get("title") or ""),
                        "summary": str(item.get("summary") or ""),
                        "url": str(item.get("url") or ""),
                        "sourceName": str(item.get("sourceName") or ""),
                        "tag": str(item.get("tag") or ""),
                    }
                )
        sections.append(
            {
                "key": suffix,
                "heading": heading,
                "intro": str(brief.get("intro") or "").strip(),
                "stats": stats,
                "items": items,
            }
        )
    return sections


def render_post(date_str: str, day_briefs: dict[str, dict]) -> str:
    tags = [tag for suffix, _heading, tag in TOPICS if suffix in day_briefs]
    summary = combine_summary(day_briefs)
    title = chinese_title(date_str)
    front = [
        "---",
        f"title: {yaml_quote(title)}",
        f"pubDatetime: {date_str}T08:00:00-08:00",
        f"description: {yaml_quote(summary)}",
        "draft: false",
        "hideEditPost: true",
        "timezone: America/Los_Angeles",
        f"sections: {json.dumps(build_sections(day_briefs), ensure_ascii=False)}",
        "tags:",
    ]
    for tag in tags:
        front.append(f"  - {yaml_quote(tag)}")
    front.append("---")
    body_sections: list[str] = []
    for suffix, heading, _tag in TOPICS:
        brief = day_briefs.get(suffix)
        if brief:
            body_sections.append(render_section(heading, brief))
    return "\n".join(front) + "\n\n" + "\n".join(body_sections)


def restore_archived_topics(path: Path, day_briefs: dict[str, dict]) -> dict[str, dict]:
    """Retain published topics when their local source JSON is no longer available."""
    if not path.exists():
        return day_briefs
    merged = dict(day_briefs)
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        return merged
    for line in lines[1:]:
        if line == "---":
            break
        if line.startswith("sections: "):
            for section in json.loads(line[len("sections: "):]):
                key = section["key"]
                if key in TOPIC_BY_SUFFIX and not merged.get(key):
                    merged[key] = section
            break
    return merged


def main() -> int:
    briefs = load_briefs()
    POSTS_DIR.mkdir(parents=True, exist_ok=True)

    if not briefs:
        print("no brief JSON files found", file=sys.stderr)
        return 1

    # Update available dates in place; keep archived posts whose source JSON
    # has already been removed locally.
    for date_str, day_briefs in briefs.items():
        path = POSTS_DIR / f"{date_str}.md"
        day_briefs = restore_archived_topics(path, day_briefs)
        path.write_text(render_post(date_str, day_briefs), encoding="utf-8")
        print(f"wrote {path.name} ({len(day_briefs)} topics)")
    print(f"generated {len(briefs)} posts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
