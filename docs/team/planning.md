# 从下载到卸载，安装器要做什么

[规划 #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1) · [需求和验收](spec.md) · [当前实现](api.md)

**已实施**　[核心 #2](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/3) 可以整目录复制到目标项目中。用户在新会话点名就能试用。示例见[项目首页](../../README.md)。

**已实施**　[安装预览 #11](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/11) 可以通过本地 npm 包选择 Codex、Claude Code 或两者，选择当前项目或个人全局，并预览共享或复制、短指令和路径冲突。实际选择规则见[安装器内部流程](api.md#安装器怎样预览改动)。

**已确认方向，待实现**　[文件写入与卸载 #12](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/12)、[用户教程 #13](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/13) 和 [自动发布 #14](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/14)。以下安装示例描述目标行为。当前没有公开 npm 包。

## 用户在项目中第一次安装

假设你同时使用 Codex 和 Claude Code，在项目根目录运行安装器，选择“当前项目、两个客户端、共享、添加触发句”。提交任何改动前，安装器列出目标目录、已有同名文件和拟追加的短句。确认后，预期出现以下内容。

| 位置 | 做什么 |
| --- | --- |
| `.agents/skills/shannon-thinking/` | 保存完整目录，Codex 从这里读取 |
| `.claude/skills/shannon-thinking` | 相对软链接，指向上面那一份。移动整个项目后仍然有效 |
| `AGENTS.md` | 经选择后追加有开始和结束标记的短句，原有段落保留 |
| `.shannon-thinking/install.json` | 记录安装器管理的目标、版本、文件校验值和指令片段，便于安全更新和卸载 |

只选一个客户端时，在该客户端目录放一份真实文件。双客户端选复制时，两边各一份，改其中一份不影响另一份。所有链接都要指向目标范围内持久保存的目录。遇到系统不支持软链接时，说明原因并提供复制选项，不能默默切换或留下半次安装。

## 谁会读到短句

- **Codex**　[项目 Skill 与个人 Skill](https://learn.chatgpt.com/docs/build-skills) 分别位于 `.agents/skills/` 和 `~/.agents/skills/`。项目指令优先检查 [AGENTS.override.md 与 AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。若存在覆盖文件，预览实际会影响的路径。
- **Claude Code**　[技能目录](https://code.claude.com/docs/en/skills) 分别为 `.claude/skills/` 和 `~/.claude/skills/`。有些设置或现有 `CLAUDE.md` 会让它跳过 [AGENTS.md](https://code.claude.com/docs/en/memory#agents-md)。只选 Claude 时优先使用项目 `CLAUDE.md`。双选时优先共用 `AGENTS.md`，已有导入则避免重复。需要单独补充时只预览相同的短句，避免擅自把整份项目规则导入另一个客户端。
- **个人全局**　Skill 放在对应用户目录。用户级指令单独选择，默认不写。按客户端分别显示 Codex 的用户指令路径和 Claude 的个人 `CLAUDE.md`。本项目开发和验收都使用临时 HOME，不在项目作者的真实个人环境试装。

用户只装文件也能点名调用。自动触发是提示，不能承诺每次都选中。安装完成后告诉用户如何新开会话、检查目录及点名运行一条简单例子。

## 已有内容和失败时怎么办

- 初次安装发现同名目录、指向其他位置的链接、歧义标记或未知安装记录，保留现场并列出冲突。只处理安装器记录且能核对的路径。
- 同一设置重复安装，文件和触发句保持不变。升级使用新版本包内的 Skill。用户修改了受管文件或触发段落时停止替换，说明如何保留改动。其他段落、原有换行和前后新增的文字要保留。
- 卸载只移除仍匹配记录的文件、软链接和短句。已有文件不能因其被清空就删除。移除受管内容后仍有用户文件的目录保留。
- 先检查所有目标，预先准备新内容。用户取消、下载失败或权限不足时不写入。写入中断要能恢复已经改动的部分，并准确报告剩余问题。预览、取消、断链、手改和部分写入失败都要有测试。

## 拟议模块与交付顺序

| 顺序 | 用户得到什么 | 实现和核对方式 |
| --- | --- | --- |
| 1 | 能看清安装选择和将要改变的路径 | Node.js 命令行读取选项，输出客户端、范围、复制方式、触发选择及写入计划。没有确认不写。通过临时目录检查各组合 |
| 2 | 装好指定版本的 Skill | 依赖固定版本的 [Skills CLI 程序接口](https://github.com/vercel-labs/skills/blob/main/docs/api.md)。用 `installSkills` 在临时目录处理随包来源，关闭锁文件、遥测和 Git 忽略文件写入，检查失败列表和实际内容后再部署。当前候选 `skills@1.12.1` 要求 Node.js 22.20.0 或更高 |
| 3 | 能管理短指令、安全升级和卸载 | 计划交给文件写入模块，返回变更清单或失败位置。通过预存的用户配置、重复操作、用户编辑和故障注入验证保护措施 |
| 4 | 从首页完成安装、验证和排障 | 维护 `docs/user/` 下的上手、使用和配置说明。用实际发布候选包在两个独立项目和临时用户目录复跑教程 |
| 5 | 用版本号取得相应安装器或独立 ZIP | 按下方发布约定配置 Actions。对解包清单、版本和真实安装结果做检查 |

## 发布前必须确认的两件事

用户输入 [`npx`](https://docs.npmjs.com/cli/v11/commands/npx/) 时，它从已安装或按需获取的 npm 包中找到入口并执行。包里才有收集选项、处理项目指令和调用通用安装工具的程序。手动复制 Skill 的用户不需要 Node.js。

1. **哪些文件给用户？** 发布安装器的 npm 包，拟用 `shannon-thinking`，让 `npx` 能运行它。这个名称尚未发布或保留。包里包含入口、实现和同版本 Skill。GitHub Release 另附只含 Skill 的 ZIP 和校验值。测试、实验记录和团队文档不进两种用户包。GitHub 自动附带的源码压缩包供开发者查看。
2. **谁可以取得它？** 仓库当前为私有。先用本地 npm 压缩包和私有 Release 验证安装，实际发布到公共 npm 前须明确确认分发范围、随附 PDF 的分发授权和发布身份。未启用公开发布时，不能把公网上的同名命令当成已上线教程。

合并到主分支后，由 [Release Please](https://github.com/googleapis/release-please-action) 根据提交维护版本 PR。合并版本 PR 后，Actions 仅在实际创建版本时，按对应标签构建、校验、上传用户包，并在配置好发布权限后执行 npm 发布。最后检查标签提交、版本、两个产物的可用范围及安装结果。普通文档改动不强制发版。
