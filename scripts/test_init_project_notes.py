#!/usr/bin/env python3
"""Regression tests for the Beyond the Map artifact initializer."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile


def _run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run the initializer with captured UTF-8 text output."""
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def main() -> int:
    """Exercise language selection, resume, backup, dry-run, and symlink safety."""
    script = Path(__file__).with_name("init_project_notes.py")
    with tempfile.TemporaryDirectory() as temp_dir:
        root = Path(temp_dir)

        occupied_file = root / "not-a-directory"
        occupied_file.write_text("occupied", encoding="utf-8")
        file_result = _run(script, "--mode", "light", "--output", str(occupied_file))
        assert file_result.returncode == 2, file_result.stderr
        assert "output path is not a directory" in file_result.stderr

        notes = root / "project-notes"
        notes.mkdir()
        state = notes / "project-state.md"
        state.write_text("keep-me", encoding="utf-8")
        directory_result = _run(script, "--mode", "light", "--output", str(notes))
        assert directory_result.returncode == 2, directory_result.stderr
        assert "output directory is not empty" in directory_result.stderr

        resume_result = _run(script, "--mode", "standard", "--lang", "en", "--output", str(notes), "--resume")
        assert resume_result.returncode == 0, resume_result.stderr
        assert state.read_text(encoding="utf-8") == "keep-me"
        assert "# Active Project Plan" in (notes / "plan.md").read_text(encoding="utf-8")

        force_result = _run(script, "--mode", "light", "--lang", "en", "--output", str(notes), "--force")
        assert force_result.returncode == 0, force_result.stderr
        assert (notes / "project-state.md.bak").read_text(encoding="utf-8") == "keep-me"
        assert "# Project State" in state.read_text(encoding="utf-8")

        zh_notes = root / "zh-notes"
        zh_result = _run(script, "--mode", "standard", "--lang", "zh-CN", "--output", str(zh_notes))
        assert zh_result.returncode == 0, zh_result.stderr
        assert "## 项目推进图" in (zh_notes / "project-state.md").read_text(encoding="utf-8")
        assert "### 当前可执行项" in (zh_notes / "plan.md").read_text(encoding="utf-8")

        deep_notes = root / "deep-notes"
        deep_result = _run(script, "--mode", "deep", "--output", str(deep_notes))
        assert deep_result.returncode == 0, deep_result.stderr
        assert (deep_notes / "quiz.md").is_file()
        assert (deep_notes / "retrospective.md").is_file()

        dry_notes = root / "dry-notes"
        dry_result = _run(script, "--mode", "standard", "--output", str(dry_notes), "--dry-run")
        assert dry_result.returncode == 0, dry_result.stderr
        assert "Would initialize" in dry_result.stdout
        assert not dry_notes.exists()

        if hasattr(os, "symlink"):
            linked_output = root / "linked-output"
            linked_output.symlink_to(notes, target_is_directory=True)
            linked_output_result = _run(script, "--mode", "light", "--output", str(linked_output), "--resume")
            assert linked_output_result.returncode == 2, linked_output_result.stderr
            assert "must not be a symlink" in linked_output_result.stderr

            unsafe_notes = root / "unsafe-notes"
            unsafe_notes.mkdir()
            (unsafe_notes / "project-state.md").symlink_to(state)
            linked_target_result = _run(
                script,
                "--mode",
                "light",
                "--output",
                str(unsafe_notes),
                "--force",
            )
            assert linked_target_result.returncode == 2, linked_target_result.stderr
            assert "artifact target must not be a symlink" in linked_target_result.stderr

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
