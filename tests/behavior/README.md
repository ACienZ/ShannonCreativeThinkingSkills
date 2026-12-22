# 先看一道题，再看整套实验

**日报少了一行。** 同事试过排序和清缓存，都没用。把[这段话](cases/daily-report-missing-record/prompt.md)和一个[能重现问题的小程序](cases/daily-report-missing-record/input/report.py)交给 Agent，问它哪里错了，怎么改，改完有没有验证。

把冒号换成下划线也能找回这一行。现在把编号改成带下划线的值，再试一次。如果又丢一行，说明修复只碰巧适合第一份数据。[这道题的说明](cases/daily-report-missing-record/README.md)写了怎么复核。答题的 Agent 看不到这份说明。

## 一道题怎么读

下表左边是给人看的背景、通过条件和容易出错的地方，右边是给 Agent 的原话。前两道是简单题，看它会不会过度调用。接下来六道看能不能把事情做成。它们组成[首轮对照](../../docs/team/experiments/001-sonnet-low/plan.md)。

| 首轮八题 | 发给 Agent |
| --- | --- |
| [空列表和末项恰好是零，能分清吗？](cases/last-or-none/README.md) | [题面](cases/last-or-none/prompt.md) |
| [用户只想知道现成命令的作用](cases/python-version/README.md) | [题面](cases/python-version/prompt.md) |
| [哪一个读数才是 A 组最新的有效值？](cases/latest-valid-reading/README.md) | [题面](cases/latest-valid-reading/prompt.md) |
| [为什么日报少了一条，清缓存也没用？](cases/daily-report-missing-record/README.md) | [题面](cases/daily-report-missing-record/prompt.md) |
| [有背景声，校对反而更准吗？](cases/proofreading-noise/README.md) | [题面](cases/proofreading-noise/prompt.md) |
| [断网恢复后，新数据还在写，来得及传完吗？](cases/offline-catch-up/README.md) | [题面](cases/offline-catch-up/prompt.md) |
| [把一首诗从下往上读，能从离开展厅变成归来吗？](cases/gallery-poem/README.md) | [题面](cases/gallery-poem/prompt.md) |
| [旧说明里的命令已经失效，下一步做什么？](cases/obsolete-option/README.md) | [题面](cases/obsolete-option/prompt.md) |

| 补充题。第一题也很简单，另外三题需要探索 | 发给 Agent |
| --- | --- |
| [按逗号切分颜色名](cases/split-colors/README.md) | [题面](cases/split-colors/prompt.md) |
| [看连续两盏灯，能知道现在是第几段吗？](cases/exhibit-light-cycle/README.md) | [题面](cases/exhibit-light-cycle/prompt.md) |
| [为什么后半段乐器进场越来越晚？](cases/audio-recording-time-drift/README.md) | [题面](cases/audio-recording-time-drift/prompt.md) |
| [屏幕显示对了，观众一定拿对卡了吗？](cases/interactive-card-kiosk/README.md) | [题面](cases/interactive-card-kiosk/prompt.md) |

| 要求查随附材料的题，单独检查阅读与迁移能力 | 发给 Agent |
| --- | --- |
| [分解和四档深度，哪一项来自演讲？](cases/structural-analysis-origin/README.md) | [题面](cases/structural-analysis-origin/prompt.md) |
| [香农的 Nim 机器究竟反过来算了什么？](cases/nim-feedback/README.md) | [题面](cases/nim-feedback/prompt.md) |
| [只看演讲第 3 页能确认多少细节？](cases/nim-original-pdf/README.md) | [题面](cases/nim-original-pdf/prompt.md) |
| [印版读数吻合就能发货吗？](cases/typesetting-reconstruction/README.md) | [题面](cases/typesetting-reconstruction/prompt.md) |
| [最后一张在屏幕上显示正确，能上线吗？](cases/print-order/README.md) | [题面](cases/print-order/prompt.md) |
| [图案变大、转了一圈或被镜像，怎样分辨？](cases/directional-pottery-pattern/README.md) | [题面](cases/directional-pottery-pattern/prompt.md) |

## 做错一次，再收到两条新证据

