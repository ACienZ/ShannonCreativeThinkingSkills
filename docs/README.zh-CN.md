# Shannon Thinking 文档

[English](README.md) · 简体中文 · [项目首页](../README.zh-CN.md)

## 使用 Shannon Thinking

| 你想做什么 | 从哪里开始 |
| --- | --- |
| 安装到当前项目，或让所有项目共用 | [安装、更新与卸载](user/zh-CN/getting-started.md)介绍 npx 安装、手动安装和添加提示词的步骤。 |
| 请 Agent 帮你打开思路 | [使用指南](user/zh-CN/overview.md)用凯利公式说明六种方法怎样引出不同的研究方向。 |
| 查看安装位置、修改选项或处理冲突 | [配置与排障](user/zh-CN/configuration.md)列出命令行参数、文件路径和提示词的写入位置。 |

## 维护项目

| 目录或模块 | 相关文档 |
| --- | --- |
| 项目范围 | [需求与验收标准](team/spec.md)说明用户应得到什么。[技术方案](team/planning.md)记录采用这些方案的原因。 |
| [skills/shannon-thinking/](../skills/shannon-thinking/) | [独立 Skill](team/api.md#独立-skill)说明入口和随附资料怎样一起分发。 |
| [installer/](../installer/) | [安装器内部接口](team/api.md#安装计划与预览)说明如何生成计划、写入文件和处理失败。 |
| [tests/](../tests/) | [测试指南](team/testing.md)列出本地命令、检查范围和故障定位方法。 |
| [.github/](../.github/) 与 [scripts/](../scripts/) | [发布指南](team/deployment.md)说明如何检查版本 PR、构建附件和处理发布异常。 |

项目通过命令行提供安装和维护功能，暂无独立的开发者 API。

## 文档检查

在仓库根目录运行 `uv run --locked pytest -q`，检查双语页面、内部链接、标题锚点和安装示例。运行 `npm ci --ignore-scripts` 和 `npm test` 检查安装器与打包清单。文字含义和页面排版按[文档复核清单](team/testing.md#文档复核)检查。
