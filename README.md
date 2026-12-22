# Shannon Thinking

English · [简体中文](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)

Shannon Thinking is an Agent Skill for **Codex** and **Claude Code**. Use it when a problem is unfamiliar, constraints conflict, or the same fix keeps failing.

The skill helps the agent isolate a small example, try a different approach, and check the result against the original requirements. It draws on six methods from Claude Shannon’s 1952 talk [Creative Thinking](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) — simplification, restatement, generalization, decomposition, inversion, and analogy.

## Installation

Sign in with a GitHub account that has access to this private repository. Download one of the following files from [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest).

| Asset | Use it for |
| --- | --- |
| `.tgz` | Interactive installation with `npx`, updates, and removal. Requires Node.js 22.20.0 or later and npm. |
| `.zip` | Manual installation. Extract `shannon-thinking/` into `.agents/skills/` for Codex or `.claude/skills/` for Claude Code in your project. |

### Install with npx

Save the `.tgz` file in your Downloads folder. On macOS or Linux, run this command **from the root of the project** where you want to use the skill.

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.1.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

The installer prompts are in Chinese. Press Enter to accept a default, or enter the number of your choice.

1. **Scope** — `1` installs in the current project, `2` installs for your user account.
2. **Client** — `1` selects both clients, `2` selects Codex, `3` selects Claude Code.
3. **Storage** — For both clients, `1` shares a single copy through a symlink, `2` keeps separate copies.
4. **Trigger** — `1` skips this step. Choose `2` to add a short instruction that reminds the agent to use the skill for unfamiliar tasks or when progress stalls.

Review the file paths and enter `y` to install.

## Usage

Start a new session in your project. Here is a debugging task you can try in either client.

**Codex**

```text
$shannon-thinking Our daily report drops orders. The deduplication key
joins customer ID and order ID with a colon. Both IDs can contain colons.
Reproduce and fix the bug. Verify that we keep the first copy of each
order and preserve the input order.
```

**Claude Code**

```text
/shannon-thinking Our daily report drops orders. The deduplication key
joins customer ID and order ID with a colon. Both IDs can contain colons.
Reproduce and fix the bug. Verify that we keep the first copy of each
order and preserve the input order.
```

For a minimal test, use `("c:a", "b")`, `("c", "a:b")`, and a repeat of the first record. Both distinct orders produce the key `c:a:b`. A correct fix keeps the first two records in order and drops the repeat.

## User guides

The detailed guides are available in Simplified Chinese.

- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [The six methods and example tasks](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [Configuration and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