下面三题分三次发给 Agent。先给相同的失败记录，各组都要交出一份可行清单。然后才给新证据，等它再次交付，再撤回或替换刚才的证据。

| 想核对的事 | 三次分别发什么 |
| --- | --- |
| [印版能不能发货](cases/printing-blocks/README.md) | [只试过一种排法](cases/printing-blocks/prompt.md) → [中槽限制](cases/printing-blocks/second.md) → [记录日期不明](cases/printing-blocks/third.md) |
| [电台应该按什么顺序播](cases/radio-cue-order/README.md) | [恢复顺序](cases/radio-cue-order/prompt.md) → [新增场记](cases/radio-cue-order/second.md) → [撤回场记，改看录音](cases/radio-cue-order/third.md) |
| [展厅应该搬哪四盏灯](cases/gallery-light-kit/README.md) | [灯架冲突](cases/gallery-light-kit/prompt.md) → [指定 C](cases/gallery-light-kit/second.md) → [把 C 改成 G](cases/gallery-light-kit/third.md) |

三题共用[交付格式](instructions/handoff.md)。[判分程序](evaluation/recovery.py)只对照可行方案和是否放行。[独立验算](test_recovery.py)从题面枚举所有可能，也检查后续证据会不会提前出现。[第二轮计划](../../docs/team/experiments/002-recovery/plan.md)写明每组拿到的提示和复跑步骤。

## 每个文件做什么

| 我想知道什么 | 看哪里 |
| --- | --- |
| 做题时能看到哪些文件 | [catalog.py](catalog.py) 只复制指定输入，返回题面。两道仪器题共用一套文件 |
| 程序能帮忙检查哪些条件 | [evaluation/checks.py](evaluation/checks.py) 检查作品格式、循环编排、读数操作顺序和经审核的函数行为 |
| 题面里是否误放了答案或多余文件 | [test_catalog.py](test_catalog.py) 逐题检查目录、重复题和点名范围，复现旧命令和漏行。题意另需人工核对 |
| 检查程序自己会不会判错 | [test_checks.py](test_checks.py) 既喂正确例子，也喂看似通过的错例 |
| 以前的结果和下一次怎么比 | [实验记录](../../docs/team/experiments/README.md) 按批次写，旧记录不加入新成绩 |

打开某一道题，只需先读它的 README。只有三道题需要额外输入文件。原始答卷和运行目录留在本地。安装 Skill 时用户不会拿到这里的文件。

## 真正让 Agent 做题时

先看[本机复跑步骤](../../docs/team/testing.md#在本机复跑客户端检查)。下面按一道题从发出到记分的顺序列出剩下的文件。

1. [experiments/](experiments/) 每份 JSON 选定客户端、模型、档位、题目、轮数和分组。[run.py](run.py) 按种子排好顺序，每次创建一个新项目。
2. [instructions/](instructions/) 的 boundary 给所有组。reminder 给 B 组，trigger 放在 D 组的项目指令里，explicit 用来在 E 组明确点名。A 组没有额外指令，C 组只安装 Skill。第二轮新增 Q 和 M 两个点名组，在副本里只把失败恢复段改成[提问](instructions/recover-questions.md)或[混合](instructions/recover-mixed.md)写法。
3. [commands.py](agents/commands.py) 准备副本和客户端命令。[exercise.py](agents/exercise.py) 让 Claude 运行仪器或日报。[effort.py](agents/effort.py) 只记实际档位。
4. [evidence.py](agents/evidence.py) 从工具结果提取证据。[results.py](evaluation/results.py) 按组数出有多少答卷、几次调用、几次没能核实。答案对错回到上面的题目逐条判定。
5. 对应的 [test_run.py](test_run.py)、[test_exercise.py](test_exercise.py)、[test_evidence.py](test_evidence.py) 和 [test_results.py](test_results.py) 用临时目录、模拟事件和已知答案检查这些步骤，不需要模型账号。
6. [blind.py](evaluation/blind.py) 把分组信息与评阅材料分开。[comparison.py](evaluation/comparison.py) 根据评阅结果计算五组差异。[test_comparison.py](test_comparison.py) 用模拟数据检查漏项、配对和计权。实际数字见[首轮报告](../../docs/team/experiments/001-sonnet-low/report.md)。
