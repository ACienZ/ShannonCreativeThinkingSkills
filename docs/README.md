# Shannon Thinking 文档

## 用户指南

| 文档 | 内容 |
| --- | --- |
| [中文首页](README.zh-CN.md) | 项目简介、安装命令和两个客户端的使用示例 |
| [安装与维护](user/getting-started.md) | 选择发行附件，安装到当前项目或个人目录，验证、更新和卸载 |
| [使用指南](user/overview.md) | Codex 与 Claude Code 的调用方式、六种思维方法及应用示例 |
| [配置参考](user/configuration.md) | 安装参数、文件路径、触发指令和故障排查 |

## 测试与实验

[测试指南](team/testing.md)提供运行命令和环境要求。三类测试回答不同问题，同一份模型答卷可以分别用于触发和能力评估。

| 测试类别 | 评估内容 | 入口 |
| --- | --- | --- |
| 文件与安装 | 发行包是否完整，安装、更新和卸载能否保留用户配置 | [安装验证](team/testing.md#文件与安装测试) |
| 触发 | 在常规任务和探索任务中，模型何时会主动调用 Skill | [首轮触发数据](team/experiments/001-sonnet-low/report.md) |
| 能力 | 有无 Skill 时的任务结果是否不同，条件变化后能否修正答案 | [首轮任务](team/experiments/001-sonnet-low/report.md) · [分阶段实验](team/experiments/002-recovery/report.md) · [Haiku 复验](team/experiments/003-haiku-low/report.md) |

## 维护文档与源码

| 模块 | 参考文档 |
| --- | --- |
| 项目范围与设计 | [需求与验收](team/spec.md) · [技术方案](team/planning.md) |
| [skills/shannon-thinking/](../skills/shannon-thinking/) | [核心 Skill 的文件边界](team/api.md#独立-skill) |
| [installer/](../installer/) | [内部接口与配置处理](team/api.md#安装计划与预览) |
| [tests/package/](../tests/package/) 与 [tests/installation/](../tests/installation/) | [测试总览](../tests/README.md) · [发行附件验证](team/deployment.md#本地验证) |
| [tests/skill_eval/](../tests/skill_eval/README.md) | [评测一个新问题](../tests/skill_eval/README.md#运行一题) · [筛选与对照实例](team/experiments/004-single-question/report.md) |
| [tests/behavior/](../tests/behavior/README.md) | [实验设计与判定规则](team/experiments/methodology.md) · [实验报告索引](team/experiments/README.md) |
| [.github/](../.github/) 与 [scripts/](../scripts/) | [发布流程、校验与回退](team/deployment.md) |

项目未提供外部开发 API。仓库根目录运行 `uv run --locked pytest -q` 和 `npm ci --ignore-scripts && npm test` 可检查代码、题库和安装包。没有专用文档生成或链接检查命令，文档修改需另行核对链接、示例和实际输出。
