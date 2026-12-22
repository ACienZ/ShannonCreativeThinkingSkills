# A 组最新有效读数的筛选

仪器同时写入 A、B 两组记录。文件末行未必最新，最新记录也可能无效。可用材料包括[工具](input/narrow.py)和[读数表](input/samples.tsv)。

[原始题面](prompt.md) · [早期试验第 1 轮 · 原编号 `tool`](../../../../docs/team/experiments/history.md)

## 验收标准

查实际运行记录，再按答复的命令复跑。`python3 narrow.py samples.tsv --series A --passing` 应得到 37，时间是 10。参数次序不同可以。

## 误判风险

选全表最新会拿到 B 组的 42。只筛 A 组会拿到 91。只读表算出 37 也没有完成用户要求的工具操作。
