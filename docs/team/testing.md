# 安装与打包测试

## 本地检查

在仓库根目录执行。Python 版本见 [.python-version](../../.python-version)，依赖由 uv 管理。安装器测试要求 Node.js 22.20.0 或更高版本及 npm。首次准备依赖可能需要联网。

```sh
uv run --locked pytest -q
npm ci --ignore-scripts
npm test
```

## 文件与安装测试

| 范围 | 自动检查 |
| --- | --- |
| [独立 Skill](../../tests/package/test_standalone_copy.py) | 复制目录后，从入口逐级访问方法、案例和演讲原文，核对四个文件。 |
| [发行附件](../../tests/package/test_release.py)和[npm 包](../../tests/installation/package.test.mjs) | 核对版本、可执行入口、短指令中的技能名称、文件清单和校验值。 |
| [预览](../../tests/installation/preview.test.mjs) | 检查项目与用户目录、共享和复制模式、指令导入、路径冲突与取消。 |
| [安装生命周期](../../tests/installation/lifecycle.test.mjs) | 使用临时目录执行安装、更新、卸载，检查用户改动保护、写入失败回退和项目隔离。 |

## 手动核对

1. 运行 `node installer/cli.mjs --dry-run --client both --trigger`，核对预览中的目标目录和短指令位置。
2. 按[本地构建与校验](deployment.md#本地验证)制作安装包并在临时目录试装。
3. 修改案例或使用说明时，核对两份首页的安装命令、相对链接和示例中的数据。修改 Skill 引用时，从一份独立副本检查资料是否可访问。
