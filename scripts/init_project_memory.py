#!/usr/bin/env python3
"""
Initialize project-memory Markdown files for Codex workflows.

This script is intentionally conservative:
- It creates missing files.
- It does not overwrite existing files unless --force is passed.
- It uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import subprocess
from pathlib import Path
from typing import Iterable


ROOT = Path.cwd()


def run(cmd: list[str]) -> str:
    try:
        out = subprocess.check_output(
            cmd,
            cwd=ROOT,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=8,
        )
        return out.strip()
    except Exception as exc:
        return f"Unavailable: {' '.join(cmd)} ({exc})"


def exists_any(names: Iterable[str]) -> list[str]:
    return [name for name in names if (ROOT / name).exists()]


def top_level_items(limit: int = 80) -> list[str]:
    ignored = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache"}
    items = []
    for p in sorted(ROOT.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower())):
        if p.name in ignored:
            continue
        marker = "/" if p.is_dir() else ""
        items.append(f"{p.name}{marker}")
        if len(items) >= limit:
            items.append("...")
            break
    return items


def read_package_scripts() -> list[str]:
    pkg = ROOT / "package.json"
    if not pkg.exists():
        return []
    try:
        data = json.loads(pkg.read_text(encoding="utf-8"))
        scripts = data.get("scripts", {})
        if isinstance(scripts, dict):
            return [f"npm run {name}" for name in sorted(scripts)]
    except Exception:
        return []
    return []


def infer_commands() -> list[str]:
    commands: list[str] = []
    commands.extend(read_package_scripts())

    if (ROOT / "Makefile").exists():
        commands.append("make <target>")

    if (ROOT / "pyproject.toml").exists() or (ROOT / "requirements.txt").exists():
        if (ROOT / "tests").exists():
            commands.append("pytest")
        commands.append("python -m pip install -r requirements.txt  # if requirements.txt exists")

    if (ROOT / "paper").exists() or list(ROOT.glob("*.tex")):
        commands.append("latexmk -pdf <main.tex>  # if LaTeX project")

    # Deduplicate while preserving order.
    seen = set()
    result = []
    for cmd in commands:
        if cmd not in seen:
            seen.add(cmd)
            result.append(cmd)
    return result


def infer_project_type() -> str:
    signals = []
    if exists_any(["pyproject.toml", "requirements.txt", "setup.py", "environment.yml"]):
        signals.append("Python")
    if exists_any(["package.json", "pnpm-lock.yaml", "yarn.lock"]):
        signals.append("Node/JavaScript")
    if exists_any(["paper", "manuscript", "tex", "references.bib"]) or list(ROOT.glob("*.tex")):
        signals.append("paper/manuscript")
    if exists_any(["data", "datasets", "notebooks", "experiments", "outputs", "results", "configs"]):
        signals.append("research/experiment")
    if exists_any(["src", "tests"]):
        signals.append("software development")
    return ", ".join(signals) if signals else "unknown project type"


def project_goal_placeholder() -> str:
    readmes = list(ROOT.glob("README*"))
    if readmes:
        return f"TODO: summarize project goal from `{readmes[0].name}` and repository contents."
    return "TODO: fill in the project goal."


def write_file(path: Path, content: str, force: bool = False) -> str:
    if path.exists() and not force:
        return f"kept existing: {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return f"wrote: {path}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    args = parser.parse_args()

    today = _dt.date.today().isoformat()
    branch = run(["git", "branch", "--show-current"])
    status = run(["git", "status", "--short"])
    log = run(["git", "log", "--oneline", "-5"])
    items = top_level_items()
    commands = infer_commands()
    project_type = infer_project_type()
    key_files = exists_any([
        "README.md",
        "README",
        "pyproject.toml",
        "requirements.txt",
        "package.json",
        "Makefile",
        "environment.yml",
        "Dockerfile",
        "docker-compose.yml",
    ])

    commands_md = "\n".join(f"- `{cmd}`" for cmd in commands) or "- TODO: identify install, test, build, paper compile, or experiment commands."
    items_md = "\n".join(f"- `{x}`" for x in items) or "- TODO: repository appears empty."
    key_files_md = "\n".join(f"- `{x}`" for x in key_files) or "- TODO: identify important files."
    status_block = status if status else "Clean or unavailable."
    log_block = log if log else "Unavailable or no commits."

    agents = f"""
