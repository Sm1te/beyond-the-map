#!/usr/bin/env python3
"""Validate the Beyond the Map package before installation or release."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
SKILL_NAME = "beyond-the-map"
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
LOCAL_LINK_RE = re.compile(r"\[[^]]*]\((?!https?://|mailto:|#)([^)#]+)(?:#[^)]+)?\)")
ABSOLUTE_PATH_PATTERNS = (
    re.compile(r"/Users/[^/\s]+/"),
    re.compile(r"/home/[^/\s]+/"),
    re.compile(r"/mnt/data(?:/|\b)"),
    re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+\\"),
)
JUNK_NAMES = {".DS_Store", "Thumbs.db", "__pycache__"}
JUNK_SUFFIXES = {".pyc", ".pyo", ".swp"}
TEMPLATE_NAMES = {
    "PROJECT_STATE.template.md",
    "UNKNOWN_REGISTER.template.md",
    "DESIGN.template.md",
    "PLAN.template.md",
    "IMPLEMENTATION_NOTES.template.md",
    "FINAL_EXPLAINER.template.md",
    "QUIZ.template.md",
    "RETROSPECTIVE.template.md",
}
REQUIRED = {
    "SKILL.md",
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "CREDITS.md",
    "THIRD_PARTY_NOTICES.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    ".gitignore",
    ".github/workflows/ci.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/pull_request_template.md",
    "agents/openai.yaml",
    "references/01-discover.md",
    "references/02-design.md",
    "references/03-plan.md",
    "references/04-execute-verify.md",
    "references/05-present-internalize.md",
    "references/06-retro.md",
    "references/language-zh-CN.md",
    "scripts/init_project_notes.py",
    "scripts/test_init_project_notes.py",
    "scripts/validate_package.py",
    "evals/evals.json",
    "evals/trigger_queries.json",
    "evals/README.md",
    "examples/INVOCATIONS.md",
} | {f"assets/{language}/{name}" for language in ("en", "zh-CN") for name in TEMPLATE_NAMES}


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse the deliberately simple top-level YAML fields used by SKILL.md."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is not closed")
    result: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"unsupported frontmatter line: {line}")
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result


def _load_json(relative: str, errors: list[str]) -> object | None:
    """Load one JSON file and append a stable validation error on failure."""
    path = ROOT / relative
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"invalid JSON in {relative}: {exc}")
        return None


def _validate_evals(errors: list[str]) -> None:
    """Validate behavioral eval identifiers, prompts, and objective expectations."""
    payload = _load_json("evals/evals.json", errors)
    if not isinstance(payload, dict):
        return
    if payload.get("skill_name") != SKILL_NAME:
        errors.append("evals/evals.json skill_name must match frontmatter name")
    evals = payload.get("evals")
    if not isinstance(evals, list) or not evals:
        errors.append("evals/evals.json must contain a non-empty evals list")
        return
    ids: list[str | int] = []
    for index, item in enumerate(evals):
        if not isinstance(item, dict):
            errors.append(f"eval {index} must be an object")
            continue
        eval_id = item.get("id")
        if not isinstance(eval_id, (str, int)) or eval_id == "":
            errors.append(f"eval {index} has an invalid id")
        else:
            ids.append(eval_id)
        for field in ("prompt", "expected_output"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"eval {eval_id!r} requires non-empty {field}")
        expectations = item.get("expectations")
        if not isinstance(expectations, list) or not expectations or not all(
            isinstance(value, str) and value.strip() for value in expectations
        ):
            errors.append(f"eval {eval_id!r} requires non-empty string expectations")
    if len(ids) != len(set(ids)):
        errors.append("eval IDs must be unique")


def _validate_triggers(errors: list[str]) -> None:
    """Validate a balanced, realistic trigger boundary set."""
    payload = _load_json("evals/trigger_queries.json", errors)
    if not isinstance(payload, dict):
        return
    if payload.get("skill_name") != SKILL_NAME:
        errors.append("evals/trigger_queries.json skill_name must match frontmatter name")
    queries = payload.get("queries")
    if not isinstance(queries, list):
        errors.append("trigger_queries.json must contain a queries list")
        return
    if len(queries) < 20:
        errors.append("trigger_queries.json must contain at least 20 boundary cases")
    prompts: list[str] = []
    positives = 0
    negatives = 0
    for index, item in enumerate(queries):
        if not isinstance(item, dict) or not isinstance(item.get("prompt"), str):
            errors.append(f"trigger query {index} must contain a string prompt")
            continue
        if not isinstance(item.get("should_trigger"), bool):
            errors.append(f"trigger query {index} must contain boolean should_trigger")
            continue
        prompt = item["prompt"].strip()
        if not prompt:
            errors.append(f"trigger query {index} has an empty prompt")
        prompts.append(prompt)
        positives += int(item["should_trigger"])
        negatives += int(not item["should_trigger"])
    if len(prompts) != len(set(prompts)):
        errors.append("trigger prompts must be unique")
    if positives < 8 or negatives < 8:
        errors.append("trigger set must contain at least 8 positive and 8 negative cases")


def _validate_tree(errors: list[str]) -> None:
    """Reject missing release files, symlinks, generated junk, and private paths."""
    for relative in sorted(REQUIRED):
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")

    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT).as_posix()
        if path.is_symlink():
            errors.append(f"package must not contain symlink: {relative}")
        if path.name in JUNK_NAMES or path.suffix in JUNK_SUFFIXES:
            errors.append(f"generated or editor artifact found: {relative}")
        if not path.is_file() or path.suffix not in {".md", ".py", ".json", ".yaml", ".yml", ".txt"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeError as exc:
            errors.append(f"file is not valid UTF-8: {relative}: {exc}")
            continue
        if relative != "scripts/validate_package.py":
            for pattern in ABSOLUTE_PATH_PATTERNS:
                if pattern.search(text):
                    errors.append(f"environment-specific absolute path found: {relative}")
        if relative.startswith("evals/") and re.search(r"\bRobin\b", text, re.IGNORECASE):
            errors.append(f"personal name found in public eval: {relative}")
        if relative in {"SKILL.md", "agents/openai.yaml", "examples/INVOCATIONS.md", "scripts/init_project_notes.py"}:
            if re.search(r"\bproject-pilot\b", text, re.IGNORECASE):
                errors.append(f"legacy invocation name found in runtime surface: {relative}")


def _validate_markdown_links(errors: list[str]) -> None:
    """Ensure every relative Markdown link points to a packaged file."""
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for target in LOCAL_LINK_RE.findall(text):
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(ROOT.resolve()) or not resolved.exists():
                errors.append(f"broken local link in {path.relative_to(ROOT)}: {target}")


def _validate_skill(errors: list[str], warnings: list[str]) -> None:
    """Validate frontmatter, context pointers, and package-size guidance."""
    if not SKILL.is_file():
        return
    text = SKILL.read_text(encoding="utf-8")
    try:
        frontmatter = parse_frontmatter(text)
    except ValueError as exc:
        errors.append(str(exc))
        return
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if name != SKILL_NAME or not NAME_RE.fullmatch(name):
        errors.append(f"frontmatter name must be {SKILL_NAME!r}")
    if not description:
        errors.append("frontmatter description is required")
    if len(description) > 1024:
        errors.append(f"description exceeds 1024 characters: {len(description)}")
    lines = text.count("\n") + 1
    if lines > 500:
        warnings.append(f"SKILL.md has {lines} lines; keep it under 500")
    referenced = set(
        re.findall(r"(?:references|assets|scripts)/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", text)
    )
    for relative in sorted(referenced):
        if not (ROOT / relative).exists():
            errors.append(f"SKILL.md references missing path: {relative}")


def main() -> int:
    """Run every release check and print a compact error report."""
    errors: list[str] = []
    warnings: list[str] = []
    _validate_tree(errors)
    _validate_skill(errors, warnings)
    _validate_evals(errors)
    _validate_triggers(errors)
    _validate_markdown_links(errors)

    if errors:
        print("Validation failed:")
        for item in sorted(set(errors)):
            print(f"- ERROR: {item}")
    else:
        print("Validation passed.")
    for item in warnings:
        print(f"- WARNING: {item}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
