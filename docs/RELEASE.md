# Release process

The installable package is **`qua_libs_core`** (telemetry and shared utilities).
The graphical installer lives in this repository but is **not** included in the
PyPI wheel/sdist. This repository is private, so customers download the installer
from the public [qua-platform/qua-libs-releases](https://github.com/qua-platform/qua-libs-releases)
repo instead (see *Publish the installer* below).

## Version
Package version is defined once in:

```python
# qua_libs_core/__init__.py
__version__ = "0.2.1"
```

Use the helper script (updates [`qua_libs_core/__init__.py`](qua_libs_core/__init__.py) and [`tools/installer/installer.json`](../tools/installer/installer.json) → `release.qua_libs_core`):

```bash
uv run python scripts/bump_version.py 0.1.1
```

When changing version, also update [`CHANGELOG.md`](../CHANGELOG.md) (release notes source) and [`docs/COMPATIBILITY.md`](COMPATIBILITY.md). The installed qm-qua version comes from the modality repo's lockfile, not from `installer.json`.

## Branches

| Branch | Role |
|--------|------|
| `develop` | Default integration branch. Feature PRs merge here. |
| `main` | Released history only. Updated by merging `develop` when cutting a version. |

Do not push commits directly to `main`. Do not rebase or force-push `main`.

## Testing an installer change

Build it locally and run `dist/QUA-Libraries-Installer/` directly. See
[`tools/installer/README.md`](../tools/installer/README.md#building-locally-test-a-change-without-a-release).
No tag, release, or version bump needed.

## Release

1. On `develop`, bump the version and related files (see *Version* above).
2. Open a Pull Request **`develop` → `main`**, for CI and review. The
   `release-bump` job (PRs and pushes to `main` only) requires
   `qua_libs_core.__version__` to be strictly greater than on current `main`,
   `CHANGELOG.md` to differ, and a non-empty `## [x.y.z]` section for the new
   version.
3. Once CI is green, merge it yourself with a fast-forward instead of
   GitHub's merge button. **Every** button option — Create a merge commit,
   Squash and merge, even Rebase and merge — makes a *new* commit on `main`
   with a different hash than the one on `develop`, even when the file
   content ends up identical. That is what keeps splitting the branches
   apart. A fast-forward moves `main` to literally the same commit, so
   there is nothing left to diverge:

   ```bash
   git fetch origin
   git checkout main
   git merge --ff-only origin/develop
   git push origin main
   ```

   GitHub closes the pull request on its own once it sees `main` contains
   that commit. `main` and `develop` now point at the exact same commit —
   do not rebase or re-sync `develop` afterward; there is nothing to do.
4. Tag that commit on **`main`** (now the same commit as `develop`):

```bash
uv sync
uv run pre-commit run --all-files
uv run pytest
uv build
uv run python scripts/check_release_version.py v0.1.1
git tag v0.1.1
git push origin v0.1.1
```

Pushing a tag matching `v*.*.*` triggers
[`release_github.yaml`](../.github/workflows/release_github.yaml) (test, build,
sign the Windows installer, draft GitHub release).

Publish that draft on GitHub to trigger
[`release_pypi.yaml`](../.github/workflows/release_pypi.yaml) (PyPI upload).

Retry PyPI only: Actions → **Publish release to PyPI**, ref `v0.1.1`.

5. Publish the installer to the public releases repo (next section).

## Publish the installer

Release assets on this private repo are not downloadable by customers. After
the core release is published, copy its three installer zips to a release with
the same tag in
[qua-platform/qua-libs-releases](https://github.com/qua-platform/qua-libs-releases):

```bash
uv run python scripts/publish_installer.py v0.1.1 --dry-run   # download and check only
uv run python scripts/publish_installer.py v0.1.1
```

The script uses your own `gh` login, so you need write access to
`qua-platform/qua-libs-releases`. It refuses a draft core release
(`--allow-draft` overrides), refuses to overwrite an existing public release
(`--clobber` replaces its zips), and uses the tag's `CHANGELOG.md` section as the
release notes (`--notes-file` overrides). Those notes are public, so keep
changelog entries customer-appropriate.

## Workflows

| File | Trigger |
|------|---------|
| `release_github.yaml` | Tag `v*.*.*` |
| `release_pypi.yaml` | GitHub release published |
| `reusable-build.yaml` | Called by the above |

| Artifact | Contents |
|----------|----------|
| PyPI wheel | `qua_libs_core` package + LICENSE metadata |
| PyPI sdist | `qua_libs_core` source only |
| GitHub release (private) | Wheel, sdist, `QUA-Libraries-Installer-windows.zip`, `QUA-Libraries-Installer-macos.zip`, and `QUA-Libraries-Installer-linux.zip` |
| qua-libs-releases release (public) | The three installer zips, copied by `scripts/publish_installer.py` |

Public download links, used by the documentation site and the qua-libs-releases README:

- `https://github.com/qua-platform/qua-libs-releases/releases/latest/download/QUA-Libraries-Installer-windows.zip`
- `https://github.com/qua-platform/qua-libs-releases/releases/latest/download/QUA-Libraries-Installer-macos.zip`
- `https://github.com/qua-platform/qua-libs-releases/releases/latest/download/QUA-Libraries-Installer-linux.zip`

Keep those filenames if you change the zip step; `scripts/publish_installer.py`
expects them too. The links only work after a **published** qua-libs-releases
release that includes the zips.

Not published to PyPI: `tools/installer/`, tests, docs. Customers get the
installer from qua-libs-releases.

## Installer alignment

`installer.json` records the tested combo:

```json
"release": {
  "qua_libs_core": "0.2.1"
}
```

`release.qua_libs_core` stays in sync with `qua_libs_core.__version__`. The
install summary reports the qm-qua version actually installed from the
modality lockfile. Record tested SDK combinations in
[`docs/COMPATIBILITY.md`](COMPATIBILITY.md).
