#!/usr/bin/env python3
"""Regenerate the index block in README.md from the per-issue markdown files.

Usage:  python3 scripts/build_index.py          (run from anywhere)

Reads every `<direction>/<date>.md` file (ai-agent/, embodied-ai/, llm/, ai-infra/),
parses its small YAML frontmatter (date, issue, direction, tags) and its question
headings (`**1.〔基础〕...**`), then rewrites the block between the markers

    <!-- INDEX:START -->
    <!-- INDEX:END -->

in README.md.  Standard library only.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- INDEX:START -->"
END = "<!-- INDEX:END -->"

# (dir, label, emoji) in rotation order
DIRECTIONS = [
    ("ai-agent", "AI Agent", "🤖"),
    ("embodied-ai", "具身智能", "🦾"),
    ("llm", "大模型", "🧠"),
    ("ai-infra", "模型部署推理", "🔧"),
    ("ai-image-video", "AI 图像与视频创作", "🎨"),
    ("multimodal", "多模态", "🌈"),
    ("digital-human", "AI 数字人", "🧑‍💻"),
]

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
QUESTION_RE = re.compile(r"^\*\*\d+\.\s*〔[^〕]+〕(.+?)\*\*\s*$", re.M)


def parse_front_matter(text: str) -> tuple[dict, str]:
    """Minimal frontmatter parser: `key: value` and `tags: [a, b]`."""
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return {}, text
    meta: dict[str, object] = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if value.startswith("[") and value.endswith("]"):
            meta[key] = [v.strip().strip('"').strip("'") for v in value[1:-1].split(",") if v.strip()]
        else:
            meta[key] = value.strip('"').strip("'")
    return meta, text[m.end():]


def collect() -> dict[str, list[dict]]:
    by_dir: dict[str, list[dict]] = {d: [] for d, _, _ in DIRECTIONS}
    for d, _, _ in DIRECTIONS:
        folder = ROOT / d
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.md"), reverse=True):
            meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
            by_dir[d].append({
                "path": f"{d}/{path.name}",
                "date": str(meta.get("date") or path.stem),
                "issue": meta.get("issue"),
                "tags": meta.get("tags") or [],
                "questions": QUESTION_RE.findall(body),
            })
    return by_dir


def render(by_dir: dict[str, list[dict]]) -> str:
    lines: list[str] = []
    for d, label, emoji in DIRECTIONS:
        items = by_dir.get(d) or []
        lines.append(f"### {emoji} {label}（`{d}/`）")
        lines.append("")
        if not items:
            lines.append("_暂无收录_")
            lines.append("")
            continue
        for it in items:
            issue = str(it["issue"]) if it["issue"] not in (None, "") else ""
            label = f"第 {issue} 天" if issue else str(it["date"])
            tags = "、".join(it["tags"]) if it["tags"] else ""
            line = f"- [{label}]({it['path']})" + (f" · {tags}" if tags else "")
            lines.append(line)
            for q in it["questions"]:
                lines.append(f"  - {q}")
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def main() -> int:
    block = render(collect())
    readme = README.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        raise SystemExit("README.md is missing <!-- INDEX:START --> / <!-- INDEX:END --> markers")
    head, _, rest = readme.partition(START)
    _, _, tail = rest.partition(END)
    new = f"{head}{START}\n{block}{END}{tail}"
    if new != readme:
        README.write_text(new, encoding="utf-8")
        print("README index updated")
    else:
        print("README index already up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
