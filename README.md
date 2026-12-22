# Shannon Thinking

English · [简体中文](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)

Shannon Thinking helps you work through a difficult problem with **Codex** or **Claude Code**. Describe where you're stuck. The agent can draw on a related problem from another field, explain why its solution fits, and help you decide what to try.

For example, five workshops keep clashing. Would renting another room help? [Treat the schedule like a map-coloring problem](#scheduling-five-workshops) and you can see which change would actually resolve the conflict.

The skill draws on six methods from Claude Shannon’s 1952 talk [Creative Thinking](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) — simplification, restatement, generalization, decomposition, inversion, and analogy.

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

Start a new session in your project. To request the skill directly, begin your message with `$shannon-thinking` in Codex or `/shannon-thinking` in Claude Code. If you added the optional instruction, you can describe the problem in your own words and let the agent choose.

### Scheduling five workshops

```text
$shannon-thinking We have three rooms and two time slots for five workshops.
Each workshop takes one room for a full slot. The pairs AB, BC, CD, DE and EA
each share a speaker. Would renting another room help?
Show me how to check the schedule and what we could change.
```

**Keep the room budget.** The constraint is speaker availability. Think of coloring a map. Workshops are regions, shared speakers make two regions neighbors, and colors stand for time slots.

Start A in slot 1. Then B needs slot 2, C needs 1, D needs 2, and E needs 1. That puts A and E in the same slot with the same speaker. Swapping the names of the two slots leaves the conflict in place.

| What you can change | Slot 1 | Slot 2 | Slot 3 |
| --- | --- | --- | --- |
| Keep every speaker and add a time slot | A, C | B, D | E |
| Keep two slots and find a substitute who removes the A–E conflict | A, C, E | B, D | — |

To check a revised schedule, verify that every pair sharing a speaker is split across slots and that each slot fits the three rooms.

## User guides

The detailed guides are available in Simplified Chinese.

- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [The six methods and example tasks](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [Configuration and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
