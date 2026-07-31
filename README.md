# Agent Skills

Practical, installable Agent Skills for Git reporting and disciplined code implementation.

## Skills

| Skill | What it does | Use it when |
| --- | --- | --- |
| `git-weekly-report` | Scans local Git repositories and summarizes commits and meaningful uncommitted work into a Chinese or English report. | Writing weekly reports across multiple repositories or custom date ranges. |
| `structure-aware-coding` | Plans module boundaries, file placement, responsibilities, and dependency direction, then reassesses structure during coding. | Planning or implementing changes that may affect files, folders, modules, or dependencies. |
| `minimal-code-coding` | Prevents speculative abstractions, unnecessary wrappers, hypothetical fallbacks, duplicate logic, and redundant comments. | Implementing confirmed requirements with the smallest clear and complete change. |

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

The repository uses the portable Agent Skills layout: `SKILL.md` with optional scripts and `agents/openai.yaml` metadata. It works with Codex, Claude Code, and other clients supported by the Skills CLI.

## Keywords

Git weekly report, developer work summary, multi-repository Git analysis, structure-aware coding, minimal code, YAGNI, code organization, Git 周报, 开发周报, 代码结构, 目录组织, 最小实现, 避免过度设计.

## License

MIT
