# Installation, updates, and removal

English · [简体中文](../zh-CN/getting-started.md) · [Documentation](../../README.md)

[Installation and setup](#installation-and-setup) · [First use](#first-use) · [Updates and removal](#updates-and-removal) · [Packages](#packages)

## Installation and setup

You can install Shannon Thinking with npx or copy the skill folder manually. Both methods work with Codex and Claude Code. Choose a project installation to use the skill in one project or a global installation to use it across your projects. Either way, you can [add a prompt](#add-a-prompt-to-agentsmd-or-claudemd-optional) to tell your agent when to use the skill.

### 1. Install with npx

You'll need Node.js 22.20.0 or later, npm, and npx. Choose one of the two options below.

#### Install directly from GitHub

With Git installed, open an interactive terminal in your project root and run the following command. You can install without signing in to GitHub.

```sh
npx skills add ACienZ/ShannonCreativeThinkingSkills
```

The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) reads `skills/shannon-thinking/` from the `main` branch. Choose your clients, installation scope, and storage method, then review the paths before confirming. You can also append flags to the command.

| Where to install | Flags to append |
| --- | --- |
| Codex in this project | `-a codex` |
| Claude Code in this project | `-a claude-code` |
| Both clients in this project | `-a codex claude-code` |
| Both clients across all your projects | `-g -a codex claude-code` |

In a script or a noninteractive terminal, specify the clients and add `-y`. This example installs the skill for both clients in the current project and skips confirmation in both npx and the Skills CLI.

```sh
npx --yes skills add ACienZ/ShannonCreativeThinkingSkills -a codex claude-code -y
```

For project installations, the CLI records the source and commit in `skills-lock.json`. It leaves `AGENTS.md` and `CLAUDE.md` unchanged.

#### Use the project installer

Use the installer to choose a specific release or have it add the prompt for you. If you already ran `npx skills add`, you can [paste the prompt yourself](#add-a-prompt-to-agentsmd-or-claudemd-optional).

1. Under **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest), download `shannon-thinking-<version>.tgz` to your Downloads folder. Leave the file compressed.
2. Open a terminal in your project root. The following example uses macOS or Linux.
3. Run both lines. If you saved the file elsewhere, change the path in the first line.

<!-- x-release-please-start-version -->
```sh
pkg="$HOME/Downloads/shannon-thinking-0.2.0.tgz"
npx --yes --package="$pkg" shannon-thinking
```
<!-- x-release-please-end -->

[`npx --yes`](https://docs.npmjs.com/cli/v11/commands/npx/) lets npx start the installer. The installer asks its own questions in Chinese and shows you a preview before writing files. Press Enter to accept a default or type the number of your choice.

| Question on screen | Default | Other choices |
| --- | --- | --- |
| 安装范围 (scope) | `1` Current directory | `2` All your projects |
| 客户端 (client) | `1` Both | `2` Codex only or `3` Claude Code only |
| 保存方式 (storage) | `1` Share one copy via a symlink | `2` Keep separate copies. Choose this if your system doesn't support symlinks. With one client, the installer always copies the files. |
| 要添加短触发指令吗？ (add the prompt) | `1` Skip | `2` Append the prompt to the files listed in the preview, preserving their contents. |

Check the scope, skill paths, and instruction files in the preview. At the final confirmation, type `y` to install or press Enter to cancel. Enter `q` at any prompt to quit.

Keep the installation record at `.shannon-thinking/install.json` in your project root or home directory. The installer uses it for updates and removal. See [Installer settings](configuration.md) for all options and paths.

### 2. Install manually

1. Under **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest), download and extract `shannon-thinking-<version>.zip`. You can also use the [skill folder](../../../skills/shannon-thinking/) in a local checkout.
2. Find the destination for your client and scope below. Create the directory if needed.
3. Copy the entire `shannon-thinking/` folder into that directory. If a folder with that name already exists, back up any changes first.

| Client | Current project | All your projects |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

For example, a project installation for Codex should look like this.

```text
.agents/skills/shannon-thinking/
├── SKILL.md
└── references/
    ├── methods.md
    ├── cases.md
    └── claude-shannon-creative-thinking-1952.pdf
```

### Add a prompt to AGENTS.md or CLAUDE.md (optional)

This prompt asks your agent to use Shannon Thinking when a task is unfamiliar, constraints compete, or repeated attempts fail. If the installer already added it, go to [First use](#first-use).

Choose the file for your client and scope. Project paths start at the project root. If you use `AGENTS.override.md`, `.claude/CLAUDE.md`, or a custom configuration directory, [check which file your client reads](configuration.md#where-the-installer-writes-the-prompt) first.

| Client | Current project | All your projects |
| --- | --- | --- |
| Codex | `AGENTS.md` | `~/.codex/AGENTS.md` |
| Claude Code | `CLAUDE.md` | `~/.claude/CLAUDE.md` |

Append the following paragraph to the file, creating it if needed. Save it and start a new session.

```text
Read and apply `shannon-thinking` for unfamiliar tools or domains,
open-ended research or design, tradeoffs across multiple constraints,
or alternative approaches. Reconsider it when attempts repeat, stall
or grow unwieldy. Skip routine tasks with a reliable path.
```

## First use

In a new session in your project, enter the command for your client followed by a question.

| Client | Example |
| --- | --- |
| Codex | `$shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. What approaches could I try?` |
| Claude Code | `/shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. What approaches could I try?` |

Look for `shannon-thinking` in your client's skill list or invocation history. If it's missing, see [Troubleshooting](configuration.md#troubleshooting). The [user guide](overview.md) shows how to follow up on the agent's suggestions.

## Updates and removal

Follow the instructions for your original installation method. If you added the prompt manually, remove just that paragraph when you uninstall the skill.

### Installed with the Skills CLI

If you used `npx skills add`, run the appropriate command from the original project root. For a global installation, use the right column.

| Action | Current project | All your projects |
| --- | --- | --- |
| Update | `npx skills update shannon-thinking -p` | `npx skills update shannon-thinking -g` |
| Remove | `npx skills remove shannon-thinking` | `npx skills remove shannon-thinking -g` |

### Installed with the project installer

Return to the original project directory. For a global installation, replace `project` with `global`. In a new terminal, [set `pkg` again](#use-the-project-installer).

#### Update to a new version

Download the new `.tgz` file and set `pkg` to its path. Preview the update, then run it.

```sh
npx --yes --package="$pkg" shannon-thinking update --scope project --dry-run
npx --yes --package="$pkg" shannon-thinking update --scope project
```

Updates keep the same clients, storage method, and prompt setting. To change those options, uninstall the existing copy and reinstall with the new settings.

#### Uninstall

```sh
npx --yes --package="$pkg" shannon-thinking uninstall --scope project --dry-run
npx --yes --package="$pkg" shannon-thinking uninstall --scope project
```

Check the listed paths before confirming removal. The installer removes the skill files, symlinks, and prompt block it recorded. It preserves your instructions outside that block. If it detects changes, follow the [troubleshooting steps](configuration.md#troubleshooting) to keep your edits.

### Copied manually

- **Update.** Back up your changes, extract the new ZIP, and replace the old `shannon-thinking/` folder with the new one.
- **Remove.** Delete only the `shannon-thinking/` folder you copied into the [installation directory](#2-install-manually).

## Packages

### Release assets and checksums

Open **Assets** on the [latest release](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest). You can download these files without signing in to GitHub.

| File | Purpose |
| --- | --- |
| `shannon-thinking-<version>.tgz` | Run the installer with npx to preview changes, add the prompt, update, or uninstall. |
| `shannon-thinking-<version>.zip` | Copy the standalone skill manually. No Node.js installation is required. |
| `SHA256SUMS` | Verify both packages from the same release. This step is optional. |

GitHub also lists **Source code** archives of the entire repository.

<details>
<summary>Verify the downloaded packages</summary>

Put both packages and `SHA256SUMS` from the same release in one directory. Run this command there. Both lines should end in `OK`.

```sh
shasum -a 256 -c SHA256SUMS
```

</details>

### Build a package from source

From the repository root, use [npm pack](https://docs.npmjs.com/cli/v11/commands/npm-pack/) to create the `.tgz` file. Make sure the destination directory exists first.

```sh
npm pack --ignore-scripts --pack-destination "$HOME/Downloads"
```

Note the generated filename, switch to the target project's root directory, and follow the [project installer instructions](#use-the-project-installer).
