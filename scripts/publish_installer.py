#!/usr/bin/env python3
"""Copy the installer zips from a qua-libs-core GitHub release to the public releases repo.

qua-libs-core is private, so its release assets cannot be downloaded by customers.
This script downloads the three installer zips from the core release and attaches
them to a release with the same tag in the public repo, which the documentation
links to. It uses the GitHub CLI (`gh`) with your own login.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from changelog_release_notes import CHANGELOG_FILE, extract_release_notes, normalize_version

SOURCE_REPO = "qm-labs/qua-libs-core"
TARGET_REPO = "qua-platform/qua-libs-releases"
INSTALLER_ZIPS = (
    "QUA-Libraries-Installer-windows.zip",
    "QUA-Libraries-Installer-macos.zip",
    "QUA-Libraries-Installer-linux.zip",
)


def gh(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(["gh", *args], capture_output=True, text=True, check=check)
    except FileNotFoundError:
        raise SystemExit("GitHub CLI (gh) not found. Install it and run `gh auth login`.") from None
    except subprocess.CalledProcessError as exc:
        raise SystemExit(f"gh {' '.join(args)} failed:\n{exc.stderr.strip()}") from None


def source_release(tag: str, repo: str) -> dict:
    result = gh("release", "view", tag, "--repo", repo, "--json", "isDraft,assets", check=False)
    if result.returncode != 0:
        raise SystemExit(f"No release {tag} in {repo}:\n{result.stderr.strip()}")
    return json.loads(result.stdout)


def target_release_exists(tag: str, repo: str) -> bool:
    return gh("release", "view", tag, "--repo", repo, "--json", "tagName", check=False).returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tag", help="Release tag, e.g. v0.6.0")
    parser.add_argument("--source", default=SOURCE_REPO, help=f"Repo to copy from (default: {SOURCE_REPO})")
    parser.add_argument("--target", default=TARGET_REPO, help=f"Repo to publish to (default: {TARGET_REPO})")
    parser.add_argument(
        "--notes-file",
        type=Path,
        help="Release notes for the public release (default: the tag's CHANGELOG.md section)",
    )
    parser.add_argument(
        "--allow-draft",
        action="store_true",
        help="Copy from a draft core release instead of requiring it to be published first",
    )
    parser.add_argument(
        "--clobber",
        action="store_true",
        help="If the public release already exists, replace its installer zips",
    )
    parser.add_argument("--dry-run", action="store_true", help="Download and check, but do not publish")
    args = parser.parse_args()

    release = source_release(args.tag, args.source)
    if release["isDraft"] and not args.allow_draft:
        raise SystemExit(f"{args.source} release {args.tag} is still a draft. Publish it first, or pass --allow-draft.")
    asset_names = {asset["name"] for asset in release["assets"]}
    missing = [name for name in INSTALLER_ZIPS if name not in asset_names]
    if missing:
        raise SystemExit(f"{args.source} release {args.tag} is missing: {', '.join(missing)}")

    exists = target_release_exists(args.tag, args.target)
    if exists and not args.clobber:
        raise SystemExit(f"{args.target} already has release {args.tag}. Pass --clobber to replace its zips.")

    if args.notes_file:
        notes = args.notes_file.read_text(encoding="utf-8")
    else:
        notes = extract_release_notes(CHANGELOG_FILE.read_text(encoding="utf-8"), normalize_version(args.tag))

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for name in INSTALLER_ZIPS:
            gh("release", "download", args.tag, "--repo", args.source, "--pattern", name, "--dir", str(tmp_dir))
        files = [str(tmp_dir / name) for name in INSTALLER_ZIPS]
        notes_path = tmp_dir / "release-notes.md"
        notes_path.write_text(notes, encoding="utf-8")

        if exists:
            command = ["release", "upload", args.tag, "--repo", args.target, "--clobber", *files]
        else:
            command = [
                "release",
                "create",
                args.tag,
                "--repo",
                args.target,
                "--title",
                args.tag,
                "--notes-file",
                str(notes_path),
                "--target",
                "main",
                *files,
            ]

        if args.dry_run:
            print("Dry run. Would run:\n  gh " + " ".join(command))
            print(f"\nRelease notes:\n{notes}")
            return 0
        gh(*command)

    print(f"Published {args.tag} to {args.target}:")
    for name in INSTALLER_ZIPS:
        print(f"  https://github.com/{args.target}/releases/latest/download/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
