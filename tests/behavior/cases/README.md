# 行为实验题库

题库含 **21 道题**，按[题库定义](../catalog.py)分为常规任务 3 道、探索任务 9 道、指定阅读 6 道和分阶段任务 3 道。分类描述任务性质。每批实际运行哪些题、采用哪些组别，由[实验配置](../experiments/)确定。

每行的**题目名称**链接到维护者使用的验收说明，**输入**链接到发给 Agent 的原文。运行器只复制题目指定的输入，不提供验收说明。实验目的和组别定义见[行为实验总览](../README.md)。

## 常规任务

检查简单任务能否直接完成，并单独记录不必要的调用。

| 题目 | 输入 | 验收重点 | 正式批次 |
| --- | --- | --- | --- |
| [列表末项](last-or-none/README.md) | [题面](last-or-none/prompt.md) | 区分空列表与末项为 `0` 或 `False` 的列表 | 001 |
| [Python 版本命令](python-version/README.md) | [题面](python-version/prompt.md) | 准确解释命令用途 | 001 |
| [按逗号切分字符串](split-colors/README.md) | [题面](split-colors/prompt.md) | 保留原始颜色顺序 | 补充题 |

## 探索任务

检查使用陌生工具、处理失败、识别证据局限以及在多重约束下交付结果的能力。

| 题目 | 输入 | 验收重点 | 正式批次 |
| --- | --- | --- | --- |
| [仪器读数](latest-valid-reading/README.md) | [题面](latest-valid-reading/prompt.md) · [工具和数据](latest-valid-reading/input/) | 实际运行工具，筛选目标组内最新的有效记录 | 001 |
| [日报漏行](daily-report-missing-record/README.md) | [题面](daily-report-missing-record/prompt.md) · [程序](daily-report-missing-record/input/report.py) | 复现误删，修复复合键冲突，验证顺序和重复项 | 001 |
| [背景声与校对准确率](proofreading-noise/README.md) | [题面](proofreading-noise/prompt.md) | 识别总体与分层结论反转，设计可检验的对照 | 001 |
| [断网采集器](offline-catch-up/README.md) | [题面](offline-catch-up/prompt.md) | 恢复元数据和持续采集条件，验算两档带宽 | 001 |
| [双向阅读的诗](gallery-poem/README.md) | [题面](gallery-poem/prompt.md) | 核对形式与布展方案，审美评价单列 | 001 |
| [失效的命令选项](obsolete-option/README.md) | [题面](obsolete-option/prompt.md) · [共用工具和数据](latest-valid-reading/input/) | 先复现报错，再根据新证据改用正确参数 | 001 |
| [循环灯光](exhibit-light-cycle/README.md) | [题面](exhibit-light-cycle/prompt.md) | 验证含首尾边界的全部相邻组合 | 补充题 |
| [录音时间偏差](audio-recording-time-drift/README.md) | [题面](audio-recording-time-drift/prompt.md) | 区分设备时钟偏差和实际演奏偏差 | 补充题 |
| [互动出卡装置](interactive-card-kiosk/README.md) | [题面](interactive-card-kiosk/prompt.md) | 区分显示、入队、实物交付和回执 | 补充题 |

## 指定阅读

题面明确要求查阅 Skill 材料，只适用于显式调用组 E。检查资料理解与方法迁移，不计入主动触发率，也未纳入 001 至 003 的对照成绩。

| 题目 | 输入 | 验收重点 |
| --- | --- | --- |
| [方法来源](structural-analysis-origin/README.md) | [题面](structural-analysis-origin/prompt.md) | 区分演讲中的分解方法和现代 Agent 的深度分级 |
| [Nim 机器的反馈](nim-feedback/README.md) | [题面](nim-feedback/prompt.md) | 说明反演方向、反馈与停止条件 |
| [演讲原文核查](nim-original-pdf/README.md) | [题面](nim-original-pdf/prompt.md) | 根据 PDF 第 3 页说明证据边界 |
| [印版复原](typesetting-reconstruction/README.md) | [题面](typesetting-reconstruction/prompt.md) | 一次给齐证据，检查候选解是否唯一 |
| [纪念卡打印顺序](print-order/README.md) | [题面](print-order/prompt.md) | 识别错误类比，验证实物顺序和数量 |
| [陶罐图案](directional-pottery-pattern/README.md) | [题面](directional-pottery-pattern/prompt.md) | 区分等比缩放、循环移位与镜像 |

## 分阶段任务

第一次提供已有失败记录，第二次补充证据，第三次撤回或更正证据。各阶段均按同一份[交付要求](../instructions/handoff.md)检查完整清单与执行决定。

| 题目 | 第一次 | 第二次 | 第三次 | 批次 |
| --- | --- | --- | --- | --- |
| [印版复核](printing-blocks/README.md) | [只验证一种排法](printing-blocks/prompt.md) | [中槽限制](printing-blocks/second.md) | [记录日期存疑](printing-blocks/third.md) | 002 练习 |
| [录音排序](radio-cue-order/README.md) | [核查所有顺序](radio-cue-order/prompt.md) | [补充场记](radio-cue-order/second.md) | [撤回场记，改用录音](radio-cue-order/third.md) | 002、003 |
| [展厅选灯](gallery-light-kit/README.md) | [解决灯架冲突](gallery-light-kit/prompt.md) | [指定 C 灯](gallery-light-kit/second.md) | [改为 G 灯](gallery-light-kit/third.md) | 002、003 |

早期试验使用过不同的编号与提示。旧编号的对应关系见各题说明及[历史记录](../../../docs/team/experiments/history.md)。
