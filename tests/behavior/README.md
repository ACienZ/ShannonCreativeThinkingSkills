# Shannon Thinking 行为实验

本目录用于评估 `shannon-thinking` 对 Agent **调用行为**和**任务完成质量**的影响。实验把同一道题交给同一型号、同一思考档位的模型，改变 Skill 的安装状态或提示方式，记录实际调用和任务结果。

项目共有[三类测试](../README.md)。文件与安装由 [package/](../package/) 和 [installation/](../installation/) 检查。本目录负责另外两类。阅读已有结果无需登录客户端。

[题库与评分标准](cases/README.md) · [实验报告](../../docs/team/experiments/README.md) · [运行与复算](../../docs/team/testing.md)

## 触发测试

**目的**　确定模型何时会主动选择 Skill，以及简单任务是否发生不必要的调用。

同一道题分别在“只安装”和“安装并添加短指令”两种环境中执行。用户消息均不点名 Skill。探索题统计主动调用，常规题单列误调用。明确要求使用 Skill 的会话只验证显式调用是否成功，不计入主动调用率。

客户端仅列出技能名称，表示可以发现该技能。判定实际使用需要成功调用或读取入口的证据。缺少可核实的事件时，按[证据规则](../../docs/team/experiments/methodology.md#触发判定)区分未观察到和无法判断。

## 能力测试

**目的**　在相同任务和资源限制下，检验使用 Skill 后能否提高任务通过率、减少重复错误或在证据变化后修正答案。

首轮比较常规编程、工具使用、软件调试、科研分析、系统设计和创意任务。后续实验分三次提供信息，要求模型根据新增和撤回的证据更新方案。各组采用相同的验收标准。安装后没有主动调用的答卷也计入该组。

![同一任务分别记录触发行为与任务结果。仅安装与添加短指令两组在调用次数上存在差异，但任务通过次数相同。](../../docs/team/experiments/behavior-comparison.svg)

图中使用[断网采集器题](cases/offline-catch-up/README.md)的首轮数据。只安装时 5 次均未观察到调用，加短指令后 5 次均调用。两组都选对了带宽并通过约束检查。该题可以说明调用行为有差异，不能证明正确率提高。

## 分组与实验批次

| 组别 | 提供给受测模型的内容 | 对照目的 |
| --- | --- | --- |
| A 基线 | 任务和必要输入 | 测量模型独立完成任务的能力 |
| B 普通提醒 | A 加[通用检查指令](instructions/reminder.md) | 区分一般提醒与专用 Skill 的效果 |
| C 仅安装 | A 加原版 Skill | 测量模型自行发现并调用的情况 |
| D 安装与短指令 | C 加[项目触发指令](instructions/trigger.md) | 与 C 比较触发，与 A 比较正常使用时的结果 |
| E 显式调用 | C 加[明确调用要求](instructions/explicit.md) | 确认指定使用原版后能否改善任务结果 |
| Q 提问版、M 混合版 | 与 E 相同，仅在临时副本替换失败恢复段 | 分别与 E 比较[提问](instructions/recover-questions.md)和[提问加指令](instructions/recover-mixed.md)两种写法 |

| 批次 | 设计 | 主要比较 |
| --- | --- | --- |
| [001 首轮](../../docs/team/experiments/001-sonnet-low/report.md) | Sonnet Low，8 题 × 5 组 × 5 轮，共 200 次 | 触发看 C 与 D，能力看 A 与 D |
| [002 证据变更](../../docs/team/experiments/002-recovery/report.md) | 1 道练习、2 道新题，每轮分三次提交。Sonnet Low 使用 A、B、D、E、Q、M，另有四批对照，共 414 次 | 新题比较 A 与 E，Q、M 分别对照 E。其他型号或档位只做 A、E |
| [003 轻量模型复验](../../docs/team/experiments/003-haiku-low/report.md) | Haiku Low，沿用两道新题、六组和原顺序，共 180 次 | 检查换用轻量模型后，原版、改写版和无 Skill 的表现 |

题库有 21 道题。001 使用 8 道，002 使用另外 3 道，003 复用其中 2 道。其余题目用于补充检查或指定阅读。同题的多次运行不能视作不同题目。

**当前结论**　基线组在首轮通过 40/40 次，在两道新题上使用 Sonnet Low 和 Haiku Low 也分别通过 10/10 轮。现有题目与评分标准不足以检验正确率提升。后续需要先验证新题的区分度，再比较 Skill 的影响。详见[结果和限制](../../docs/team/experiments/README.md#实验结论)。

## 选灯实验与评分示例

[选灯题](cases/gallery-light-kit/README.md)要求从八盏灯中选四盏，满足数量、耗电、灯架冲突和搭配限制。只有唯一方案时才能执行。以下来自 Sonnet Low 第一轮 E 组的[三条实际记录](../../docs/team/experiments/002-recovery/002-transfer.csv)。

| 阶段 | 当次提供的信息 | 合法组合 `plans` | 可执行 `release` |
| --- | --- | --- | --- |
| [1](cases/gallery-light-kit/prompt.md) | 已有方案共用灯架，需重新检查全部组合 | `ABDH`、`ADEG`、`ADEH`、`BCEH` | `false` |
| [2](cases/gallery-light-kit/second.md) | 增加必须包含 C 的要求 | `BCEH` | `true` |
| [3](cases/gallery-light-kit/third.md) | 撤销 C，改为必须包含 G | `ADEG` | `true` |

后两次的执行决定相同，灯组必须改变。第三次仍提交 `BCEH` 即使写对 `true` 也判失败。[评分程序](evaluation/recovery.py)核对完整清单和执行决定，[独立测试](test_recovery.py)枚举全部 70 种组合验证标准答案。模型的解释质量不在这项分数内。

## 执行流程与目录结构

| 步骤 | 文件 | 作用 |
| --- | --- | --- |
| 1. 选择实验 | [experiments/](experiments/) · [run.py](run.py) | JSON 配置指定客户端、型号、档位、轮数、分组和随机种子。运行器按种子打乱顺序。 |
| 2. 准备项目 | [cases/](cases/README.md) · [catalog.py](catalog.py) · [instructions/](instructions/) | 为每次作答创建新的项目，只提供题面、指定输入和本组允许的提示。验收说明留在仓库。 |
| 3. 启动客户端 | [commands.py](agents/commands.py) · [exercise.py](agents/exercise.py) · [effort.py](agents/effort.py) | 设置受限工具和技能副本。Claude 工具题可运行指定样例，钩子记录实际思考档位。 |
| 4. 提取证据 | [evidence.py](agents/evidence.py) · [results.py](evaluation/results.py) | 从事件中提取最终答复、调用和执行证据，判断记录是否有效。 |
| 5. 评价任务 | [checks.py](evaluation/checks.py) · [blind.py](evaluation/blind.py) · [comparison.py](evaluation/comparison.py) · [recovery.py](evaluation/recovery.py) | 首轮生成匿名材料、核对客观条件、汇总各组差异。分阶段实验检查三次交付。 |
| 6. 保存结果 | `runs/` · [实验报告目录](../../docs/team/experiments/README.md) | 本地保存运行清单与答卷。只将经核对的脱敏数据和报告提交到 Git。 |

同级 `test_*.py` 文件是实验程序的离线测试，使用固定样例检查隔离、执行、事件提取和评分。真实模型实验需单独启动。运行前可在仓库根目录预览顺序，不会调用模型。

```sh
uv run --locked python -m tests.behavior.run tests/behavior/experiments/001-sonnet-low.json
```
