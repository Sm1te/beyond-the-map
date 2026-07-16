#!/usr/bin/env python3
"""Initialize Beyond the Map project artifacts using only the Python standard library."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys

MODE_FILES: dict[str, dict[str, str]] = {
    "light": {
        "PROJECT_STATE.template.md": "project-state.md",
    },
    "standard": {
        "PROJECT_STATE.template.md": "project-state.md",
        "UNKNOWN_REGISTER.template.md": "unknowns.md",
        "DESIGN.template.md": "design.md",
        "PLAN.template.md": "plan.md",
        "IMPLEMENTATION_NOTES.template.md": "implementation-notes.md",
        "FINAL_EXPLAINER.template.md": "final-explainer.md",
    },
    "deep": {
        "PROJECT_STATE.template.md": "project-state.md",
        "UNKNOWN_REGISTER.template.md": "unknowns.md",
        "DESIGN.template.md": "design.md",
        "PLAN.template.md": "plan.md",
        "IMPLEMENTATION_NOTES.template.md": "implementation-notes.md",
        "FINAL_EXPLAINER.template.md": "final-explainer.md",
        "QUIZ.template.md": "quiz.md",
        "RETROSPECTIVE.template.md": "retrospective.md",
    },
}
LANGUAGES = ("en", "zh-CN")


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for mode, artifact language, output policy, and preview behavior."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODE_FILES, required=True)
    parser.add_argument("--lang", choices=LANGUAGES, default="en")
    parser.add_argument("--output", default="project-notes", help="Destination directory")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Back up and replace existing artifact files.",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Add missing artifacts while preserving existing files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the changes without creating or modifying files.",
    )
    return parser.parse_args()


def _backup_path(target: Path) -> Path:
    """Return the first unused sibling backup path for an existing artifact."""
    candidate = target.with_name(f"{target.name}.bak")
    index = 1
    while candidate.exists() or candidate.is_symlink():
        candidate = target.with_name(f"{target.name}.bak.{index}")
        index += 1
    return candidate


def _validate_output(output: Path, allow_existing: bool) -> str | None:
    """Reject unsafe or ambiguous output targets before any write occurs."""
    if output.is_symlink():
        return f"output directory must not be a symlink: {output}"
    if output.exists() and not output.is_dir():
        return f"output path is not a directory: {output}"
    if output.is_dir() and any(output.iterdir()) and not allow_existing:
        return f"output directory is not empty: {output}; use --resume or choose a new path"
    return None


def _copy_artifacts(
    assets: Path,
    output: Path,
    mode: str,
    force: bool,
    dry_run: bool,
) -> tuple[list[str], list[str], list[str]]:
    """Copy the selected templates, preserving or backing up existing artifacts safely."""
    created: list[str] = []
    skipped: list[str] = []
    backups: list[str] = []

    for template_name, target_name in MODE_FILES[mode].items():
        source = assets / template_name
        target = output / target_name
        if not source.is_file() or source.is_symlink():
            raise ValueError(f"missing or unsafe template: {source}")
        if target.is_symlink():
            raise ValueError(f"artifact target must not be a symlink: {target}")
        if target.exists() and not force:
            skipped.append(target_name)
            continue
        if target.exists():
            backup = _backup_path(target)
            backups.append(backup.name)
            if not dry_run:
                shutil.copy2(target, backup)
        created.append(target_name)
        if not dry_run:
            shutil.copyfile(source, target)

    return created, skipped, backups


def main() -> int:
    """Validate the destination, initialize localized artifacts, and report every effect."""
    args = parse_args()
    skill_root = Path(__file__).resolve().parents[1]
    assets = skill_root / "assets" / args.lang
    output = Path(args.output).expanduser().absolute()

    error = _validate_output(output, allow_existing=args.resume or args.force)
    if error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    if not args.dry_run:
        output.mkdir(parents=True, exist_ok=True)

    try:
        created, skipped, backups = _copy_artifacts(
            assets=assets,
            output=output,
            mode=args.mode,
            force=args.force,
            dry_run=args.dry_run,
        )
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    prefix = "Would initialize" if args.dry_run else "Initialized"
    print(f"{prefix} Beyond the Map ({args.mode}, {args.lang}) in {output}")
    if created:
        print("Would create: " if args.dry_run else "Created: ", end="")
        print(", ".join(created))
    if skipped:
        print("Preserved existing: " + ", ".join(skipped))
    if backups:
        print("Would back up: " if args.dry_run else "Backed up: ", end="")
        print(", ".join(backups))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
