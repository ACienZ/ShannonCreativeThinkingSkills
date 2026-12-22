# Shannon Thinking 测试总览

项目从安装可靠性、调用行为和任务完成质量三个方面验证 `shannon-thinking`。

| 测试类别 | 验证目标 | 证据 | 目录 |
| --- | --- | --- | --- |
| 1. 文件与安装 | 两种发行包内容完整，安装、更新、卸载不会损坏已有配置 | 文件清单、内容比对、路径、退出码、回退结果 | [package/](package/) · [installation/](installation/) |
| 2. 触发 | 模型在探索任务中能主动调用，常规任务避免误调用 | 客户端的成功调用或入口读取事件 | [behavior/](behavior/README.md#触发测试) |
| 3. 能力 | 使用 Skill 后，任务正确率、实际验证和错误恢复是否改善 | 对照组的程序输出、交付物与逐题验收结果 | [新题评测](skill_eval/README.md) · [固定题库](behavior/README.md#能力测试) |

## 评估一个新问题

将问题粘贴到 `tests/skill_eval/question.md`，在仓库根目录运行下列命令。默认先测无 Skill 的 Sonnet Low。累计两次高质量即结束，累计两次实质缺陷则进入五轮正式对照。

```sh
uv run --locked python -m tests.skill_eval --run
```

[操作指南](skill_eval/README.md) · [模型与次数](skill_eval/config.toml) · [实际示例](../docs/team/experiments/004-single-question/report.md)

## 本地检查

在仓库根目录执行。依赖安装可能需要联网，以下测试不会调用模型。

```sh
uv run --locked pytest -q
npm ci --ignore-scripts
npm test
```

- **Python 测试**检查 Skill 副本、发行附件、题目输入、客户端事件解析及评分程序。
- **Node.js 测试**在临时目录验证安装选项、文件写入、升级卸载、失败回退及 npm 包内容。

## 固定题库实验

- [实验设计与目录结构](behavior/README.md)介绍两项行为指标、实验分组和执行流程。
- [题库索引](behavior/cases/README.md)列出 21 道题及其判定依据。
- [结果报告](../docs/team/experiments/README.md)区分环境检查、正式实验和补充复验。已有数据可离线复算。
- [运行指南](../docs/team/testing.md)说明如何准备客户端、启动真实模型及处理异常。

GitHub Actions 默认运行离线测试和安装验证。真实模型实验须显式启动，使用当前客户端账号的额度。题库、程序和报告均不进入用户安装包。
