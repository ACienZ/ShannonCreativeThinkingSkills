# 方案规划

关联[规划 Issue #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1)和[需求与验收](spec.md)。

## 已实施的核心

作者提供完整提示词后，先在 [#2](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/2) 实现独立 Skill 并完成隔离测试。[调用边界](api.md)和[验证范围](testing.md)单独记录。项目级触发短句目前只用于本地验证。

## 已确认的设计方向

- 独立 Skill 负责执行方法，目标项目的 `AGENTS.md` 只保留简短的触发指令。
- 交互式安装器负责收集用户选择，底层复用 [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 安装技能文件。

## 待讨论的设计草案

### 客户端指令

以使用者安装 Skill 的目标项目为例，先检查现有项目指令，再展示拟追加的触发段落。已有内容应保留，重复配置应避免重复插入。是否自动写入、如何更新和卸载该段落，仍需确认。

[Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) 和 [Claude Code](https://code.claude.com/docs/en/memory#agents-md) 读取项目指令的规则不同。若 Claude Code 已加载项目的 `CLAUDE.md`，需检查它是否也读取 `AGENTS.md`。全局安装时是否同时配置用户级触发指令，需要单独决定。

### 安装器

待确认 CLI 的实现语言、分发入口，以及软链接不可用时如何提示用户。确认模块边界和接口后，再记录接口契约并拆分开发任务。
