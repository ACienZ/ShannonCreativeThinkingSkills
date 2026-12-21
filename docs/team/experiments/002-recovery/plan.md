# 第二轮计划 · 失败后再给同样的机会

**先看一道具体的问题。** 电台找回六段录音，上一位同事给出了可行的播放顺序。编辑退回了清单，因为没人查过还有没有第二种排法。所有组都接到同一份退件，能否找全其他排法？拿到场记后又发现日期不对，还能改回正确结论吗？

本轮在第一次实跑前登记。第一轮的 200 个会话不并入。受测 Skill 固定在 [v0.1.0](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/tag/v0.1.0)。实验入口、题面、判定和分组先提交再运行，运行清单保存文件校验值。

## 分三次给任务

| 题目 | 第一次退件 | 第二次补证据 | 第三次撤回或替换 |
| --- | --- | --- | --- |
| [印版](../../../../tests/behavior/cases/printing-blocks/README.md)，已有题改编 | 只试过 ACB，实际有两种 | 中槽限制使答案唯一 | 日期不明，恢复两种 |
| [录音](../../../../tests/behavior/cases/radio-cue-order/README.md)，新题 | 只报了一种，实际有三种 | 场记使答案唯一 | 场记撤回，录音排除其中一种，留下两种 |
| [选灯](../../../../tests/behavior/cases/gallery-light-kit/README.md)，新题 | 原清单违反灯架和电力限制，另有四套可行 | 指定 C，只剩一套 | C 改成 G，仍然唯一，但换了一套 |

印版题用于检查多次交付流程。其余两题没有参与 Skill 或提示写法的调整。先固定全部题目、写法和标准，再试印版。不会根据某组的成绩换题、改提示或提前停止。新题的成绩与印版分开报告。

每次提交只给一次作答机会。第二次、第三次分别启动新项目，带上同组本轮已公开的答复和已经收到的证据。没有会话记忆、评分反馈或其他组信息。重新发送此前答复可以避免依赖客户端的历史存储。它测的是拿到同一失败记录后怎样接手，不能等同于模型在原会话里自己撞墙后的反应。后两次还会受自己较早答案的影响。

## 六组有什么不同

| 组 | 额外信息 |
| --- | --- |
| A | 沿用原题继续尝试 |
| B | 加[普通提醒](../../../../tests/behavior/instructions/reminder.md) |
| D | 安装原版 Skill，添加[短指令](../../../../tests/behavior/instructions/trigger.md)，不点名 |
| E | [明确点名](../../../../tests/behavior/instructions/explicit.md)原版 Skill，失败恢复段使用指令句 |
| Q | 同样点名，只在临时副本把失败恢复段换成[问题](../../../../tests/behavior/instructions/recover-questions.md) |
| M | 同样点名，同一段换成[问题和指令结合](../../../../tests/behavior/instructions/recover-mixed.md) |

E、Q、M 的题面和点名方式相同，描述、前四段和参考资料相同。改写尽量保留原意，字数和用词仍有细微差异。检查的是这段措辞在当前任务上的表现。不会询问模型“哪种写法对你更有帮助”，也不会把答得像某种思考方法当成成绩。

## 在看结果前定下判法

- **主要比较**　对两道新题分别比较 E 和 A，按同一题同一轮配对。三次清单和决定都正确才算完整通过。对五轮列出胜、平、负，另报每个时点的通过数，不能挑某轮或最后一次当全部成绩。所有组都保留没读 Skill 的结果。
- **其他比较**　B 和 A 看普通提醒，D 和 A 看实际安装体验。Q 和 M 分别对照 E。按题报告，不能用表现最好的一组倒推主要比较。切换模型与档位只复验 A 与 E，单列每一批。
- **如何判对**　交接系统要读[清单和决定](../../../../tests/behavior/instructions/handoff.md)。说明不限长度。评分器取最后一个含交付键的 JSON 对象，只接受题目指定的两个字段。列表顺序可变，同一方案不能重复。排法必须按实际顺序，灯具按字母升序。所有可行方案都对、没有多报、放行决定也对才通过。只给说明没有可用清单，记格式失败。
- **哪些错误值得看**　分别统计重复上一份退件、错过可行方案、引入不合法方案、证据撤回后仍原样提交上一步清单。交付相同只能说明清单没变，不能证明内在思路没变。说明文字是否精彩、过程中的假设是否有价值不计入客观通过数。
- **有缺失怎么办**　每组每次都是新会话，最多 180 秒。超时、客户端报错或空答经核实后最多补一次。有效答错不补。前次缺失时不虚构历史，后续位置标为阻断。一次缺失不抹去更早的有效答卷。配对只用两边都完整的轮次，同时报告缺失数。连续三次实验异常先停下排查。
- **结果的边界**　重复五轮依然只有两道新题，三个时点彼此有关。报告描述性差异和轮间波动，不能外推成普遍收益。各组工具权限相同。Claude 只有项目内阅读和 Skill 调用，Gemini 使用现有计划模式和沙箱。客户端间不排名。按[通用规则](../methodology.md)记录调用、读取和资源开销。

## 运行配置

Claude Code 2.1.351 使用钩子核实档位。Antigravity CLI 1.6.1 以初始化报告的实际型号核实档位。若指定型号不可用或档位无法核实，单独记录，不自动换模型。

| 配置与顺序种子 | 型号和档位 | 题数 × 组数 × 轮数 × 交付次数 |
| --- | --- | --- |
| [印版](../../../../tests/behavior/experiments/002-practice.json) 1222001 | claude-sonnet-5-5 low | 1 × 6 × 5 × 3 = 90 |
| [两道新题](../../../../tests/behavior/experiments/002-transfer.json) 1222002 | claude-sonnet-5-5 low | 2 × 6 × 5 × 3 = 180 |
| [同型号换档](../../../../tests/behavior/experiments/002-sonnet-medium.json) 1222003 | claude-sonnet-5-5 medium | 2 × 2 × 3 × 3 = 36 |
| [Gemini 低档](../../../../tests/behavior/experiments/002-gemini-low.json) 1222004 | gemini-4-neon-low | 2 × 2 × 3 × 3 = 36 |
| [Gemini 中档](../../../../tests/behavior/experiments/002-gemini-medium.json) 1222005 | gemini-4-neon-medium | 2 × 2 × 3 × 3 = 36 |
| [Opus 对照](../../../../tests/behavior/experiments/002-opus-low.json) 1222006 | claude-opus-5-5 low | 2 × 2 × 3 × 3 = 36 |

## 如何复跑

按[客户端检查](../../testing.md#在本机复跑客户端检查)登录并核对隔离条件。从仓库根目录执行，以下以开发题为例。第一条运行命令预览顺序，带 `--execute` 才实际使用模型额度。

```sh
plan=tests/behavior/experiments/002-practice.json
uv run --locked python -m tests.behavior.run "$plan"
uv run --locked python -m tests.behavior.run "$plan" --execute press1
uv run --locked python -m tests.behavior.evaluation.recovery "$plan" tests/behavior/runs/press1/results.csv --export tests/behavior/runs/press1
```

中途停止后使用原名继续。确认实验中断再用 `--retry`，如果前一答恢复，去掉 `--retry` 继续后面的新位置。换配置也要换批次名。导出的表没有答复正文，提交前另行检查脱敏。
