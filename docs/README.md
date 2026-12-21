# 项目文档

第一次用，从[安装和验证](user/getting-started.md)开始。已经装好，可以试[日报、科研和创作三个例子](user/overview.md)。要查安装选项、文件位置或遇到冲突，看[配置与排障](user/configuration.md)。

## 想了解实现或核对实验

| 想知道什么 | 去哪里看 |
| --- | --- |
| Agent 遇到什么问题应该换思路，怎样算交付成功 | [需求与验收](team/spec.md) |
| 为什么 `npx` 需要安装器，如何保护已有指令，发布哪些包 | [安装规划](team/planning.md) |
| 现在的 `skills/shannon-thinking/` 能做什么，什么时候读参考资料 | [调用与文件边界](team/api.md) |
| `installer/` 如何决定写到哪里，更新或卸载时保护哪些内容 | [安装器内部流程](team/api.md#安装器怎样预览改动) |
| `tests/installation/` 怎么检验安装包和写入失败后的恢复 | [安装测试](team/testing.md#检查-npx-入口和安装预览) |
| `.github/workflows/` 与 `scripts/release.py` 怎样发版和核对用户附件 | [发布与下载验收](team/deployment.md) |
| `tests/` 检查了哪些文件，哪些结果还要另行观察 | [测试说明](team/testing.md) |
| `tests/behavior/` 的题目、旧成绩和多组对照怎样读 | [21 道题](../tests/behavior/README.md) · [实验记录](team/experiments/README.md) |
| `tests/behavior/agents/` 怎样启动本机客户端并核对证据 | [复跑客户端检查](team/testing.md#在本机复跑客户端检查) |
| `tests/behavior/evaluation/` 如何核对 200 次 Sonnet Low 的成果与开销 | [首轮实测与复算命令](team/experiments/001-sonnet-low/report.md) |
| `tests/behavior/experiments/` 收到退件后怎样纠错，换成提问或轻量模型有什么差别 | [第二轮结果](team/experiments/002-recovery/report.md) · [Haiku Low 复验](team/experiments/003-haiku-low/report.md) |

在仓库根目录运行 `uv run --locked pytest -q`，安装器另跑 `npm ci --ignore-scripts` 和 `npm test`。[本地打包检查](team/deployment.md#本地怎样复查)会核对教程里的安装包版本。项目没有对外开发 API 或文档生成工具。文档链接、页码和描述与实现的一致性另行核对。
