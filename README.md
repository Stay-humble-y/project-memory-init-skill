# Project Memory Init Skill

[中文](#中文) | [English](#english)

## 中文

`project-memory-init` 是一个 Codex Skill，用于为软件开发、科研、论文和长期项目建立可复用的项目记忆。它通过仓库内的 Markdown 文档保存稳定规则、当前进度、重要决策和实验记录，帮助新的 Codex 会话快速接续工作。

### 主要功能

此 Skill 会检查当前仓库，并创建或更新：

- `AGENTS.md`：项目目标、目录结构、常用命令和长期工作规则。
- `docs/PROJECT_STATE.md`：当前目标、进展、问题、验证结果和下一步。
- `docs/DECISIONS.md`：重要决策、理由、替代方案和重新评估条件。
- `docs/EXPERIMENT_LOG.md`：实验、模型、数据分析、评测和论文输出记录。

默认情况下，辅助脚本只创建缺失文件，不会覆盖已有文件。只有显式使用 `--force` 时才会覆盖。

### 安装

#### Windows PowerShell

```powershell
git clone https://github.com/Stay-humble-y/project-memory-init-skill.git `
  "$env:USERPROFILE\.codex\skills\project-memory-init"
```

#### macOS / Linux

```bash
git clone https://github.com/Stay-humble-y/project-memory-init-skill.git \
  ~/.codex/skills/project-memory-init
```

安装后重启 Codex，并新建一个会话以加载 Skill。

### 使用

在目标项目的根目录打开 Codex，然后输入：

```text
$project-memory-init 初始化当前项目记忆
```

也可以使用自然语言：

```text
初始化项目记忆。请检查当前仓库，并生成或更新项目记忆文档。
```

项目取得重要进展后，可以要求 Codex 更新记忆：

```text
使用 project-memory-init 更新项目记忆，保留已有的有效内容。
```

以后开启新会话时，可以使用：

```text
继续当前项目。请先阅读 AGENTS.md 和 docs/PROJECT_STATE.md，检查 git status / git diff，然后继续：【本次任务】
```

### 辅助脚本

Skill 附带一个仅使用 Python 标准库的初始化脚本：

```bash
python scripts/init_project_memory.py
```

建议优先让 Codex 调用 Skill，因为 Codex 会先理解仓库并补充具体内容。直接运行脚本主要用于生成基础框架和待填写内容。

请只在目标项目根目录中运行脚本。谨慎使用 `--force`，它会覆盖现有的项目记忆文件。

### 目录结构

```text
project-memory-init/
├── README.md
├── SKILL.md
├── references/
│   └── USAGE.md
└── scripts/
    └── init_project_memory.py
```

## English

`project-memory-init` is a Codex Skill for creating reusable project memory in software, research, paper, and other long-running projects. It stores stable instructions, current progress, durable decisions, and experiment records in repository Markdown files so a new Codex session can resume work quickly.

### Features

The Skill inspects the current repository and creates or updates:

- `AGENTS.md`: project goals, repository map, common commands, and stable working rules.
- `docs/PROJECT_STATE.md`: current goals, progress, issues, validation results, and next steps.
- `docs/DECISIONS.md`: durable decisions, rationale, alternatives, and revisit conditions.
- `docs/EXPERIMENT_LOG.md`: experiments, models, data analysis, evaluations, and paper-output records.

By default, the helper script creates only missing files and preserves existing files. Files are overwritten only when `--force` is explicitly supplied.

### Installation

#### Windows PowerShell

```powershell
git clone https://github.com/Stay-humble-y/project-memory-init-skill.git `
  "$env:USERPROFILE\.codex\skills\project-memory-init"
```

#### macOS / Linux

```bash
git clone https://github.com/Stay-humble-y/project-memory-init-skill.git \
  ~/.codex/skills/project-memory-init
```

Restart Codex after installation and open a new session so the Skill can be loaded.

### Usage

Open Codex in the root directory of the target project and enter:

```text
$project-memory-init Initialize project memory for the current repository.
```

You can also use a natural-language request:

```text
Initialize project memory. Inspect this repository and create or update the project-memory documents.
```

After meaningful progress, ask Codex to refresh the memory while preserving useful existing content:

```text
Use project-memory-init to update the project memory and preserve valid existing content.
```

To resume the project in a future session, use:

```text
Continue the current project. First read AGENTS.md and docs/PROJECT_STATE.md, check git status / git diff, and then continue with: [task].
```

### Helper script

The Skill includes an initialization script that uses only the Python standard library:

```bash
python scripts/init_project_memory.py
```

Invoking the Skill through Codex is recommended because Codex can inspect the repository and replace placeholders with project-specific information. Running the script directly mainly creates the initial document structure.

Run the script only from the target project's root directory. Use `--force` carefully because it overwrites existing project-memory files.

### Repository layout

```text
project-memory-init/
├── README.md
├── SKILL.md
├── references/
│   └── USAGE.md
└── scripts/
    └── init_project_memory.py
```
