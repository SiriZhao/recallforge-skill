"""Build reproducible RecallForge v3 Skill and Plugin archives."""

from __future__ import annotations

import gzip
import hashlib
import json
import shutil
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from recallforge.version import get_version  # noqa: E402


VERSION = get_version()
DIST = ROOT / "dist"
SKILL = ROOT / "skill" / "recallforge"
PLUGIN_SOURCE = ROOT / "recallforge-plugin"


def _zip_timestamp() -> tuple[int, int, int, int, int, int]:
    return (1980, 1, 1, 0, 0, 0)


def archive(source: Path, output: Path, prefix: str = "") -> None:
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive_file:
        for path in sorted(source.rglob("*")):
            if not path.is_file():
                continue
            relative = f"{prefix}{path.relative_to(source).as_posix()}"
            info = zipfile.ZipInfo(relative, _zip_timestamp())
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive_file.writestr(info, path.read_bytes())


def normalized_tarinfo(tarinfo: tarfile.TarInfo) -> tarfile.TarInfo:
    tarinfo.mtime = 0
    tarinfo.uid = tarinfo.gid = 0
    tarinfo.uname = tarinfo.gname = ""
    tarinfo.mode = 0o644 if tarinfo.isfile() else 0o755
    return tarinfo


def _clean_dist() -> None:
    DIST.mkdir(exist_ok=True)
    for path in DIST.iterdir():
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()


def _stage_plugin(stage_root: Path) -> Path:
    stage = stage_root / "recallforge-plugin"
    shutil.copytree(PLUGIN_SOURCE, stage, ignore=shutil.ignore_patterns("skills"))
    generated_skill = stage / "skills" / "recallforge"
    shutil.copytree(SKILL, generated_skill)
    manifest_path = stage / ".codex-plugin" / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["version"] = VERSION
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return stage


def main() -> None:
    _clean_dist()
    skill_zip = DIST / f"recallforge-skill-v{VERSION}.zip"
    plugin_zip = DIST / f"recallforge-plugin-v{VERSION}.zip"
    skill_tar = DIST / f"recallforge-skill-v{VERSION}.tar.gz"

    with tempfile.TemporaryDirectory(prefix="recallforge-release-") as temporary:
        stage_root = Path(temporary)
        plugin_stage = _stage_plugin(stage_root)
        archive(SKILL, skill_zip, "recallforge/")
        with zipfile.ZipFile(skill_zip, "a", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive_file:
            for name in ("install.ps1", "install.sh"):
                path = ROOT / "scripts" / name
                info = zipfile.ZipInfo(f"scripts/{name}", _zip_timestamp())
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive_file.writestr(info, path.read_bytes())
        archive(plugin_stage, plugin_zip)
        with skill_tar.open("wb") as raw:
            with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as compressed:
                with tarfile.open(fileobj=compressed, mode="w") as tar:
                    tar.add(SKILL, arcname="recallforge", filter=normalized_tarinfo)

    artifacts = (skill_zip, plugin_zip, skill_tar)
    checksums = "\n".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}" for path in artifacts)
    (DIST / "SHA256SUMS.txt").write_text(checksums + "\n", encoding="utf-8")

    import subprocess

    subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_skill.py")], cwd=ROOT, check=True)
    print(f"RecallForge {VERSION} release artifacts written to {DIST}")


if __name__ == "__main__":
    main()
