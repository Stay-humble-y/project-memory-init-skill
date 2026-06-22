# Usage

Install as a personal Codex skill by copying this folder to:

```text
$HOME/.agents/skills/project-memory-init
```

Then in a new project, invoke it in Codex with:

```text
$project-memory-init 初始化当前项目记忆
```

You can also say:

```text
初始化项目记忆
```

Codex may select the skill automatically if the description matches.

The helper script can be copied into a project and run with:

```bash
python scripts/init_project_memory.py
```

Use `--force` only if you intentionally want to overwrite existing Markdown files.
