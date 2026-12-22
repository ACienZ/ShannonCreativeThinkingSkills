# 测试目录

从仓库根目录运行下面的命令。根据改动位置选择对应测试，完整的环境要求和手动检查步骤见[测试指南](../docs/team/testing.md)。

| 文件或目录 | 负责检查 | 运行方式 |
| --- | --- | --- |
| [test_docs.py](test_docs.py) | 中英文页面能否互相切换，链接和标题锚点是否有效，安装示例是否一致。 | `uv run --locked pytest -q tests/test_docs.py` |
| [package/](package/) | Skill 能否独立复制，版本与安装命令是否一致，发行附件是否完整。 | `uv run --locked pytest -q` |
| [installation/](installation/) | npm 包含哪些文件，安装器将写到哪里，更新与卸载能否保留用户配置。 | 先运行 `npm ci --ignore-scripts`，再运行 `npm test`。 |

要用真正的 `.tgz` 文件试装，按[本地验证](../docs/team/deployment.md#本地验证)构建附件。脚本会创建临时项目和个人目录，安装后再卸载。
