# Agent Skills

A growing collection of practical, installable Agent Skills.

## Available skills

### git-weekly-report

Scan local disks for Git repositories and turn recent commits and meaningful uncommitted work into a concise weekly report.

Highlights:

- Windows, macOS, and Linux support
- Automatic full-disk repository discovery
- Optional custom roots and date ranges
- Multiple repositories and repository-specific Git identities
- Chinese and English reports
- Noise filtering for caches, generated files, IDE metadata, and nested repositories
- Read-only Git inspection; no commits, pushes, or global Git configuration changes

## Install

Install one skill:

```bash
npx skills add https://github.com/wkm2333/skills --skill git-weekly-report
```

Install every skill in this repository:

```bash
npx skills add https://github.com/wkm2333/skills
```

After installation, start a new agent session so the skill list is refreshed.

## Usage

Chinese:

```text
使用 git-weekly-report 扫描本机 Git 仓库，生成本周中文周报。
```

English:

```text
Use git-weekly-report to scan my local Git repositories and write this week's report in English.
```

Custom period:

```text
使用 git-weekly-report 统计 2026-07-20 到 2026-07-27 的 Git 工作。
```

Custom roots:

```text
Use git-weekly-report for D:\Code and E:\Projects only.
```

## Compatibility

The repository uses the portable Agent Skills layout (`SKILL.md` plus optional scripts and metadata).

| Client | Installation | Notes |
| --- | --- | --- |
| Codex | `npx skills add ... -a codex` | `agents/openai.yaml` provides Codex UI metadata |
| Claude Code | `npx skills add ... -a claude-code` | Uses the same `SKILL.md` workflow |
| Other Skills CLI clients | `npx skills add ...` | Select the client when prompted |

The collector prefers native PowerShell on Windows and uses Python 3 on macOS or Linux.

## License

MIT
