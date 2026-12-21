# 项目文档

- [需求与验收](team/spec.md)区分核心验收和后续安装体验。
- [方案规划](team/planning.md)记录已实现的核心，以及尚待讨论的客户端适配和安装方案。
- [内部接口](team/api.md)说明当前独立 Skill 的调用边界。
- [测试说明](team/testing.md)介绍离线检查和行为验收的边界。

| 目录 | 相关说明 |
| --- | --- |
| [skills/shannon-thinking/](../skills/shannon-thinking/) | [核心需求](team/spec.md#核心-skill)、[入口与参考资料](team/api.md) |
| [tests/](../tests/) | [独立复制与资料完整性](team/testing.md) |

在仓库根目录运行 `uv run --locked pytest -q`。项目没有对外开发 API 或文档生成工具，项目文档链接和描述一致性需另行核对。
