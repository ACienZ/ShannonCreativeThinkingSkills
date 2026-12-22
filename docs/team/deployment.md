# 版本发布与安装包验证

用户通过[私有 GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases) 获取安装器 `.tgz`、独立 Skill `.zip` 和 `SHA256SUMS`。三份附件必须来自同一标签。GitHub 自动生成的源代码归档不计入用户安装包。用户侧的[文件选择和校验方法](../user/getting-started.md#安装方式与环境要求)单独维护。

## 发布流程

[Release 工作流](../../.github/workflows/release.yml)由推送至 `main` 触发。主分支检查成功、生成版本 PR、发布附件是不同的状态。

| 作业 | 触发条件 | 核验内容 |
| --- | --- | --- |
| `checks` | 每次推送至主分支 | 复用[常规检查](../../.github/workflows/ci.yml)，运行 Python 和 Node 测试，构建并试装。无需模型账号。 |
| `please` | 常规检查成功 | [Release Please](https://github.com/googleapis/release-please-action) 根据[配置](../../release-please-config.json)和提交历史判断是否需要发布，维护版本 PR。仅测试或文档改动通常不触发版本更新。 |
| `candidate` | 生成或更新版本 PR | 直接检查版本分支，避免依赖机器人创建 PR 后的二次触发。由维护者审阅并合并版本 PR。 |
| `assets` | 版本 PR 合并后，Release Please 创建标签与 Release | 核对标签的目标提交，按该提交构建并上传三个附件。 |
| `download` | 附件上传成功 | 使用只读权限重新下载三个附件，核对版本、校验值和逐文件内容，在临时项目安装并卸载。 |

私有发行验收需要核实远端标签、目标提交、正式 Release、三个附件和 `download` 的结果。版本依据 [package.json](../../package.json) 核对。版本 PR 同步锁文件、[版本清单](../../.release-please-manifest.json)、首页及安装指南中的命令。`pyproject.toml` 仅管理开发测试环境。

## 本地验证

在仓库根目录使用 Node.js 22.20.0 或更高版本、npm 和项目的 Python 环境。为构建指定尚不存在的目录。

```sh
uv run --locked python scripts/release.py build dist/candidate --install
uv run --locked python scripts/release.py check dist/candidate
```

`build` 生成并检查文件，`--install` 另在临时用户目录和项目中执行安装与卸载。`check` 复查已有附件。npx 可能需要联网获取依赖。

核对已发布的附件时，请在**相应版本标签的源码**中运行 [check](../../scripts/release.py)，使用实际版本替换 `v版本号` 并追加 `--tag v版本号 --install`。npm 包包含发行时的根 README。主分支即使只改了 README，逐字节比较也会出现差异。

## 发布异常处理

- **未创建版本 PR**　检查 `please` 日志是否有需要发布的提交，再检查仓库的 [Actions 权限](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#preventing-github-actions-from-creating-or-approving-pull-requests)。GitHub 共用创建和批准 PR 的开关，本工作流不自动批准或合并。
- **缺少附件或校验失败**　分别检查 `assets` 和 `download`。网络中断后可重跑失败作业。已有同名附件时先核对字节和标签，避免覆盖、移动标签或重复发版。
- **版本回退**　用户可指定已核验的旧安装包运行 `update`，先保存手工改动并预览。维护者通过修复 PR 发布新版本。

## 公共 npm 发布

当前 `package.json` 使用 `private: true`，仓库未启用 `SHANNON_PUBLISH_NPM`。私有发布无需 npm 发布凭据。

公开前需确认分发范围、演讲 PDF 授权、包名和发布身份。启用时需单独审查包的公开标志，按 [npm Trusted Publishing](https://docs.npmjs.com/trusted-publishers/) 绑定本仓库的 `release.yml`，并设置仓库变量。可选的 `npm` 作业使用短期身份凭据，发布通过下载验证的同一份安装器。该路径尚未实际发布验证。