# Project Instructions

## Project overview

- Project type inferred: {project_type}
- Project goal: {project_goal_placeholder()}

## Repository map

{items_md}

## Common commands

{commands_md}

## Working rules

- At the start of each task, read `docs/PROJECT_STATE.md`.
- Check `git status` and relevant diffs before making changes.
- Prefer repository facts, tests, build outputs, and experiment artifacts over chat memory.
- Keep changes focused and reviewable.
- Update `docs/PROJECT_STATE.md` after meaningful progress.
- Record durable technical or research decisions in `docs/DECISIONS.md`.
- Record experiments, benchmarks, model runs, analysis runs, and paper-output generation in `docs/EXPERIMENT_LOG.md`.

## Forbidden actions

- Do not modify raw data unless explicitly requested.
- Do not delete tests or validation logic just to make checks pass.
- Do not claim a test, build, experiment, or paper compilation succeeded unless it was actually run.
- Do not dump full chat logs into project documentation.

## Completion checklist

- Relevant code, manuscript, or project files are updated.
- Minimal relevant verification was run, or the reason for not running it is documented.
- `docs/PROJECT_STATE.md` reflects the latest state.
- New durable decisions are recorded in `docs/DECISIONS.md`.
- New experiments or results are recorded in `docs/EXPERIMENT_LOG.md` when applicable.
"""

    state = f"""
# Project State

Last updated: {today}
Current branch: {branch or "Unavailable"}
Project type inferred: {project_type}

## 1. Current goal

{project_goal_placeholder()}

## 2. Repository snapshot

Top-level items:

{items_md}

Key files detected:

{key_files_md}

## 3. Current git state

```text
{status_block}
```

Recent commits:

```text
{log_block}
```

## 4. Completed work

- TODO: fill in completed work after inspecting the repository and recent changes.

## 5. Current state

- Working area:
  - TODO
- Important files:
  - TODO
- Currently runnable:
  - TODO
- Currently not runnable / uncertain:
  - TODO

## 6. Known issues / blockers

- TODO: record known issues and blockers.

## 7. Failed attempts

- TODO: record approaches that were tried and should not be repeated.

## 8. Next steps

1. TODO: define the next concrete action.
2. TODO: define the validation command.
3. TODO: update this document after completing the task.

## 9. Recent validation results

Detected possible commands:

{commands_md}

Actual validation run:

- TODO: no validation recorded yet.

## 10. Trust rule

If this document conflicts with code, Git history, test results, build outputs, experiment artifacts, or generated paper outputs, treat those sources as authoritative and update this document.
"""

    decisions = f"""
# Decision Log

Last updated: {today}

This file records durable project decisions and the reasoning behind them.

## Current decisions

- No durable decisions recorded yet.

## Template

### D-001: TODO decision title

Date: YYYY-MM-DD
Status: Proposed | Accepted | Rejected | Superseded

#### Background

TODO

#### Decision

TODO

#### Rationale

- TODO

#### Rejected alternatives

- Alternative A: TODO
- Alternative B: TODO

#### Consequences

- Positive:
  - TODO
- Negative / tradeoffs:
  - TODO

#### Revisit conditions

- TODO
"""

    experiment = f"""
# Experiment Log

Last updated: {today}

Project type inferred: {project_type}

If this is a research, paper, benchmark, model, data-analysis, or evaluation project, record experiments here. If not, keep this file as a placeholder.

## Current experiment records

- No experiment records yet.

## Template

### EXP-001: TODO experiment title

Date: YYYY-MM-DD
Commit: TODO
Config: TODO
Output path: TODO

#### Hypothesis

TODO

#### Method

TODO

#### Variables

- TODO

#### Result

TODO

#### Conclusion

TODO

#### Next experiment

TODO
"""

    results = [
        write_file(ROOT / "AGENTS.md", agents, force=args.force),
        write_file(ROOT / "docs" / "PROJECT_STATE.md", state, force=args.force),
        write_file(ROOT / "docs" / "DECISIONS.md", decisions, force=args.force),
        write_file(ROOT / "docs" / "EXPERIMENT_LOG.md", experiment, force=args.force),
    ]

    print("\n".join(results))
    print("\nNext-session prompt:")
    print("继续当前项目。请先阅读 AGENTS.md 和 docs/PROJECT_STATE.md，检查 git status / git diff，然后继续：【本次任务】")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
