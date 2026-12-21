# 加上 Shannon Thinking，Agent 会做得更好吗？

拿日报漏行来说。排序和刷新缓存都没用，Agent 改用两个字段一起去重，找回了一条记录。我们可以确认这次修复有效。可它没装 Skill 时也修好了同一个问题。仅凭一次成功，很难判断装上 Skill 有多大帮助。

所以我们会把同一个任务交给同一型号的 Agent 做好几次。有的会话装 Skill，有的只给一句普通提醒，有的保持原样。先看最后交付的东西，再看它读过哪些文件、做过哪些验证。把没有改善和变差的例子也留下来。

## 从哪里看起

- 想看当时到底测了什么，读[前两轮试验回顾](history.md)。
- 想直接看发给 Agent 的问题和每道题怎么判，打开[题库](../../../tests/behavior/README.md)。
- 想知道一个答案怎样算通过，读[比较和评分规则](methodology.md)。
- 想知道三个客户端哪些事件可以核实，读[十次环境预检](000-client-check/report.md)。
- 想看五组的实际差别，读[首轮 Sonnet Low 报告](001-sonnet-low/report.md)。也可以先看[试验前的判定规则](001-sonnet-low/plan.md)和[无 Skill 预试](001-sonnet-low/pilot.md)。

## 谁会读到哪些内容

| 读者 | 能看到什么 |
| --- | --- |
| 做题的 Agent | 当前题面、该题的输入文件、所在组允许使用的指令与 Skill。看不到评分答案和其他会话 |
| 看结果的人 | 实验报告、匿名答卷样例、失败原因和足以复核结论的统计 |
| 维护者 | 题库、评分程序、客户端调用方式、各组实际设置和复跑步骤 |
| 安装 Skill 的用户 | 核心 Skill 和参考资料。实验程序、题库和报告都不进入安装包 |

## 计划怎样落地

[规划 Issue #4](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/4) 只定义实验办法。后续工作按以下边界拆分，进度统一看 GitHub Issues 和 Projects。

1. **先把题目和答案分开。** 将旧记录中的不同题目逐一命名，区分演示题、常规题和正式比较用的题。每道题都能单独读懂。给判分程序喂入一份正确答案和容易混过去的错误答案，确认它分得清。
2. **再让不同客户端做同一套题。** 从一个干净的临时项目开始，分别验证 Claude Code、Codex CLI 和 Antigravity CLI。先用模拟的客户端输出在离线测试中检查，再做小规模真实试跑。默认 CI 不调用模型。
3. **先测原始能力，再比较五组。** 在看成绩前固定题面、评分和次数。按题报告成功、失败和无效运行，附上可以重新执行的配置与版本。结果不足时明确写出原因。
4. **单独研究失败恢复和提示词写法。** 给不同组相同的失败记录或追加证据。对照指令式、提问式和两者结合的版本，最后拿没参与改写的新题验证。

## 到哪里找文件

| 路径 | 负责的内容 |
| --- | --- |
| `tests/package/` | 分发是否完整。安装、更新与卸载的检查随安装器另加 |
| `tests/behavior/cases/<题名>/` | 一道题的说明、发给 Agent 的原话、输入资料和验收办法 |
| `tests/behavior/agents/`、`run.py` | 启动新的客户端会话，记录实际读到的资料和最终交付 |
| `tests/behavior/instructions/`、`experiments/` | 可复用的分组指令和机器可读的运行设置 |
| `tests/behavior/evaluation/` | 客观条件检查和会话汇总。评阅方法见上面的比较规则 |
| `docs/team/experiments/<编号和名称>/` | 运行前的 plan.md、运行后的 report.md 和可公开复核的汇总数据 |
| `tests/behavior/runs/` | 本机临时产物。排除在 Git 和分发包之外 |

完整题面只在题库维护。实验报告用题名和版本指向当时的题目，避免后来改题影响旧结论。安装体验由[规划 Issue #1](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1)负责。
