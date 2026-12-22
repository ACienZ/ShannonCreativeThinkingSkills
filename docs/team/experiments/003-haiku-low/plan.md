# 补充计划 · Haiku Low 复验

[运行前登记版本](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/e20c63ca720710b64b90fce4320b1646d2d45e0a/docs/team/experiments/003-haiku-low/plan.md)

实验 002 中，Sonnet Low 的六组共 180 次交付全部达标。本次追加复验只更换受测型号，观察 Haiku Low 在相同条件下的表现。

## 哪些条件不变

- 逐字复用[录音](../../../../tests/behavior/cases/radio-cue-order/README.md)和[选灯](../../../../tests/behavior/cases/gallery-light-kit/README.md)两题、三次交付、六组提示、限制和判分。沿用 [002 的方案](../002-recovery/plan.md)和当时的代码。题目已经做过，这里只检验换模型后的差异。
- 复用相同顺序种子 1222002，每题每组五轮，每轮三次交付，共 180 个位置。严格沿用[原配置](../../../../tests/behavior/experiments/002-transfer.json)，[本批配置](../../../../tests/behavior/experiments/003-haiku-low.json)只改模型 ID。每个会话使用新的项目，各组答卷相互隔离。
- 使用 Claude Code 的 [Low 档](https://code.claude.com/docs/en/model-config#effort-levels)，核实实际模型为 `claude-haiku-5-5` 和档位为 `low`。如果不可用就记录限制，不自动替换型号。连续三次实验异常先停下核查。

## 怎样读结果

先看每道题三次全部正确的轮数。把点名原版 E 与无 Skill 的 A 同轮配对，逐题数胜、平、负。再看普通提醒 B、短指令 D 和两种写法 Q、M。分别核对遗漏、误报、是否该放行、格式错误和撤回证据后没有更新的交付。完整说明的质量不由清单分决定。

只在这个型号内部解释差异。不会把 180 次都当成不同的题，也不会并入 002 的 414 个位置。不论结果如何，都完整报告本批，不再依照分数换模型。

## 复跑

按[第二轮运行方法](../002-recovery/plan.md#如何复跑)，将配置换为 `tests/behavior/experiments/003-haiku-low.json`，另取新的批次名。
