# 技术方案与实施范围

[产品需求](spec.md) · [安装规划 #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1) · [实验规划 #4](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/4)

## 已实施

| 模块 | 设计决策 | 实现与验证 |
| --- | --- | --- |
| 独立 Skill | 入口、方法、案例和演讲原文同目录分发，运行时无需安装器。 | [核心 Skill #3](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/3) · [文件边界](api.md#独立-skill) |
| 安装器 | `npx` 运行与 Skill 同版本的安装器。先预览，再按安装记录管理文件和短指令。 | [预览 #18](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/18) · [安装与维护 #19](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/19) |
| 用户文档 | 分开说明安装维护、日常使用和配置排障。 | [使用说明 #20](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/20) · [用户入口](../user/getting-started.md) |
| 发布 | Release Please 管理版本 PR。用户附件发布至私有 GitHub Releases，工作流重新下载附件并试装。 | [发布流程 #21](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/21) · [发行与校验](deployment.md) |
| 测试 | 分别检查安装、触发和解题能力。CI 验证程序，真实模型实验单独运行。 | [题库 #15](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/15) · [运行环境 #16](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/16) · [首轮 #17](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/17) · [证据变更实验 #23](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/23) |
| 单题评测 | 新问题先测无 Skill 基线，达到缺陷门槛后重新采集两组答卷，交换顺序评分。 | [评测工具 #27](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/27) · [运行指南](../../tests/skill_eval/README.md) |

## 未启用

公共 npm 发布保持关闭。公开分发前需确认分发范围、演讲 PDF 授权及发布身份。具体条件见[公共 npm 发布](deployment.md#公共-npm-发布)。
