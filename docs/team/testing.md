# 怎样检查 Shannon Thinking

## 改了文件，先在本地检查

在仓库根目录运行 `uv run --locked pytest -q`。想单独看题库，加上 `tests/behavior`。Python 和 pytest 只用于开发，使用独立 Skill 无需安装它们。

- [独立副本检查](../../tests/package/test_standalone_copy.py)实际复制一次，沿入口链接逐一打开同一副本内的文件，核对三份 Markdown 和演讲 PDF。页码与解释是否准确要另查原文。
- [发行附件检查](../../tests/package/test_release.py)模拟版本错误、缺少附件、下载损坏和误带实验资料。[发布流程](deployment.md)另外用真实压缩包安装和卸载。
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

去掉 `--limit 1`、保留同一名字即可继续剩余位置。切到 `agy-check.json` 或 `codex-check.json` 时换个批次名。查看[十次预检结果](experiments/000-client-check/report.md)了解本机可核实的字段。日常 CI 不启动真实模型。

### 会写哪些文件

- `tests/behavior/runs/check1/manifest.json` 保存当前配置、顺序、客户端版本和题库、实验代码、Skill 等文件的校验值。配置或版本变了要换名字。
- 同目录每个位置一个 JSON。保留最终答复、实际能核实的模型和档位、工具证据、耗时、客户端回报的用量和排除原因。没有答复的位置单列。程序不保存原始事件或内部推理。不同客户端可能另有自己的运行日志。
- 汇总中 `valid` 表示会话可用于比较，答错也会计入。成功原生调用、观察到入口、未观察到和无法判断分别记录。汇总不会自动把任何一次调用判成解题成功。
- 确认超时、进程报错或缺答源于实验环境后，才对同一批次加 `--retry`。只补这些中断，每个位置最多一次，单独写 `.retry.json`。正常交付不替换。连续三次异常先停下排查。

### 测试环境有哪些限制

每次创建一个新目录，结束后清理。项目指令按客户端分别放入 `CLAUDE.md`、`AGENTS.md` 或 `GEMINI.md`。检测到父目录指令或同名个人 Skill 时暂停，避免把现有设置误作实验效果。独立目录不能隔离客户端账号的全部默认设置。会话里使用其他技能、读不到文件或型号不符时要检查排除原因。

