"""Tests for publish_installer.py, run against a fake `gh` on PATH."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "publish_installer.py"
ZIPS = [
    "QUA-Libraries-Installer-windows.zip",
    "QUA-Libraries-Installer-macos.zip",
    "QUA-Libraries-Installer-linux.zip",
]

FAKE_GH = textwrap.dedent(
    """\
    #!{python}
    import json, os, sys
    from pathlib import Path

    state = json.loads(Path(os.environ["FAKE_GH_STATE"]).read_text())
    with open(os.environ["FAKE_GH_LOG"], "a") as log:
        log.write(json.dumps(sys.argv[1:]) + "\\n")
    args = sys.argv[1:]
    repo = args[args.index("--repo") + 1]
    if args[:2] == ["release", "view"]:
        release = state.get(repo)
        if release is None:
            sys.exit("release not found")
        print(json.dumps(release))
    elif args[:2] == ["release", "download"]:
        name = args[args.index("--pattern") + 1]
        Path(args[args.index("--dir") + 1], name).write_bytes(b"zip")
    """
)


@pytest.fixture
def fake_gh(tmp_path: Path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    gh_path = bin_dir / "gh"
    gh_path.write_text(FAKE_GH.format(python=sys.executable))
    gh_path.chmod(0o755)
    state_file = tmp_path / "state.json"
    log_file = tmp_path / "gh.log"
    log_file.touch()

    def run(state: dict, *args: str) -> tuple[subprocess.CompletedProcess[str], list[list[str]]]:
        state_file.write_text(json.dumps(state))
        env = {
            **os.environ,
            "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
            "FAKE_GH_STATE": str(state_file),
            "FAKE_GH_LOG": str(log_file),
        }
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=env, check=False
        )
        calls = [json.loads(line) for line in log_file.read_text().splitlines()]
        return result, calls

    return run


def core_release(*, draft: bool = False, assets: list[str] = ZIPS) -> dict:
    return {"qm-labs/qua-libs-core": {"isDraft": draft, "assets": [{"name": n} for n in assets]}}


@pytest.mark.skipif(os.name == "nt", reason="fake gh is a POSIX script")
def test_dry_run_downloads_and_does_not_publish(fake_gh) -> None:
    result, calls = fake_gh(core_release(), "v0.1.0", "--dry-run")
    assert result.returncode == 0, result.stderr
    assert "gh release create v0.1.0 --repo qua-platform/qua-libs-releases" in result.stdout
    assert [c[:2] for c in calls].count(["release", "download"]) == 3
    assert not any(c[:2] == ["release", "create"] for c in calls)


@pytest.mark.skipif(os.name == "nt", reason="fake gh is a POSIX script")
def test_publishes_new_release(fake_gh) -> None:
    result, calls = fake_gh(core_release(), "v0.1.0")
    assert result.returncode == 0, result.stderr
    create = next(c for c in calls if c[:2] == ["release", "create"])
    assert create[create.index("--repo") + 1] == "qua-platform/qua-libs-releases"
    assert [Path(arg).name for arg in create[-3:]] == ZIPS
    assert "releases/latest/download/QUA-Libraries-Installer-windows.zip" in result.stdout


@pytest.mark.skipif(os.name == "nt", reason="fake gh is a POSIX script")
def test_refuses_draft_core_release(fake_gh) -> None:
    result, _ = fake_gh(core_release(draft=True), "v0.1.0", "--dry-run")
    assert result.returncode == 1
    assert "still a draft" in result.stderr


@pytest.mark.skipif(os.name == "nt", reason="fake gh is a POSIX script")
def test_missing_zip_fails(fake_gh) -> None:
    result, _ = fake_gh(core_release(assets=ZIPS[:2]), "v0.1.0", "--dry-run")
    assert result.returncode == 1
    assert "missing: QUA-Libraries-Installer-linux.zip" in result.stderr


@pytest.mark.skipif(os.name == "nt", reason="fake gh is a POSIX script")
def test_existing_public_release_needs_clobber(fake_gh) -> None:
    state = {**core_release(), "qua-platform/qua-libs-releases": {"tagName": "v0.1.0"}}
    result, _ = fake_gh(state, "v0.1.0", "--dry-run")
    assert result.returncode == 1
    assert "--clobber" in result.stderr

    result, calls = fake_gh(state, "v0.1.0", "--clobber")
    assert result.returncode == 0, result.stderr
    assert any(c[:2] == ["release", "upload"] and "--clobber" in c for c in calls)
