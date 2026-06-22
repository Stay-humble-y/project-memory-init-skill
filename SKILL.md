---
name: project-memory-init
description: Initialize or refresh project memory documents for a new Codex project. Use when starting a new repository, research project, paper project, coding project, or when the user says they want project memory, AGENTS.md, PROJECT_STATE.md, DECISIONS.md, or EXPERIMENT_LOG.md.
---

# Project Memory Init

Use this skill to initialize a reusable project-memory system in the current repository so future Codex sessions can continue work without relying on a long chat history.

## When to use

Use this skill when the user says things like:

- "初始化项目记忆"
- "给这个项目生成 AGENTS.md"
- "新项目开工"
- "帮我生成 PROJECT_STATE.md"
- "以后新窗口继续这个项目"
- "科研项目/论文项目/开发项目需要长期上下文"
- "initialize project memory"
- "set up project handoff docs"

## Goal

Create or update the following files:

```text
AGENTS.md
docs/PROJECT_STATE.md
docs/DECISIONS.md
docs/EXPERIMENT_LOG.md
```

These files have different responsibilities:

- `AGENTS.md`: stable rules Codex should follow in this repository.
- `docs/PROJECT_STATE.md`: dynamic progress and current handoff state.
- `docs/DECISIONS.md`: long-term decisions and rejected alternatives.
- `docs/EXPERIMENT_LOG.md`: research, experiment, benchmark, model, data, or paper-related records.

## Workflow

1. Do not modify business code unless the user explicitly asks.
2. Inspect the repository before writing:
   - top-level directory structure
   - README files
   - package/config files
   - paper/research/data/experiment directories
   - tests
   - scripts
   - git status
   - recent git commits
3. If available, run the helper script:

   ```bash
   python scripts/init_project_memory.py
   ```

   If the script is not available in the working directory, use the copy packaged with this skill.
4. Create missing files.
5. If files already exist:
   - Do not erase useful existing content.
   - Update stale sections.
   - Add missing sections.
   - Preserve user-written project facts unless clearly contradicted by repository state.
6. Fill as much as possible from the actual repository.
7. Use explicit placeholders only when facts are not knowable from the repository.
8. Make the documents concise. Do not dump full chat logs into Markdown.
9. End by reporting:
   - files created or updated
   - what was inferred from the repository
   - what remains as TODO/placeholders
   - how to start the next Codex session

## Content rules

### AGENTS.md

Keep this file short and stable. Include:

- project goal
- important directories
- common commands
- working rules
- forbidden actions
- completion checklist
- instruction to read `docs/PROJECT_STATE.md` at the start of each task

Do not put transient task logs in `AGENTS.md`.

### docs/PROJECT_STATE.md

Use this for the current handoff state. Include:

- last updated date
- current branch, if available
- recent git status summary
- current goal
- completed work
- current state
- important files
- known issues
- failed attempts
- next steps
- recent validation results
- trust rule: code, git, tests, and experiment artifacts override this document if they conflict

### docs/DECISIONS.md

Use this for durable decisions. Include a decision-log template with:

- ID
- date
- status
- background
- decision
- rationale
- rejected alternatives
- consequences
- revisit conditions

If there are no decisions yet, say so and provide the template for the next decision.

### docs/EXPERIMENT_LOG.md

Use this when the project has experiments, papers, models, data, evaluation, or research workflows. Include:

- experiment ID
- date
- commit
- config
- output path
- hypothesis
- method
- result
- conclusion
- next experiment

If the project is not experimental, keep the file but mark it as "No experiment records yet."

## Quality checks

Before finishing:

1. Confirm that `AGENTS.md` is not too long.
2. Confirm that dynamic progress is in `PROJECT_STATE.md`, not `AGENTS.md`.
3. Confirm that major rationale is in `DECISIONS.md`.
4. Confirm that experiment facts are tied to commits, configs, outputs, or explicit TODOs.
5. Mention any uncertainty clearly.
6. Do not claim tests passed unless they were actually run.
7. Do not claim the project has data, results, or publications unless repository evidence supports it.

## Standard next-session prompt

After initialization, tell the user they can start future sessions with:

```text
继续当前项目。请先阅读 AGENTS.md 和 docs/PROJECT_STATE.md，检查 git status / git diff，然后继续：【本次任务】
```
