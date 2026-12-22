# 版本发布与安装包验证

`npx skills add` 直接从仓库的默认分支安装 Skill。[GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases) 为指定版本提供三个附件。`.tgz` 包含安装器和对应版本的 Skill，`.zip` 只包含独立 Skill，`SHA256SUMS` 列出两个压缩包的校验值。[安装指南](../user/zh-CN/getting-started.md#发布附件与校验)说明用户该下载哪个文件。

## 如何确认发布状态

合并到 `main` 后，打开 [Release 工作流](https://github.com/ACienZ/ShannonCreativeThinkingSkills/actions/workflows/release.yml)，查看本次主分支提交对应的运行记录。

| 看到的情况 | 当前状态和下一步 |
| --- | --- |
| `please` 成功，未产生版本 PR 或新标签 | 本次无需新版本。仅修改文档或测试时常见。 |
| 出现版本 PR | 查看 `candidate` 检查结果，核对版本、变更日志和安装命令，等待维护者合并。 |
| 已创建标签，`assets` 或 `download` 仍在运行 | 正在构建、上传或试装附件。等待作业结束。 |
| `download` 成功 | 核对远端标签的目标提交、正式 Release 和三个附件。版本与内容一致后，确认发布成功。 |
| 任一必要作业失败 | 打开失败步骤的日志，按[异常处理](#发布异常处理)定位问题。 |

## 工作流怎样生成附件

[release.yml](../../.github/workflows/release.yml) 将发布分成两个阶段。

1. **准备版本。** `checks` 复用[常规检查](../../.github/workflows/ci.yml)。通过后，`please` 运行 [Release Please](https://github.com/googleapis/release-please-action)，根据提交历史和版本清单创建或更新版本 PR。`candidate` 直接检出该 PR 的提交，执行测试和试装。
2. **交付安装包。** 维护者合并版本 PR 后，Release Please 创建标签和 Release。`assets` 检出标签，核对提交与发布记录一致，构建并上传三个附件。`download` 使用只读权限重新下载附件，对照发布提交逐个核对文件，再运行安装和卸载。

## 版本 PR 应修改哪些文件

[Release Please 配置](../../.github/release-please-config.json)把仓库根目录作为包路径。

| 文件 | 核对内容 |
| --- | --- |
| [package.json](../../package.json) 和 [package-lock.json](../../package-lock.json) | 包版本与锁文件中的根包版本一致。 |
| [版本清单](../../.github/.release-please-manifest.json) | 根包 `.` 指向同一版本。 |
| [变更日志](../../.github/CHANGELOG.md) | 新版本条目位于已有记录之前。 |
| [英文首页](../../README.md)、[中文首页](../../README.zh-CN.md)、[英文安装指南](../user/en/getting-started.md)、[中文安装指南](../user/zh-CN/getting-started.md) | 四处示例都引用同一版本的 `.tgz`。 |

编辑安装示例时，保留代码块前后的 `x-release-please-start-version` 和 `x-release-please-end` 标记。[打包脚本](../../scripts/release.py)会检查配置中 `extra-files` 列出的文档。

## 本地验证

在仓库根目录执行。环境要求见[测试指南](testing.md#本地运行)。为每次构建选择一个尚不存在的输出目录。

```sh
uv run --locked python scripts/release.py build dist/candidate --install
uv run --locked python scripts/release.py check dist/candidate
```

`build` 生成并检查三个附件。`--install` 会额外创建临时用户目录和项目，通过 npx 安装到两个客户端，再卸载并检查残留文件。npx 可能需要联网获取依赖。`check` 复查指定目录中的附件。

检查已发布版本时，先检出该版本标签，再把从 GitHub 下载的三个附件单独放进一个目录。用 `check` 指向该目录，追加 `--tag v版本号 --install`，将版本号替换为实际值。安装包的文件清单以发布标签为准。当前的 `.tgz` 包含中英文首页，两版首页互相链接，详细指南链接到 GitHub。主分支上的文档改动也会影响逐字节比对。

## 发布异常处理

- **没出现预期的版本 PR。** 先读 `please` 日志，确认提交是否触发版本变更。如果日志显示权限不足，再检查[仓库的 Actions 权限](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#preventing-github-actions-from-creating-or-approving-pull-requests)。GitHub 把创建和批准 PR 放在同一个开关下，调整前需确认权限范围。
- **版本 PR 等待运行检查。** 核对触发检查的提交和工作流内容，再由有权限的维护者放行该次工作流。
- **附件缺失或校验失败。** 对照 `assets` 与 `download` 的标签、提交和文件名。临时下载错误可重跑失败作业。已有同名附件时先比对内容，保留原标签和发布记录。
- **用户需要退回旧版。** 使用已核验的旧版 `.tgz` 执行 [update](../user/zh-CN/getting-started.md#更新到新版本)。仓库通过修复 PR 发布后续版本。

## 公共 npm 发布

公开仓库中的 Skill 和 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases) 附件均可匿名下载。[package.json](../../package.json) 中的 `private: true` 用于阻止将项目安装器发布到 npm。用户仍可用 npx 运行下载的 `.tgz`。

启用公共 npm 发布前，维护者需确认公开文件范围、演讲 PDF 的分发授权和发布身份，并核对 [npm Trusted Publishing](https://docs.npmjs.com/trusted-publishers/) 与 `release.yml` 的绑定。可选的 `npm` 作业要求仓库变量 `SHANNON_PUBLISH_NPM` 为 `true`，并检查下载包的名称、版本和公开标志。
