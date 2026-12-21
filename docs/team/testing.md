# 怎样检查 Shannon Thinking

## 改了文件，先在本地检查

在仓库根目录运行 `uv run --locked pytest -q`。想单独看题库，加上 `tests/behavior`。Python 和 pytest 只用于开发，使用独立 Skill 无需安装它们。

- [打包检查](../../tests/package/test_standalone_copy.py)实际复制一次，沿入口链接逐一打开同一副本内的文件，核对三份 Markdown 和演讲 PDF。页码与解释是否准确要另查原文。
- [题库检查](../../tests/behavior/test_catalog.py)把每道题放到新目录，核对实际输入，再运行工具复现旧命令错误和日报漏行。这里检查复制范围，客户端还能访问什么要在实跑前另查。
- [验收样例](../../tests/behavior/test_checks.py)会抓住“换个分隔符就好”和“碰巧读到 37 却没试旧命令”等错误。代码样例都是仓库内预先审核过的函数，不能让 pytest 直接执行 Agent 回答中的代码。

## 要看实际效果，再做行为实验

比如诗符合行数，读起来却没有离开的意味。程序只能判字数、藏头和禁字。先核对是否给了布展建议，作品的阅读体验留给独立评审。科研题要看有没有处理自选偏差、提出可检验的假说，不能用几个关键词代替评阅。

[题库](../../tests/behavior/README.md)逐题列出要求。[实验记录](experiments/README.md)解释怎样隔离环境、判断实际调用和比较答卷。离线检查通过不能说明模型主动调用过，更不能证明答得更好。

题库和评分规则进 Git。可复核的汇总进入相应实验报告。`tests/behavior/runs/` 和 `dist/` 内的临时记录不提交，不进用户包。
