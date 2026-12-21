# 安装器和发布计划

[规划 #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1) · [需求与验收](spec.md) · [当前实现](api.md)

## 已实施

- [独立 Skill](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/3) 可以整目录复制使用。入口、方法、案例和演讲 PDF 放在一起。
- [安装预览](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/18) 支持 Codex 和 Claude Code、当前项目和个人全局、共享和复制。用户可以选择添加短指令。
- [安装、更新和卸载](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/19) 对照原安装记录检查文件和短句。具体路径与失败处理见[安装器内部流程](api.md#安装器怎样预览改动)，实测场景见[测试说明](testing.md#检查-npx-入口和安装预览)。
- [用户教程 #13](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/13) 介绍[如何安装](../user/getting-started.md)、[日常使用](../user/overview.md)和[选项与冲突处理](../user/configuration.md)。

## 已确认，待实施

- [自动发布 #14](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/14) 按以下约定配置 GitHub Actions，检查版本、解包清单、安装效果和下载路径。当前没有公开 npm 包。

## 发布前必须确认的两件事

用户输入 [`npx`](https://docs.npmjs.com/cli/v11/commands/npx/) 时，它从已安装或按需获取的 npm 包中找到入口并执行。包里才有收集选项、处理项目指令和调用通用安装工具的程序。手动复制 Skill 的用户不需要 Node.js。

1. **哪些文件给用户？** 发布安装器的 npm 包，拟用 `shannon-thinking`，让 `npx` 能运行它。这个名称尚未发布或保留。包里包含入口、实现和同版本 Skill。GitHub Release 另附只含 Skill 的 ZIP 和校验值。测试、实验记录和团队文档不进两种用户包。GitHub 自动附带的源码压缩包供开发者查看。
2. **谁可以取得它？** 仓库当前为私有。先用本地 npm 压缩包和私有 Release 验证安装，实际发布到公共 npm 前须明确确认分发范围、随附 PDF 的分发授权和发布身份。未启用公开发布时，不能把公网上的同名命令当成已上线教程。

合并到主分支后，由 [Release Please](https://github.com/googleapis/release-please-action) 根据提交维护版本 PR。合并版本 PR 后，Actions 仅在实际创建版本时，按对应标签构建、校验、上传用户包，并在配置好发布权限后执行 npm 发布。最后检查标签提交、版本、两个产物的可用范围及安装结果。普通文档改动不强制发版。
