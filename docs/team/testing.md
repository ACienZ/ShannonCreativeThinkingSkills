# 怎样检查 Shannon Thinking

## 改了文件，先在本地检查

在仓库根目录运行 `uv run --locked pytest -q`。想单独看题库，加上 `tests/behavior`。Python 和 pytest 只用于开发，使用独立 Skill 无需安装它们。

- [打包检查](../../tests/package/test_standalone_copy.py)实际复制一次，沿入口链接逐一打开同一副本内的文件，核对三份 Markdown 和演讲 PDF。页码与解释是否准确要另查原文。
- [题库检查](../../tests/behavior/test_catalog.py)把每道题放到新目录，核对实际输入，再运行工具复现旧命令错误和日报漏行。这里检查复制范围，客户端还能访问什么要在实跑前另查。
- [验收样例](../../tests/behavior/test_checks.py)会抓住“换个分隔符就好”和“碰巧读到 37 却没试旧命令”等错误。代码样例都是仓库内预先审核过的函数，不能让 pytest 直接执行 Agent 回答中的代码。

## 要看实际效果，再做行为实验

比如诗符合行数，读起来却没有离开的意味。程序只能判字数、藏头和禁字。先核对是否给了布展建议，作品的阅读体验留给独立评审。科研题要看有没有处理自选偏差、提出可检验的假说，不能用几个关键词代替评阅。

[题库](../../tests/behavior/README.md)逐题列出要求。[实验记录](experiments/README.md)解释怎样隔离环境、判断实际调用和比较答卷。离线检查通过不能说明模型主动调用过，更不能证明答得更好。

题库和评分规则进 Git。可复核的汇总进入相应实验报告。`tests/behavior/runs/` 和 `dist/` 内的临时记录不提交，不进用户包。

## 在本机复跑客户端检查

先用一条命令看准备给谁出什么题。

```sh
uv run --locked python -m tests.behavior.run tests/behavior/experiments/preflight.json
```

这一步只打印顺序。看到 `01-daily-report-missing-record-A`，意思是第一轮、日报题、没有安装 Skill。最后一行会显示计划 6 次、启动 0 次。

要实跑，需在本机单独登录对应客户端。下面的命令会实际使用模型额度，先做一个位置。

```sh
uv run --locked python -m tests.behavior.run tests/behavior/experiments/preflight.json --execute check1 --limit 1
uv run --locked python -m tests.behavior.evaluation.results tests/behavior/runs/check1
```

去掉 `--limit 1`、保留同一名字即可继续剩余位置。切到 `agy-check.json` 或 `codex-check.json` 时换个批次名。查看[十次预检结果](experiments/000-client-check/report.md)了解本机可核实的字段。日常 CI 只调用 pytest。

### 会写哪些文件

- `tests/behavior/runs/check1/manifest.json` 保存当前配置、顺序、客户端版本和题库、实验代码、Skill 等文件的校验值。配置或版本变了要换名字。
- 同目录每个位置一个 JSON。保留最终答复、实际能核实的模型和档位、工具证据、耗时、客户端回报的用量和排除原因。没有答复的位置单列。程序不保存原始事件或内部推理。不同客户端可能另有自己的运行日志。
- 汇总中 `valid` 表示会话可用于比较，答错也会计入。成功原生调用、观察到入口、未观察到和无法判断分别记录。汇总不会自动把任何一次调用判成解题成功。
- 确认超时、进程报错或缺答源于实验环境后，才对同一批次加 `--retry`。只补这些中断，每个位置最多一次，单独写 `.retry.json`。正常交付不替换。连续三次异常先停下排查。

### 测试环境有哪些限制

每次创建一个新目录，结束后清理。项目指令按客户端分别放入 `CLAUDE.md`、`AGENTS.md` 或 `GEMINI.md`。检测到父目录指令或同名个人 Skill 时暂停，避免把现有设置误作实验效果。独立目录不能隔离客户端账号的全部默认设置。会话里使用其他技能、读不到文件或型号不符时要检查排除原因。

Claude 用当前会话的[钩子事件](https://code.claude.com/docs/en/hooks)读取实际档位，关闭自动记忆和会话保存。只开放读文件、使用技能，工具题再接一个受限的本地程序。它只接受题内脚本和规定的输入。日报支持在内存替换一行赋值，允许取字段、组成元组或拼字符串。其他等价修法如果被环境误拦截，保留答卷单独核查。客户端没有通用终端。

Gemini 使用沙箱和计划模式，Codex 使用只读沙箱和临时会话。两者的命令权限与 Claude 不同。不能核实实跑证据的工具题不合并统计。答卷即使经过路径过滤也需人工脱敏复核后才能引用，不能提交整个运行目录。
