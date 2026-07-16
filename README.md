# Beyond the Map

**Find the unknowns. Keep the judgment. Prove the outcome.**

[![CI](https://github.com/Sm1te/beyond-the-map/actions/workflows/ci.yml/badge.svg)](https://github.com/Sm1te/beyond-the-map/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Sm1te/beyond-the-map)](https://github.com/Sm1te/beyond-the-map/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Beyond the Map is an end-to-end Agent Skill for consequential projects. It helps a human and an agent move from fuzzy intent through unknown discovery, design, decisions, planning, execution, verification, handoff, and retrospective—without handing the user's judgment to the agent.

[简体中文](README.zh-CN.md)

## Why it exists

A prompt, plan, or specification is only a map. Real work happens in the territory: code, users, constraints, history, data, operations, and failure modes. The gap between the two contains the unknowns that cause late rework and plausible-but-wrong results.

Beyond the Map keeps that gap visible throughout the project:

```text
DISCOVER → DESIGN → PLAN → EXECUTE → VERIFY → PRESENT → INTERNALIZE → RETRO
    ↑          ↑        ↑          │
    └──────────┴────────┴──────────┘
             loop back when evidence changes the map
```

## What makes it different

- **Unknowns before answers** — separate the user's current map from territory evidence and prioritize the gaps that could change the project.
- **Human-owned judgment** — distinguish reversible local choices from consequential decisions that belong to the user.
- **Adaptive ceremony** — use Light, Standard, or Deep mode instead of forcing every project through the full process.
- **Evidence-based completion** — connect acceptance criteria to actual evidence, limitations, and rollback readiness.
- **Durable understanding** — maintain resumable project artifacts, a fresh-reader handoff, and comprehension checks when the work carries meaningful judgment.

## Quick start

Install globally with the open Agent Skills CLI:

```bash
npx skills add Sm1te/beyond-the-map -g
```

Omit `-g` to install it only for the current project. The installer detects supported agents such as Codex and Claude Code.

Then invoke it explicitly:

```text
Use beyond-the-map. I have a rough project idea. Start by finding the unknowns and stop before implementation.
```

## When to use it

Use Beyond the Map when a project spans several phases, carries consequential decisions, or has enough uncertainty that a plausible plan could still be wrong. Use a narrower skill for factual questions, one isolated phase, simple edits, or bounded fixes with clear acceptance criteria.

## Choose the operating mode

### Complexity

- **Light** — a bounded, reversible task with clear evidence.
- **Standard** — several decisions or dependencies with meaningful uncertainty.
- **Deep** — high uncertainty, long horizon, broad impact, irreversible choices, or ambiguous success.

### Control

- **Guided** — the user confirms design and plan gates.
- **Delegated** — the agent applies recorded recommendations to non-reserved decisions inside the authorized scope.
- **Advisory** — analysis and planning only.

Delegated control never grants permission to push, merge, publish, deploy, send messages, purchase, delete data, or change access. External actions still require explicit user authority.

## Persistent project artifacts

Initialize English or Simplified Chinese notes:

```bash
python3 scripts/init_project_notes.py --mode standard --lang en --output project-notes
python3 scripts/init_project_notes.py --mode standard --lang zh-CN --output project-notes
```

Standard mode maintains:

```text
project-notes/
├── project-state.md
├── unknowns.md
├── design.md
├── plan.md
├── implementation-notes.md
└── final-explainer.md
```

Deep mode also adds `quiz.md` and `retrospective.md`. Existing files are preserved by default. `--resume` adds missing files; `--force` backs up existing artifacts before replacing them; `--dry-run` previews changes.

## Language support

- English templates: `assets/en/`
- Simplified Chinese templates: `assets/zh-CN/`
- Stable filenames, IDs, modes, and phase tokens remain language-neutral.

The skill responds in the user's language. Chinese output uses native terms such as 项目推进图、目标状态、待厘清问题、当前可推进项, and 认领情况 rather than repeating English labels.

## Compatibility

Beyond the Map follows the standard `SKILL.md` package layout and is designed for Agent Skills-compatible hosts, including Codex and Claude Code. The initializer uses Python 3.11+ and the standard library only. CI verifies Linux with Python 3.11–3.13; the current maintainer workflow is also verified on macOS. Windows is not yet claimed as a tested platform.

The skill has no telemetry, hosted service, or runtime network dependency.

## Evaluation and development

```bash
python3 scripts/validate_package.py
python3 scripts/test_init_project_notes.py
```

To test a local checkout with the installer:

```bash
npx skills add . --list
```

`evals/trigger_queries.json` covers invocation boundaries. `evals/evals.json` covers behavior across discovery, design, planning, execution, verification, safety, language, and simple-task restraint.

## Origins and license

The project was inspired by Thariq Shihipar's [A Field Guide to Fable: Finding Your Unknowns](https://x.com/trq212/status/2073100352921215386) and influenced by open-source skills from [Matt Pocock](https://github.com/mattpocock/skills) and [Superpowers](https://github.com/obra/superpowers). See [CREDITS.md](CREDITS.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the exact boundaries and notices.

Beyond the Map is released under the [MIT License](LICENSE).
