# 安装器和发布计划

[规划 #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1) · [需求与验收](spec.md) · [当前实现](api.md)

## 已实施

- [独立 Skill](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/3) 可以整目录复制使用。入口、方法、案例和演讲 PDF 放在一起。
- [安装预览](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/18) 支持 Codex 和 Claude Code、当前项目和个人全局、共享和复制。用户可以选择添加短指令。
- [安装、更新和卸载](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/19) 对照原安装记录检查文件和短句。具体路径与失败处理见[安装器内部流程](api.md#安装器怎样预览改动)，实测场景见[测试说明](testing.md#检查-npx-入口和安装预览)。
- [用户教程](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/20) 介绍[如何安装](../user/getting-started.md)、[日常使用](../user/overview.md)和[选项与冲突处理](../user/configuration.md)。
- [自动发布 #14](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/14) 配置了 Release Please、私有发行附件和下载后验收。实际发版状态以 GitHub Actions 和发行页为准，操作方法见[发布说明](deployment.md)。

## 仍未启用

公共 npm 发布保持关闭。公开前需要作者确认分发范围、演讲 PDF 授权和发布身份。[启用条件](deployment.md#公共-npm-保持关闭)集中写在发布说明里。
