# 测试与实验运行指南

项目有三类测试。**文件与安装**检查交付是否可靠，**触发**检查 Agent 是否选择 Skill，**能力**比较最终任务结果。后两类共享真实客户端记录，分别计分。

| 目标 | 入口 | 是否调用真实模型 |
| --- | --- | --- |
| 验证发行包、安装器和实验程序 | [本地检查](#本地检查) | 否 |
| 检查现有触发率、通过率与清单 | [离线复算](#离线复算) | 否 |
| 评估一个新问题 | [单题能力评测](#单题能力评测) | 是，先运行无 Skill 筛选 |
| 验证实际调用或重新采集答卷 | [真实客户端实验](#真实客户端实验) | 是，需要客户端账号和额度 |

[实验分组](../../tests/behavior/README.md) · [题库与验收依据](../../tests/behavior/cases/README.md) · [报告及结论](experiments/README.md)

## 本地检查

在仓库根目录执行。Python 版本见 [.python-version](../../.python-version)，依赖由 uv 管理。安装器测试要求 Node.js 22.20.0 或更高版本及 npm。首次准备依赖可能需要联网。

```sh
uv run --locked pytest -q
npm ci --ignore-scripts
npm test
```

### 文件与安装测试

| 范围 | 自动检查 |
| --- | --- |
| [独立 Skill](../../tests/package/test_standalone_copy.py) | 单独复制目录，核对四个文件和内部引用。原文页码及解释准确性另行查证。 |
| [发行附件](../../tests/package/test_release.py)和[npm 包](../../tests/installation/package.test.mjs) | 版本、可执行入口、文件清单和校验值。排除测试、维护文档及答卷。 |
| [预览](../../tests/installation/preview.test.mjs) | 项目级与用户级目标、双客户端共享、独立复制、指令导入、路径冲突与取消。 |
| [安装生命周期](../../tests/installation/lifecycle.test.mjs) | 临时目录中使用 Skills CLI，安装、更新、卸载，检查手动修改保护、写入失败回退和其他项目不受影响。 |

可通过 `node installer/cli.mjs --dry-run --client both --trigger` 核对路径和触发指令。发行附件的真实安装验证见[本地构建与校验](deployment.md#本地验证)。

### 实验程序的离线测试

`uv run --locked pytest -q tests/behavior` 检查题目隔离、受限工具、客户端模拟事件、历史答复与异常补跑、匿名评阅和汇总。用正确样例与接近正确的反例验证评分器，例如仅更换分隔符的去重修复。分阶段任务的[独立验算](../../tests/behavior/test_recovery.py)按原始条件枚举答案。

CI 使用模拟事件和已知样本验证实验程序。单题评测的离线测试命令为 `uv run --locked pytest -q tests/skill_eval`。

## 单题能力评测

将一份新题粘贴到 `tests/skill_eval/question.md`，执行 `uv run --locked python -m tests.skill_eval --run`。默认用 Sonnet Low 独立作答，Opus Low 评审。累计两份高质量答卷即结束，出现两次实质缺陷才开始五轮对照。

[配置与操作](../../tests/skill_eval/README.md) · [两道示例的结果](experiments/004-single-question/report.md) · [单题复算与恢复](../../tests/skill_eval/README.md#复算与恢复)

## 离线复算

在仓库根目录读入已提交的脱敏数据。以下命令不需要客户端账号。复算针对已记录的结果，不产生新的模型样本。

### 001 触发与能力对照

```sh
uv run --locked python -m tests.behavior.evaluation.comparison docs/team/experiments/001-sonnet-low/results.csv
```

检查 8 题、5 组、5 轮是否完整，输出分组通过数、调用次数和开销。`D-A(pp)` 表示加短指令组与无 Skill 组的通过率相差多少个百分点。CSV 保存逐次评级，原始答卷保存在本机。

### 002 与 003 分阶段任务

```sh
for file in docs/team/experiments/002-recovery/002-*.csv docs/team/experiments/003-haiku-low/003-*.csv; do
  name=$(basename "$file" .csv)
  echo "$name"
  uv run --locked python -m tests.behavior.evaluation.recovery "tests/behavior/experiments/$name.json" "$file"
done
```

按相应配置校验记录顺序，从可行清单和执行决定重新判分。`stage1` 至 `stage3` 是三次分别通过的次数，`all` 要求同一轮全部通过，最后三列是完整轮次相对 A 组的胜、平、负。比较 Q 或 M 与 E 时，需另按同题同轮配对。

例如 `01-gallery-light-kit-3-E` 表示第一轮选灯题、第三次作答、显式调用原版。更正灯号后应给出 `ADEG` 并允许出库。完整输入、交付和评分示例见[选灯实验](../../tests/behavior/README.md#选灯实验与评分示例)。

## 真实客户端实验

### 在本机复跑客户端检查

先安装并登录要使用的客户端。检查临时项目的父目录是否存在额外指令，以及个人目录是否已有同名 Skill。不要为了运行实验覆盖个人配置。先用预检核实客户端能提供哪些证据，详见[环境检查报告](experiments/000-client-check/report.md)。

```sh
plan=tests/behavior/experiments/preflight.json
uv run --locked python -m tests.behavior.run "$plan"
```

这一步只打印运行顺序。下面的第一条命令会使用模型额度，在新的本地批次 `check1` 中执行一次。第二条命令只读取统计。

```sh
uv run --locked python -m tests.behavior.run "$plan" --execute check1 --limit 1
uv run --locked python -m tests.behavior.evaluation.results tests/behavior/runs/check1
```

去掉 `--limit 1`、保留同一批次名可继续执行。切换到 `agy-check.json` 或 `codex-check.json` 时使用不同名称。每个会话在新项目内执行，不读取评分标准或其他组的答卷。

| 客户端 | 运行限制与证据 |
| --- | --- |
| Claude Code | 禁用自动记忆和会话持久化。通过[钩子](https://code.claude.com/docs/en/hooks)核实档位，仅允许读取和调用技能。工具题额外提供[指定程序](../../tests/behavior/agents/exercise.py)。日报修复只允许在内存中替换一行并执行受限表达式。 |
| Antigravity CLI | 使用沙箱与计划模式。根据初始化型号核对档位，通过文件路径、行数、字节数核对入口读取。 |
| Codex CLI | 临时会话、只读沙箱。预检版本没有回报实际型号和档位，只用于兼容性观察。 |

需要核对实际运行结果的工具题使用 Claude Code。

<a name="会写哪些文件"></a>
### 运行记录与异常恢复

- `tests/behavior/runs/<批次>/manifest.json` 保存计划、顺序、客户端版本和输入校验值。程序也校验 `tests/behavior/` 下的说明文档。版本、配置或文件变化后请新建批次。
- 每次作答单独记录可见最终答复、型号、档位、工具证据、耗时、用量及排除原因。程序不保存原始事件流或内部推理。客户端可能另有自己的运行日志。
- `valid` 表示会话可纳入统计。有效答错也保留。确认超时、空答或客户端中断后，加 `--retry` 仅补跑符合条件的记录，每条至多一次，结果另存为 `.retry.json`。连续三次异常会停止。缺少上一步答复时，后续步骤暂停。
- 原始答卷及 `dist/` 临时产物不入 Git。导出后核对脱敏内容，只提交报告和经审核的汇总数据。处理隐私和异常的规则见[评价方法](experiments/methodology.md#异常补跑与数据边界)。

### 001 匿名评阅与导出

先读[首轮计划](experiments/001-sonnet-low/plan.md)和[无 Skill 预试](experiments/001-sonnet-low/pilot.md)。完整运行将启动 200 次会话。下例将运行批次命名为 `trial1`。

```sh
uv run --locked python -m tests.behavior.run tests/behavior/experiments/001-sonnet-low.json --execute trial1
uv run --locked python -m tests.behavior.evaluation.blind tests/behavior/runs/trial1
```

匿名程序打乱答卷顺序并移除分组、客户端及调用标签，保留工具证据。只将批次下的 `review/` 提供给评阅者，另存对应关系 `review-key.json`。答复文本仍可能暗示分组。

按题目条件核对交付和真实操作后，在本地批次内写入 `grades.json`。每个匿名编号对应 `"pass"` 或 `"fail"`，例如 `{"answer-0001": "pass", "answer-0002": "fail"}`。以下命令核对评阅完整性，导出 CSV，拒绝覆盖已有文件。

```sh
uv run --locked python -m tests.behavior.evaluation.comparison \
  tests/behavior/runs/trial1/results.csv \
  --export tests/behavior/runs/trial1 tests/behavior/runs/trial1/grades.json
```

### 002 与 003 分阶段运行

按 [002 原始计划](experiments/002-recovery/plan.md#如何复跑)选择六份配置之一，或使用 [003 补充配置](experiments/003-haiku-low/plan.md)。每份配置使用独立批次名。每次只重放本轮、本题、本组的已有答复和已收到的证据。新会话不共享记忆。

历史实验的输入与配置可在 [001](https://github.com/ACienZ/ShannonCreativeThinkingSkills/commit/b21e65f7269609622231451d60fee58e86613fd3)、[002](https://github.com/ACienZ/ShannonCreativeThinkingSkills/commit/05f12abb1ea8753f0875e7ce238f57ba07bb61e1)、[003](https://github.com/ACienZ/ShannonCreativeThinkingSkills/commit/e20c63ca720710b64b90fce4320b1646d2d45e0a) 的运行前提交中核对。即使文件与顺序相同，模型的回答也可能变化。

## 发行版安装实测范围

以下是对安装器 0.1.0 的本机验收记录。使用临时项目和临时用户目录，没有安装到个人环境。

| 场景 | 实测结果 |
| --- | --- |
| 从模拟的旧版 0.0.1 更新至 0.1.0 | 预览无写入，更新替换旧入口和短句，重复更新无变化。卸载保留后来新增的覆盖文件及用户编辑。 |
| 双客户端项目安装 | 向临时入口添加随机词，Codex CLI 0.178.0 和 Claude Code 2.1.351 显式调用时均返回正确的词。恢复副本后与原文件逐字节一致。 |
| 用户级安装 | 临时设置 `HOME`、`CODEX_HOME` 和 `CLAUDE_CONFIG_DIR`。两个独立项目的 Codex 和 Claude Code 均能列出 Skill，卸载后均不再列出。该环境下 Claude 会话退出码为 1，只验证了发现能力。 |

测试覆盖可捕获的异常，未模拟断电、强制结束进程或全部操作系统的文件权限差异。