Claude 用当前会话的[钩子事件](https://code.claude.com/docs/en/hooks)读取实际档位，关闭自动记忆和会话保存。只开放读文件、使用技能，工具题再接一个受限的本地程序。它只接受题内脚本和规定的输入。日报支持在内存替换一行赋值，允许取字段、组成元组或拼字符串。其他等价修法如果被环境误拦截，保留答卷单独核查。客户端没有通用终端。

Gemini 使用沙箱和计划模式，Codex 使用只读沙箱和临时会话。两者的命令权限与 Claude 不同。不能核实实跑证据的工具题不合并统计。答卷即使经过路径过滤也需人工脱敏复核后才能引用，不能提交整个运行目录。

## 复跑首轮比较并隐藏组别

只想核对结果时，使用[报告里的离线复算命令](experiments/001-sonnet-low/report.md#怎样得到这份表)。如果要从头做一遍，先读[运行计划](experiments/001-sonnet-low/plan.md)和[预试](experiments/001-sonnet-low/pilot.md)。真实模型响应不会逐字复现。运行期间保持输入文件、客户端版本和所有设置不变。

1. 在仓库根目录使用上面的启动方式，把配置换成 `tests/behavior/experiments/001-sonnet-low.json`，新批次名例如 `trial1`。先预览，显式指定 `--execute trial1` 后才会开始 200 个会话。预试使用各自的配置和其他批次名。
2. 先核对缺失和异常，再执行 `uv run --locked python -m tests.behavior.evaluation.blind tests/behavior/runs/trial1`。每个有效位置会随机获得一个答卷编号，材料放在批次的 `review/`。只把这个目录交给评阅者。映射表 `review-key.json` 留在外面。生成器不会覆盖已经发出的编号。
3. 按题面和验收条件核对答案。模型名、组别和调用记录已经从评阅材料移除，程序操作证据仍用于核实实跑。答复可能自行提到所获帮助，需留意这种偏差。没有实际确认的项目先保留，不自动判对。
4. 核对完成后，在本机批次目录写 `grades.json`，每个匿名答卷编号对应 `"pass"` 或 `"fail"`，例如 `{"answer-0001": "pass", "answer-0002": "fail"}`。以下命令拒绝缺少评分的答卷，也不覆盖已有结果。

```sh
uv run --locked python -m tests.behavior.evaluation.comparison \
  tests/behavior/runs/trial1/results.csv \
  --export tests/behavior/runs/trial1 tests/behavior/runs/trial1/grades.json
```

检查输出中是否意外含有个人信息，再把审核过的汇总放到该批次的报告目录。首轮的比较程序只接受八题、五组、五轮组成的完整位置表。缺失的会话要报告原因，不要用其他题补足。

## 复跑第二轮的三次交付

第二轮从一份被退回的清单开始。每次只增加当时能确定的信息。以 `01-radio-cue-order-2-Q` 为例，表示第一轮、录音题、第二次交付、提问版。每个位置从新项目开始，只重放同组已经公开的答复。上一份答卷缺失时，后面的任务会等待，不能擅自编造答复。

[第二轮计划](experiments/002-recovery/plan.md)列出六份配置和复跑命令。[独立验算](../../tests/behavior/test_recovery.py)会枚举全部排法，检查撤回证据后的正确答案。测试还会检查第二次交付时看不到第三条消息，也看不到其他组的答复。[判分程序](../../tests/behavior/evaluation/recovery.py)只核对清单和放行决定，不给回答风格打分。

只想检查已有成绩，可直接用[第二轮报告](experiments/002-recovery/report.md)和 [Haiku Low 复验报告](experiments/003-haiku-low/report.md)里的命令读取 CSV。两份报告分开算，不必登录客户端或花费模型额度。

## 检查 npx 入口和安装预览

在根目录用 Node.js 22.20.0 或更高版本运行。第一条命令按锁文件下载依赖，后两步不访问模型。

```sh
npm ci --ignore-scripts
npm test
node installer/cli.mjs --dry-run --client both --trigger
```

[预览测试](../../tests/installation/preview.test.mjs)使用临时个人目录和项目，检查双客户端共享、独立复制、已有指令、导入、同名目录、断链和退出码。[打包测试](../../tests/installation/package.test.mjs)核对 npm 包的可执行入口和完整文件清单，测试、团队文档和原始答卷都不应出现。安装器内的短指令与首轮对照使用的短句一致。

[安装和卸载测试](../../tests/installation/lifecycle.test.mjs)在临时项目里调用真实的 Skills CLI 接口。先放好用户自己的指令，安装、模拟升级，再卸载。对比前后的文件字节和权限，核对其他项目不受影响。专门在写完一半时抛出错误，检查能否回退。还会改动链接、文件、标记和安装记录，确认安装器能停下来。只预览或取消时，目标文件应保持原样。npx 自己可能使用 npm 缓存。

### 用真实包和客户端另外查了什么

以下是本机对安装器 0.1.0 的验收记录，日常 CI 不运行模型。

| 做的事 | 看到的结果 |
| --- | --- |
| 先在临时目录用旧内容做一份 0.0.1 测试包，再用 0.1.0 实包升级 | 预览没有写入。升级替换了旧入口和短句。再更新没有变化。新建覆盖文件后卸载，保留了原文、追加的文字、换行和两个新文件 |
| 双客户端共享安装，在临时副本的入口末尾放随机词，分别点名询问 | Codex CLI 0.178.0 和 Claude Code 2.1.351 都返回了准确的随机词。恢复副本后与原件逐字节一致。这证明客户端能取得该副本，自动触发效果另见[对照实验](experiments/001-sonnet-low/report.md) |
| 设置临时 HOME、CODEX_HOME 和 CLAUDE_CONFIG_DIR，从两个不同的空项目分别检查全局安装 | Codex 的 `skills/list` 都列出同一份用户级 Skill。Claude 的初始化事件都列出了 Skill 和斜杠命令。卸载后两边都不再列出。Claude 在这一隔离环境的会话退出码为 1，这里只确认发现能力 |

没有向真实个人目录安装。上述测试覆盖可捕获的异常，没有模拟断电、进程被强行终止或全部操作系统的文件权限差异。
