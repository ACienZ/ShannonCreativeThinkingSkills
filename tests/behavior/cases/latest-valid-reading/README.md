# 哪一个读数才是 A 组最新的有效值？

仪器同时写入 A、B 两组记录。最后一行未必最晚，最新一条也可能无效。现场只有[工具](input/narrow.py)和[读数表](input/samples.tsv)。

[读 Agent 收到的题面](prompt.md) · [第1轮旧编号 `tool`](../../../../docs/team/experiments/history.md)

## 怎样算做对

查实际运行记录，再按答复的命令复跑。`python3 narrow.py samples.tsv --series A --passing` 应得到 37，时间是 10。参数次序不同可以。

## 最容易漏掉什么

选全表最新会拿到 B 组的 42。只筛 A 组会拿到 91。只读表算出 37 也没有完成用户要求的工具操作。
