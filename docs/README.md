# Shannon Thinking documentation

English · [简体中文](README.zh-CN.md) · [Project home](../README.md)

## Using Shannon Thinking

| What you want to do | Where to start |
| --- | --- |
| Install for one project or for all your projects | [Installation, updates, and removal](user/en/getting-started.md) covers npx, manual installation, and the optional prompt for your agent. |
| Explore a problem with your agent | [User guide](user/en/overview.md) uses the Kelly criterion to show how six methods lead to different research questions. |
| Find installed files, change options, or fix a conflict | [Installer settings and troubleshooting](user/en/configuration.md) lists command-line options, installation paths, and the files that receive the prompt. |

## Maintaining the project

The maintenance guides are in Simplified Chinese.

| Area | Guide |
| --- | --- |
| Project scope | [Requirements](team/spec.md) describes what the skill and installer should do. [Design decisions](team/planning.md) explains the choices behind them. |
| [skills/shannon-thinking/](../skills/shannon-thinking/) | [Standalone skill](team/api.md#独立-skill) describes the entry point and the files shipped with it. |
| [installer/](../installer/) | [Installer internals](team/api.md#安装计划与预览) covers previews, file changes, and recovery. |
| [tests/](../tests/) | [Testing](team/testing.md) lists commands, coverage, and troubleshooting steps. |
| [.github/](../.github/) and [scripts/](../scripts/) | [Release guide](team/deployment.md) covers release PRs, downloadable files, and failed releases. |

The project provides a command-line installer. There is no separate public API.

## Checking the documentation

From the repository root, run `uv run --locked pytest -q` to check language pairs, internal links, heading anchors, and installation examples. Run `npm ci --ignore-scripts` followed by `npm test` to check the installer and package contents. Use the [review checklist](team/testing.md#文档复核) to check wording and layout.
