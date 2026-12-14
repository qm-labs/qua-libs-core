# Compatibility matrix

Tested package combinations for QUA Libraries releases. Use this table when
planning an install or validating your environment.

| qua-libs-core | qm-qua | Python | Notes |
|---------------|--------|--------|-------|
| 0.5.4 | 1.3.1 (lockfile) | 3.10–3.14 | Requires `uptrace>=1.28.1`, so an upgrade cannot fall back to an old `uptrace` that fails to import with a newer OpenTelemetry SDK. No other behavior change. |
| 0.5.3 | 1.3.1 (lockfile) | 3.10–3.14 | Generic `Tutorials/` content synced from `qua-platform/qua-libs` main (`3f36d18c`); telemetry on instrumented tutorial scripts unchanged in behavior. |
| 0.5.2 | 1.3.1 (lockfile) | 3.10–3.14 | Installer telemetry page can record locally, start local Uptrace, or send to a remote DSN with a required `site_id`. Runs include installed package versions and omit the computer hostname. Installer zips are unsigned. |
| 0.5.1 | 1.3.1 (lockfile) | 3.10–3.14 | Same installer behavior as 0.5.0. Installer zips are unsigned so the release workflow can build. |
| 0.5.0 | 1.3.1 (lockfile) | 3.10–3.14 | Installer can install latest, the lockfile pin, or a chosen qm-qua version. `--repo` accepts a customer repo, including one with `qua-libs-<modality>/` nested inside. |
| 0.4.4 | 1.3.1 | 3.10–3.14 | Installer also ships an Apple Silicon macOS build. |
| 0.4.3 | 1.3.1 | 3.10–3.14 | Installer always writes telemetry.toml (enabled or not). |
| 0.4.0 | 1.3.1 | 3.10–3.14 | Installer reports stage-specific errors. Fix superconducting git repo path. |
| 0.3.0 | 1.3.1 | 3.10–3.14 | Installer artifact included in release. |
| 0.2.1 | 1.3.1 | 3.10–3.14 | Package metadata allows 3.13 and 3.14. Installer default remains 3.12. |
| 0.2.0 | 1.3.1 | 3.10, 3.11, 3.12 | Local-first telemetry; optional Uptrace. Same SDK combo as 0.1.0. |
| 0.1.0 | 1.3.1 | 3.10, 3.11, 3.12 | Tested combination for superconducting and NV workspace installs. |

After installation, the complete summary shows the **QUA SDK version actually
installed** in your environment.

## Manual installs

Use the installer when possible. For advanced setups, clone the modality
repository and follow its README.

## Release notes

QUA SDK release notes:
https://docs.quantum-machines.co/latest/docs/Release_notes/release_notes/
