# 文档、安装与打包测试

修改 Skill 时，先确认复制后的目录可以独立使用。修改安装器时，检查预览和实际写入是否一致。发布前，用新构建的安装包走完安装和卸载流程。

## 本地运行

在仓库根目录执行。使用 [项目指定的 Python 版本](../../.python-version)、uv、Node.js 22.20.0 或更高版本和 npm。首次安装依赖可能需要联网。

```sh
uv run --locked pytest -q
npm ci --ignore-scripts
npm test
```

[Tests 工作流](../../.github/workflows/ci.yml)在分支推送和 PR 上分别运行 `pytest` 与 `installer`。后者还执行[打包与试装](deployment.md#本地验证)。两个客户端的文件操作使用临时目录。

## 按改动定位测试

| 改了什么 | 首先查看 | 重点检查 |
| --- | --- | --- |
| 双语文档 | [test_docs.py](../../tests/test_docs.py) | 检查页面配对、语言切换、标题层级、命令示例、内部链接和旧版安装包的指南入口。 |
| Skill 入口、随附资料 | [test_standalone_copy.py](../../tests/package/test_standalone_copy.py) | 独立复制后，从入口能访问全部四个文件，路径留在 Skill 目录中。 |
| 版本、安装示例、发行附件 | [test_release.py](../../tests/package/test_release.py) | 版本清单、标签、示例命令和包内容一致，缺失、多余或损坏的附件会被发现。 |
| npm 包内容 | [package.test.mjs](../../tests/installation/package.test.mjs) | 可执行入口、依赖版本、提示词引用的名称和文件清单正确。 |
| 参数、路径、指令文件 | [preview.test.mjs](../../tests/installation/preview.test.mjs) | 项目与全局路径、软链接、已有指令和导入关系处理正确。预览和取消不改动目标文件。 |
| 安装、更新、卸载 | [lifecycle.test.mjs](../../tests/installation/lifecycle.test.mjs) | 保护用户修改，隔离不同项目，发生写入错误时按计划回退。 |

## 文档复核

- 对照 [英文首页](../../README.md)、[中文首页](../../README.zh-CN.md)、[英文安装指南](../user/en/getting-started.md)和[中文安装指南](../user/zh-CN/getting-started.md)，核对版本标记、文件名、命令及默认选项。
- 从两版首页分别进入目录和各篇指南，逐页切换语言，确认进入同一篇文章。
- 预览 Markdown，对照标题树核对正文归属，检查表格和代码块。案例应说明用户遇到的困难、Agent 提出的不同思路，以及读者可以继续问什么。
- 修改随附资料时，从解压后的 ZIP 打开 `SKILL.md`，按相对链接依次查看方法、案例和演讲原文。

要确认两个客户端共享一份 Skill 时会写入哪些文件，可在仓库根目录只查看计划。

```sh
node installer/cli.mjs --dry-run --client both --trigger
```

核对预览中的根目录、软链接目标、提示词位置和安装记录。不同项目已有的指令文件会影响选择，详见[路径解析](api.md#安装计划与预览)。
