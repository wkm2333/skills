# Agent Skills

A growing collection of practical, installable Agent Skills.

Keywords: Git weekly report, developer work summary, engineering activity report, multi-repository Git analysis, structure-aware coding, code organization, project structure, feature-first architecture, Chinese weekly report, Git 周报, 开发周报, 工作总结, 代码结构, 目录组织.

## Available skills

### git-weekly-report

Scan local disks for Git repositories and turn recent commits and meaningful uncommitted work into a concise weekly report.

适合需要根据多个本地 Git 仓库自动整理中文开发周报、工作总结或指定时间段研发记录的开发者。

Highlights:

- Windows, macOS, and Linux support
- Automatic full-disk repository discovery
- Optional custom roots and date ranges
- Multiple repositories and repository-specific Git identities
- Chinese and English reports
- Noise filtering for caches, generated files, IDE metadata, and nested repositories
- Read-only Git inspection; no commits, pushes, or global Git configuration changes

### structure-aware-coding

Analyze codebase structure before substantial implementation and continuously reassess it while making changes.

适合希望在大批量编码前先确定模块、目录和文件职责，并在每次小改动时动态判断是否需要整理局部结构的开发者。

Highlights:

- Plans the touched structure before large batches of business code
- Performs a lightweight structure check even for small changes
- Organizes by feature or domain when that improves cohesion
- Prevents crowded flat directories without creating excessive nesting
- Preserves framework and project conventions when they remain clear
- Keeps structural changes local and avoids unrelated refactors
- Does not activate for code review, Git-only work, or plan analysis without implementation

## Install

Install one skill:

```bash
npx skills add https://github.com/wkm2333/skills --skill git-weekly-report
npx skills add https://github.com/wkm2333/skills --skill structure-aware-coding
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

Structure-aware implementation:

```text
Use structure-aware-coding to implement this feature. Decide the touched module structure before coding and keep reassessing it as files are added.
```

```text
使用 structure-aware-coding 完成这个小改动，同时检查当前目录是否已经需要按功能整理。
```

## Example output

```markdown
## 本周工作

### 船舶动态报告

- 完成日报生成流程，支持按指定日期汇总船舶动态和异常信息。
- 优化历史数据查询，减少重复请求并完善无数据场景提示。
- 修复鉴权失效后的错误处理，避免将权限问题误判为业务异常。

### 管理后台

- 完成工具配置页面的交互调整，并补充关键字段校验。

## 进行中

- 报告生成服务存在未提交修改，仍需结合真实业务数据验证。
```

Reports are summarized from Git evidence instead of merely listing commits, file names, or lines changed. Uncommitted work is shown separately so unfinished changes are not presented as completed work.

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
