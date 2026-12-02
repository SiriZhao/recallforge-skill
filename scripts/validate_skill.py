"""Validate the source Skill and generated release archives."""

from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from recallforge.version import get_version  # noqa: E402


SKILL = ROOT / "skill" / "recallforge"
VERSION = get_version()
REQUIRED = [
    "SKILL.md",
    "agents/openai.yaml",
    "references/review-methodology.md",
    "references/active-recall.md",
    "references/exam-simulation.md",
    "references/material-intelligence.md",
    "workflows/learning-loop.md",
    "workflows/interactive-components.md",
    "workflows/exam-mode.md",
    "profiles/default.json",
    "adapters/chatgpt.md",
    "adapters/claude.md",
    "templates/study-state.md",
    "assets/self-test/mini-course.md",
    "assets/self-test/multimodal/probability-slide.svg",
]


def check(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"validation failed: {message}")


def main() -> None:
    for item in REQUIRED:
        check((SKILL / item).is_file(), f"missing skill/{item}")
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    check(text.startswith("---\n"), "SKILL.md frontmatter missing")
    check("name: recallforge" in text, "skill name must be recallforge")
    check("self-test" in text and "multimodal-test" in text and "inspect-materials" in text, "material routes missing")
    check("interactive-first" in text and "event_id" in text, "interactive protocol missing")
    check(not any(marker in text for marker in ("interactive-study-review", "2.2.0", "2.1.2")), "stale product reference")
    check(not (ROOT / "skill" / "interactive-study-review").exists(), "old standalone Skill still present")

    manifest_path = ROOT / "recallforge-plugin" / ".codex-plugin" / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    check(manifest["version"] == VERSION, "plugin source version mismatch")
    check((ROOT / "schemas" / "interactive_event.schema.json").is_file(), "interaction schema missing")
    check((ROOT / "schemas" / "learning_state.schema.json").is_file(), "state schema missing")

    for package in sorted((ROOT / "dist").glob("recallforge-*-v*.zip")):
        with zipfile.ZipFile(package) as archive:
            names = set(archive.namelist())
        if "plugin" in package.name:
            check(".codex-plugin/plugin.json" in names, "plugin manifest missing")
            check("skills/recallforge/SKILL.md" in names, "generated plugin skill missing")
            check("skills/recallforge/workflows/interactive-components.md" in names, "generated plugin workflow missing")
        else:
            check("recallforge/SKILL.md" in names, "skill archive structure")
            check("scripts/install.ps1" in names and "scripts/install.sh" in names, "install scripts missing")

    sums = ROOT / "dist" / "SHA256SUMS.txt"
    if sums.is_file():
        for line in sums.read_text(encoding="utf-8").splitlines():
            digest, filename = line.split("  ", 1)
            check(hashlib.sha256((ROOT / "dist" / filename).read_bytes()).hexdigest() == digest, f"checksum mismatch: {filename}")
    print(f"RecallForge Skill validation passed for {VERSION}")


if __name__ == "__main__":
    main()
