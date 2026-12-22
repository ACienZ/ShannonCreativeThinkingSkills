# 安装与打包测试

| 目录 | 检查内容 | 运行命令 |
| --- | --- | --- |
| [package/](package/) | 独立 Skill 的引用、版本号、发行附件和校验文件 | `uv run --locked pytest -q` |
| [installation/](installation/) | 文件清单、安装预览、写入、更新、卸载和失败回退 | `npm ci --ignore-scripts` 后运行 `npm test` |

在仓库根目录执行。安装器测试使用临时项目和临时用户目录。环境要求和手动检查步骤见[测试指南](../docs/team/testing.md)。
