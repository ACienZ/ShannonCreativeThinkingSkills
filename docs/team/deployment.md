# 版本 PR 合并后，用户到哪里下载

打开[私有发行页](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases)，查看对应标签下的 Assets。仓库成员可以取到下面三个附件。GitHub 另外生成的两个 Source code 压缩包供查看源码。

| 文件 | 谁会用到 |
| --- | --- |
| `shannon-thinking-版本号.tgz` | 想用 npx 选择客户端、位置、短指令，或更新和卸载的用户 |
| `shannon-thinking-版本号.zip` | 想直接复制 Skill 的用户。解压后只有 `shannon-thinking/` 和里面的四个文件 |
| `SHA256SUMS` | 想[检查下载是否完整](../user/getting-started.md#检查下载是否完整)的用户 |

## 哪一步才算发完

1. 合并到 `main` 后，[Release](../../.github/workflows/release.yml) 先调用[常规检查](../../.github/workflows/ci.yml)。检查安装器、题库、独立 Skill 和试装包，不运行付费模型。
2. [Release Please](https://github.com/googleapis/release-please-action) 依照[版本配置](../../release-please-config.json)处理约定式提交。需要发版时维护版本 PR，列出变更。通常 `feat` 升次版本，`fix` 升补丁版本。只有测试或文档更新时通常无需新版本。版本 PR 仍由维护者合并。
3. 维护者检查版本 PR、变更日志、附件范围和检查结果。机器人创建的 PR 可能没有自动触发下一次 CI，所以本次 Release 运行的 `candidate` 也会直接检查它的分支。
4. 版本 PR 合并后，Release Please 创建 `v版本号` 标签和 GitHub Release。`assets` 核对标签指向的提交，再从该提交打包、上传三个文件。
5. `download` 用只读权限重新下载附件，核对清单、版本、校验值和文件内容。在临时项目中直接用下载的安装包执行 npx 安装和卸载。**只有这一步通过，才算完成了私有发行的交付验证。** 仍需核对发布页显示的标签、目标提交与三个附件。

第一版从 `0.1.0` 开始。[版本清单](../../.release-please-manifest.json)初始为空，由版本 PR 写入。发布版本以 `package.json` 为准，锁文件、清单、首页命令和上手教程随版本 PR 同步。`pyproject.toml` 只管理项目的 Python 测试环境。

## 本地怎样复查

在仓库根目录使用 Node.js 22.20.0 或更高版本、npm 和项目的 Python 环境。选择一个尚不存在的输出目录。

```sh
uv run --locked python scripts/release.py build dist/candidate --install
uv run --locked python scripts/release.py check dist/candidate
```

第一条打包、解包核对并试装。第二条只检查已有文件。测试时使用临时的个人目录和项目，npx 可能需要联网。用户包不会带上这段 Python 程序。

正式下载验收时，先检出对应标签的代码，在新目录取回三个附件。给 `check` 追加 `--tag v版本号 --install`，用实际标签替换示例值。[检查脚本](../../scripts/release.py)会逐个比对文件。单看压缩包能打开，发现不了多带了开发资料的情况。

## 出错后先看哪里

- 没有版本 PR，先看 `please` 日志是否确实有需要发布的提交。仓库需允许 [Actions 创建 PR](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#preventing-github-actions-from-creating-or-approving-pull-requests)。GitHub 将创建和批准绑定在同一开关，本工作流没有自动批准或合并步骤。
- 已有版本但附件不全，检查 `assets`。下载校验失败看 `download`。网络中断可重跑失败的作业。发现部分同名附件时先核对字节和标签，不自动覆盖、移动已有标签或另发一版。
- 新版本有问题时，用户可指定之前已核验的安装包运行 `update`。先保留手工改动并预览。维护者通过修复 PR 补发新版本。

## 公共 npm 保持关闭

当前 `package.json` 标记为 `private: true`。没有启用 `SHANNON_PUBLISH_NPM`。私有发行不需要 npm 发布凭据。

只有在作者明确确认分发范围、演讲 PDF 的分发授权和发布身份后，才考虑单独审阅公开发布配置。届时还需要核对包名与仓库信息、将包显式设为可公开发布，按 [npm Trusted Publishing](https://docs.npmjs.com/trusted-publishers/) 绑定本仓库的 `release.yml`，再开启仓库变量 `SHANNON_PUBLISH_NPM=true`。可选的 `npm` 作业只用短期身份凭据，在下载验收通过后发布同一份安装器。这个公开发布路径没有实发验证。
