"""Validate the portable interactive-study-review package."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    ROOT / "SKILL.md",
    ROOT / "reference.md",
    ROOT / "examples.md",
    ROOT / "README.md",
    ROOT / "README.en.md",
    ROOT / "INSTALL.md",
    ROOT / "INSTALL-PROMPT.zh-CN.md",
    ROOT / "CHAT-START.md",
    ROOT / "templates" / "study-state.md",
    ROOT / "templates" / "session-log.md",
    ROOT / "templates" / "exam-blueprint.md",
]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> int:
    for path in REQUIRED:
        if not path.is_file():
            fail(f"missing file: {path.relative_to(ROOT)}")

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    lines = skill.splitlines()
    if len(lines) >= 500:
        fail(f"SKILL.md has {len(lines)} lines, expected fewer than 500")
    if not skill.startswith("---\n") or "\n---\n" not in skill[4:]:
        fail("SKILL.md frontmatter is missing")
    frontmatter = skill[4 : skill.index("\n---\n", 4)]
    if not re.search(r"^name:\s*interactive-study-review\s*$", frontmatter, re.M):
        fail("frontmatter name is incorrect")
    if not re.search(r"^description:\s*", frontmatter, re.M):
        fail("frontmatter description is missing")
    if "disable-model-invocation: true" not in frontmatter:
        fail("explicit invocation boundary is missing")

    for marker in (
        "PAST-",
        "ORIG-",
        "必须严格大于 85%",
        "当前客户端提供原生单选",
        "pending_action",
        "templates/study-state.md",
    ):
        if marker not in skill:
            fail(f"required rule is missing: {marker}")

    examples = (ROOT / "examples.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## 示例", examples, re.M)
    if len(headings) < 3:
        fail("fewer than three acceptance examples")

    chinese_readme = (ROOT / "README.md").read_text(encoding="utf-8")
    english_readme = (ROOT / "README.en.md").read_text(encoding="utf-8")
    if "一分钟开始" not in chinese_readme or "Start in one minute" not in english_readme:
        fail("bilingual product readmes are incomplete")
    if "不需要会编程" not in chinese_readme or "You do not need to know how to code" not in english_readme:
        fail("beginner-friendly onboarding is missing")
    if "skill/interactive-study-review" not in (ROOT / "INSTALL-PROMPT.zh-CN.md").read_text(encoding="utf-8"):
        fail("agent install prompt is missing the repository source")

    for path in REQUIRED:
        text = path.read_text(encoding="utf-8")
        if "TODO" in text or "TBD" in text:
            fail(f"unfinished placeholder in {path.relative_to(ROOT)}")

    print(f"OK: {len(REQUIRED)} required files, {len(lines)} SKILL.md lines, {len(headings)} examples")
    return 0


if __name__ == "__main__":
    sys.exit(main())
