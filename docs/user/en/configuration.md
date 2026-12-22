# Installer settings and troubleshooting

English · [简体中文](../zh-CN/configuration.md) · [Documentation](../../README.md)

[Preview](#installation-preview) · [Options](#command-line-options) · [Paths](#installation-paths) · [Prompt location](#where-the-installer-writes-the-prompt) · [Troubleshooting](#troubleshooting)

## Installation preview

These options apply to the project installer in the `.tgz` file. If you use `npx skills add`, see [Install directly from GitHub](getting-started.md#install-directly-from-github) and [Updates and removal](getting-started.md#updates-and-removal).

[Set `pkg` to the path of your downloaded file](getting-started.md#use-the-project-installer). From your project root, preview which files would change if both clients shared one copy of the skill and the installer added the prompt.

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client both --mode symlink --trigger --dry-run
```

With `--dry-run`, the installer stops after the preview. npx may update its own cache. Remove `--dry-run` to review the plan and confirm the installation in an interactive terminal.

To install only for Codex in the current project and leave your instruction files unchanged, run the following command.

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client codex --no-trigger
```

## Command-line options

Put installer options after `shannon-thinking`. The default action is `install`. In an interactive terminal, the installer asks about any choices you left open. With `--dry-run` or the installer's `--yes`, it uses the defaults below for those choices.

| Option | Default | What it does |
| --- | --- | --- |
| `--scope` | `project` | Use the current directory (`project`) or your home directory (`global`) as the installation root. |
| `--client` | `both` | Install for `codex`, `claude`, or `both`. |
| `--mode` | `symlink` for both clients, `copy` for one | Share one copy using a symlink or keep separate copies. A single client supports only `copy`. |
| `--trigger`, `--no-trigger` | `--no-trigger` | Choose whether to append a prompt to the client's instruction file. |
| `--dry-run` | Off | Show a preview and exit. |
| `--yes` | Off | Skip interactive choices and apply changes without confirmation. Incompatible with `--dry-run`. |
| `-h`, `--help` | — | Show usage information for the local installer. |
| `-v`, `--version` | — | Print the version of the package you're running. |

The first `--yes` in `npx --yes` lets npx launch the program. Only a `--yes` after `shannon-thinking` lets the installer write files without asking.

[Updates and removal](getting-started.md#updates-and-removal) use the settings in the installation record. Specify the scope and whether to preview or confirm the changes. In a noninteractive environment, check the paths with `--dry-run` first, then replace it with the installer's `--yes`.

## Installation paths

| Client or file | Current project | Global default |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/shannon-thinking/` | `~/.agents/skills/shannon-thinking/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/shannon-thinking/` | `~/.claude/skills/shannon-thinking/` |
| Installation record | `.shannon-thinking/install.json` | `~/.shannon-thinking/install.json` |

**Shared copy.** The installer stores the files in the Codex directory and creates a relative symlink in the Claude Code directory. Both clients read the same files. When moving a project, keep the directory, symlink, installation record, and project instruction files together.

**Separate copies.** Each client gets its own files. During an update, the installer checks both copies and stops if either contains local edits.

## Where the installer writes the prompt

By default, the installer leaves your instructions alone. With `--trigger`, it appends [the prompt](../../../installer/trigger.md) to the files listed in the preview. If you used `npx skills add` or copied the skill manually, you can [add the prompt yourself](getting-started.md#add-a-prompt-to-agentsmd-or-claudemd-optional).

| Scope | How the installer selects the file |
| --- | --- |
| Codex in a project | Use `AGENTS.override.md` if it contains instructions. Otherwise use `AGENTS.md`. |
| Claude Code in a project | Check existing files and [loading settings](https://code.claude.com/docs/en/memory#agents-md) to choose `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md`. The installer may use `.claude/rules/shannon-thinking.md` to preserve the existing loading order. If both clients read the same instructions, it writes the prompt once. |
| Global | Codex follows the same file selection rules under `~/.codex/`. Claude Code uses `~/.claude/CLAUDE.md` by default. |

For global installations, `CODEX_HOME` changes the Codex instruction directory. The skill stays in `~/.agents/skills/`. `CLAUDE_CONFIG_DIR` changes both the global skill and instruction directories for Claude Code. The installer requires these paths to stay within your home directory. Check the preview before confirming.

Keep your own rules outside the `<!-- shannon-thinking:start -->` and `<!-- shannon-thinking:end -->` markers. The installer manages the markers and the prompt between them and tracks the line breaks it adds.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| The skill is missing in a new session | Check the project, client, and installation path. Make sure `SKILL.md` is directly inside `shannon-thinking/` and any symlink opens correctly. |
| The skill works when invoked directly, but the agent doesn't use it on its own | Check that the file your client actually reads contains the prompt. Save it and start a new session. |
| A folder, symlink, or prompt marker already exists | Back up the existing files and check how you installed them. If you have `.shannon-thinking/install.json`, use the project installer to update. Otherwise follow the steps for the [Skills CLI](getting-started.md#installed-with-the-skills-cli) or a [manual copy](getting-started.md#copied-manually). |
| A file, symlink, or prompt block has changed | Save your edits separately. Compare the files with the original package and installation record. Restore the parts managed by the installer and preview again. Keep personal rules outside the markers. |
| The record is missing or a path differs from the record | Check your working directory, `--scope`, and both clients' configuration directories. Restore the original paths before trying another preview. |
| Your system can't create symlinks | Check which files remain after the failed attempt, then retry with `--mode copy`. |
| `install.lock` already exists | Check for a running installer. If the last run was interrupted, back up the files and installation record. Compare the files, symlinks, and prompt with the original package and record. Resolve any partial changes before removing the stale `.shannon-thinking/install.lock` directory and previewing again. |
