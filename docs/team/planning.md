# 技术方案与实施范围

本页记录关键决策和对应实现。产品目标见[需求与验收标准](spec.md)，进度见 [GitHub Issues](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues)。

## 已实施

### 将思维方法与安装器分开

[Skills CLI](../user/zh-CN/getting-started.md#从-github-直接安装) 可从仓库直接安装独立 Skill。用户可以手动将提示词追加到 `AGENTS.md` 或 `CLAUDE.md`，也可在首次安装时让项目安装器代为写入。手动复制的目录也包含相同的英文入口、方法、案例和香农演讲原文。客户端按需读取资料，运行 Skill 时无需启动 Node.js。

[初始规划 #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1) · [独立 Skill #3](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/3) · [面向用户的协作方式 #31](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/31)

### 先预览，再维护用户选定的文件

客户端可能已有自己的规则和同名目录。安装器先解析路径，向用户展示将要复制、链接和追加的内容。用户确认后，安装器保存这次选择和文件校验值，供更新与卸载时核对。

[安装预览 #18](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/18) · [更新与卸载 #19](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/19) · [内部接口](api.md)

### 按读者任务组织文档

根目录的两版首页和 `docs/` 下的两版目录都支持切换语言。`docs/user/en/` 和 `docs/user/zh-CN/` 使用相同的文件名，页首链接直接切换到对应页面。用户可以分别查阅[安装步骤](../user/zh-CN/getting-started.md)、[使用案例](../user/zh-CN/overview.md)和[配置与排障](../user/zh-CN/configuration.md)。维护文档统一使用中文。

[使用指南 #20](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/20) · [双语入口 #29](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/29) · [双语用户指南 #37](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/37)

### 由版本标签生成两种安装包

Release Please 管理版本和变更日志。GitHub Actions 从发布标签构建两个安装包，上传后重新下载并试装，确保用户实际获取的文件与发布提交一致。

[发布流程 #21](https://github.com/ACienZ/ShannonCreativeThinkingSkills/pull/21) · [发布指南](deployment.md) · [测试指南](testing.md)

## 尚未启用的分发方式

仓库与 GitHub Releases 均已公开。用户运行 `npx skills add` 时，npx 启动的是 Skills CLI，随后由它从 GitHub 获取 Skill。项目安装器随 Release 的 `.tgz` 文件分发。将安装器发布到 npm 前仍需确认发布范围、演讲 PDF 的分发授权和发布身份，详见[公共 npm 发布](deployment.md#公共-npm-发布)。
