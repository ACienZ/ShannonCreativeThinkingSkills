# Shannon Thinking 文档

## 用户指南

| 文档 | 内容 |
| --- | --- |
| [中文首页](README.zh-CN.md) | 项目简介、安装命令和两个客户端的使用示例 |
| [安装与维护](user/getting-started.md) | 选择发行附件，安装到当前项目或个人目录，验证、更新和卸载 |
| [使用指南](user/overview.md) | Codex 与 Claude Code 的调用方式、六种思维方法及应用示例 |
| [配置参考](user/configuration.md) | 安装参数、文件路径、触发指令和故障排查 |

## 维护文档与源码

| 模块 | 相关文档 |
| --- | --- |
| 范围与设计 | [需求与验收](team/spec.md) · [技术方案](team/planning.md) |
| [skills/shannon-thinking/](../skills/shannon-thinking/) | [Skill 入口和随附资料](team/api.md#独立-skill) |
| [installer/](../installer/) | [安装计划与预览](team/api.md#安装计划与预览) · [写入与回退](team/api.md#写入与回退) |
| [tests/](../tests/README.md) | [安装与打包测试](team/testing.md) |
| [.github/](../.github/) 与 [scripts/](../scripts/) | [发布流程、校验与回退](team/deployment.md) |

项目提供命令行安装器，暂无外部开发 API。在仓库根目录运行 `uv run --locked pytest -q` 和 `npm ci --ignore-scripts && npm test` 检查 Skill 副本、发行附件与安装器。文档手工维护，链接、命令和案例需逐项核对。
