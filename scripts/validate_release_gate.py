"""Validate release invariants without treating old host evidence as current."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from recallforge.version import get_version  # noqa: E402


def fail(message: str) -> None:
    raise SystemExit(f"release gate failed: {message}")


def _check_markdown_links() -> None:
    broken: list[str] = []
    files = list((ROOT / "docs").rglob("*.md")) + [ROOT / "README.md", ROOT / "README.zh-CN.md"]
    pattern = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
    for file in files:
        for match in pattern.finditer(file.read_text(encoding="utf-8")):
            target = match.group(1)
            if target.startswith(("https:", "http:", "mailto:")):
                continue
            if not (file.parent / target).exists():
                broken.append(f"{file.relative_to(ROOT)}: {target}")
    if broken:
        fail("broken markdown links:\n" + "\n".join(broken))


def main() -> None:
    version = get_version()
    if version != "3.0.0":
        fail(f"expected v3.0.0 candidate, found {version}")
    manifest = json.loads((ROOT / "recallforge-plugin" / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    if manifest.get("version") != version:
        fail(f"plugin version mismatch: {manifest.get('version')} != {version}")
    print("VERSION_FREEZE_OK", {"VERSION": version, "plugin": manifest["version"]})

    evidence_path = ROOT / "verification" / "host-verification.json"
    evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    if evidence.get("schema_version") != 1 or evidence.get("source_revision") != "working-tree-candidate":
        fail("host verification record is not a v3 candidate record")
    statuses = evidence.get("hosts", {})
    if not statuses or any("status" not in item for item in statuses.values()):
        fail("host verification statuses are incomplete")
    print("HOST_EVIDENCE_CLASSIFIED", {host: item["status"] for host, item in statuses.items()})

    ocr = ROOT / "benchmarks" / "results" / "ocr-windows-reference.json"
    if ocr.is_file():
        json.loads(ocr.read_text(encoding="utf-8"))
        print("OCR_REFERENCE_PRESENT")
    else:
        print("OCR_REFERENCE_UNAVAILABLE")

    _check_markdown_links()
    print("MARKDOWN_LINKS_OK")

    sums = ROOT / "dist" / "SHA256SUMS.txt"
    if not sums.is_file():
        fail("release checksums are missing; run scripts/build_release.py")
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, filename = line.split("  ", 1)
        artifact = ROOT / "dist" / filename
        if not artifact.is_file() or hashlib.sha256(artifact.read_bytes()).hexdigest() != digest:
            fail(f"checksum mismatch: {filename}")
    print("ARTIFACT_CHECKSUMS_OK")


if __name__ == "__main__":
    sys.exit(main())
