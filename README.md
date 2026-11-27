# Agent Skills

Practical, installable Agent Skills for Git reporting, technical planning, and code implementation.

## Skills

| Skill | What it does | Use it when |
| --- | --- | --- |
| `git-weekly-report` | Scans local Git repositories and summarizes commits and meaningful uncommitted work into a Chinese or English report. | Writing weekly reports across multiple repositories or custom date ranges. |
| `structure-aware-coding` | Plans module boundaries, file placement, responsibilities, and dependency direction, then reassesses structure during coding. | Planning or implementing changes that may affect files, folders, modules, or dependencies. |
| `minimal-code-coding` | Prevents speculative abstractions, unnecessary wrappers, hypothetical fallbacks, duplicate logic, and redundant comments. | Implementing confirmed requirements with the smallest clear and complete change. |
| [`technical-lead`](skills/technical-lead/SKILL.md) | Investigates project requirements, designs implementation and acceptance checks, writes a development handoff, and independently reviews the result. | Planning or reviewing a change while implementation happens in a separate agent session. |

## Install

Install one skill:

```bash
npx skills add https://github.com/wkm2333/skills --skill git-weekly-report
npx skills add https://github.com/wkm2333/skills --skill structure-aware-coding
npx skills add https://github.com/wkm2333/skills --skill minimal-code-coding
```

Install all skills:

```bash
npx skills add https://github.com/wkm2333/skills
```

Start a new agent session after installation so the skill list refreshes.

## Use `technical-lead`

### Codex

Install for your user account:

```bash
npx skills add https://github.com/wkm2333/skills --skill technical-lead --agent codex --global
```

Start a new Codex chat and enter `$technical-lead 帮我分析这个需求和现有实现。`. The bundled `agents/openai.yaml` configures Codex to load the skill only when you explicitly invoke it.

### Gemini web app

1. Download [`SKILL.md`](https://raw.githubusercontent.com/wkm2333/skills/main/skills/technical-lead/SKILL.md).
2. In Gemini, open **Customize → Skills → Create → Upload**, select `SKILL.md`, and save.
3. In a chat, type `@` (or `/` if your interface uses that shortcut), select `technical-lead`, and add your task. Provide the relevant code or documents for project-specific reviews.

Gemini uses its own activation settings. To prevent automatic use in the web app, deactivate the skill from its Skills page. Gemini may prompt you to reactivate it when you ask to use it. [Import a skill](https://support.google.com/gemini/answer/18977944?hl=en) · [Manage skill activation](https://support.google.com/gemini/answer/17094296?hl=en)

### Gemini CLI and Antigravity CLI

Personal Google accounts use [Antigravity CLI](https://github.com/google-gemini/gemini-cli/discussions/28017). Install the skill globally and invoke `/technical-lead` in Antigravity CLI:

```bash
npx skills add https://github.com/wkm2333/skills --skill technical-lead --agent antigravity-cli --global
```

If you use Gemini CLI with Gemini Code Assist for enterprise or API key authentication, install from the repository subdirectory:

```bash
gemini skills install https://github.com/wkm2333/skills.git --path skills/technical-lead --scope user
```

In Gemini CLI, run `/skills list` to check discovery, then ask it to use `technical-lead` for your task. Gemini CLI also discovers a copy already installed under `~/.agents/skills/`. [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) · [Antigravity skills](https://antigravity.google/docs/skills)

## Examples

```text
使用 git-weekly-report 扫描本机 Git 仓库，生成本周中文周报。
```

```text
使用 structure-aware-coding 规划并实现这个功能，编码过程中持续检查模块和文件归属。
```

```text
使用 minimal-code-coding 完成这个需求，只实现已确认行为，并在结束前检查多余代码。
```

## Compatibility

The repository uses the portable Agent Skills layout: `SKILL.md` with optional scripts and `agents/openai.yaml` metadata. It works with Codex, Claude Code, and other clients supported by the Skills CLI. The `technical-lead` instructions also work in Gemini as described above.

## Keywords

Git weekly report, developer work summary, multi-repository Git analysis, structure-aware coding, minimal code, YAGNI, code organization, Git 周报, 开发周报, 代码结构, 目录组织, 最小实现, 避免过度设计.

## License

MIT
