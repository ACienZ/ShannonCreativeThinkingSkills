# 技术方案与实施范围

[产品需求](spec.md) · [安装规划 #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1)

## 已实施

| 模块 | 设计决策 | 实现与验证 |
| --- | --- | --- |
| 独立 Skill | 用六种方法帮助用户转化问题、比较选项和完成任务。入口、方法、案例和演讲原文同目录分发。 | [协作用法 #30](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/30) · [文件边界](api.md#独立-skill) |
| 安装器 | `npx` 运行与 Skill 同版本的安装器。先预览，再按安装记录管理文件和短指令。 | [预览 #18](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/18) · [安装与维护 #19](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/19) |
| 用户文档 | 分开说明安装维护、日常使用和配置排障。 | [使用说明 #20](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/20) · [用户入口](../user/getting-started.md) |
| 发布 | Release Please 管理版本 PR。用户附件发布至私有 GitHub Releases，工作流重新下载附件并试装。 | [发布流程 #21](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/21) · [发行与校验](deployment.md) |
| 验证 | 检查独立 Skill、安装流程和发行附件。 | [测试指南](testing.md) |

## 未启用

公共 npm 发布保持关闭。公开分发前需确认分发范围、演讲 PDF 授权及发布身份。具体条件见[公共 npm 发布](deployment.md#公共-npm-发布)。
