## [Unreleased]

### Added

- `scripts/publish_installer.py` copies the installer zips from a qua-libs-core release to the public `qua-platform/qua-libs-releases` repo, which customers download from.

### Changed

- Release workflow signs the Windows installer again before the zip is attached to the draft GitHub release. Linux and macOS installers are unchanged.
- Telemetry and installer documentation moved to the Quantum Machines documentation site (https://docs.quantum-machines.co/latest/docs/Libraries/libs_repository/). Installer download links point to `qua-platform/qua-libs-releases`.
- The README is now a short package description, since it is also the PyPI page.

### Removed

- `Tutorials/` moved to the public `qua-platform/qua-libs-tutorials` repo, along with the `tutorials` optional dependencies.
- `docs/telemetry/`, including the duplicate Uptrace scripts. The installer's bundled `telemetry-self-host/` is now the only copy.

## [0.5.3] - 2026-12-09

### Changed

- Sync generic `Tutorials/` content from `qua-platform/qua-libs` main (`3f36d18c`); keep `qua_libs_core.telemetry` on instrumented tutorial scripts and preserve split-only paths (`intro-to-quam` without `trapped_ion`, no `intro-to-QUAlibrate` / `intro-to-qdac2`).

## [0.5.2] - 2026-11-18

### Added

- Installer: a separate **Telemetry** page (setup, then telemetry, then progress) with a short explanation, **Enable telemetry**, **Start local Uptrace**, **Send to a remote Uptrace server** (paste a DSN), and an optional **Site ID**. CLI: `--remote-dsn` and `--site-id`.
- `telemetry.toml` can carry `site_id` under `[telemetry.resource_attributes]` so every computer at one customer site reports as the same site. It is required when sending to a remote Uptrace server and optional for a local-only install. A remote DSN with no `site_id` is not sent; those runs stay in the local file. The installer keeps an existing site id when it rewrites the file.
- Telemetry records `packages`, the installed package versions, once on each run.

## [0.5.1] - 2026-11-04

### Changed

- Release workflow ships unsigned Windows, macOS, and Linux installer zips. Windows signing is skipped so the release can build.

## [0.5.0] - 2026-11-04

### Added

- Installer: `--repo owner/name` (CLI) and a **Repository** field (GUI) to install from any GitHub repo instead of the modality's default, while keeping that modality's folder-layout assumptions. Supports the modality project either at the clone root or nested one level down in `qua-libs-<modality>/`, which is the layout the CS onboarding workflow produces.

### Changed

- Release workflow signs `QUA-Libraries-Installer.exe` with QM's EV certificate before the Windows zip is attached to the draft GitHub release. Linux and macOS installers are unchanged.
- Release workflow passes the tag into the version check explicitly, so a manual run validates the tag that was entered.
- Installer no longer records or shows a qm-qua version up front. The summary page reports the version actually installed.
- Installer has a **QUA SDK** dropdown (GUI) / `--qm-qua-version` (CLI): **Latest available** (default, tries `uv sync --upgrade-package qm-qua`, falls back to uv.lock on failure), **Locked (uv.lock)**, or an exact version — populated from PyPI, and pinning to an exact version fails clearly instead of falling back if it's incompatible. The summary's SDK line is annotated with which of these actually happened.

## [0.4.4] - 2026-10-27

### Added

- Installer: macOS build (Apple Silicon), `QUA-Libraries-Installer-macos.zip`, attached to GitHub releases alongside Windows and Linux.

## [0.4.3] - 2026-10-12

### Changed

- Installer always writes `.qua-libs/telemetry.toml`, with `enabled = false` when telemetry is not selected, instead of skipping the file.
- Release process: promote `develop` to `main` with a local fast-forward merge instead of GitHub's merge button, so `main` and `develop` stay on the same commit.

## [0.4.2] - 2026-10-09

### Fixed

- Fix git filemode error.

### Changed

- Modify docs for building installer locally.

## [0.4.1] - 2026-10-08

### Fixed

- Installer includes core.longpaths to handle long paths during clone.

### Changed

- Remove extra spacing on installer GUI.

## [0.4.0] - 2026-10-08

### Changed

- Installer clones the superconducting modality from `qua-platform/qua-libs-superconducting`.
- Installer failures report a stage-specific exit code and the failing command's output, including guidance when a git clone needs a GitHub sign-in.
- The installer zip includes a README explaining the `_internal` folder.

## [0.3.1] - 2026-09-24

### Added

- Additional CI checks for merges into main branch. Checks version bump and changelog diff.

## [0.3.0] - 2026-09-23

### Added

- Attach Windows and Linux `QUA-Libraries-Installer-*.zip` assets to GitHub releases and link them from the README.

## [0.2.1] - 2026-09-22

### Changed

- Support Python 3.10–3.14 (`requires-python` is now `>=3.10,<3.15`). The installer offers 3.13 and 3.14 as well.

## [0.2.0] - 2026-09-22

### Added

- Local SQLite span store (size-capped) when telemetry is enabled; Uptrace is optional when a DSN is set.
- `start_qca_telemetry` and explicit `trace_*` wrappers; core tutorials are instrumented.
- Installer: `--telemetry` writes local-only config; `--uptrace` starts Docker Uptrace and adds a DSN.

### Changed

- `TelemetryConfig()` is defaults only; `load_project_config()` merges toml and env.
- Env overrides are only `UPTRACE_ENABLED`, `UPTRACE_DSN`, and `QUA_LIBS_TELEMETRY_CONFIG`.
- `get_tracer()` takes no name/version arguments.

## [0.1.0] - 2026-07-21

### Added

- `qua_libs_core` PyPI package with shared telemetry (`qua_libs_core.telemetry`); disabled by default.
- QUA Libraries installer (GUI and CLI) for cloning modality repos, `uv` environments, QUAlibrate, and optional local Uptrace telemetry.
- Generic QUA tutorials under `Tutorials/`.
- Compatibility matrix and release workflows for GitHub and PyPI.
