# 内部接口

当前只有一个独立的 Skill，无跨模块接口。

[SKILL.md](../../skills/shannon-thinking/SKILL.md) 提供名称、说明和执行指令。客户端决定发现阶段向模型展示哪些信息。Skill 接收原始任务和会话上下文，结果遵循用户要求的形式。若验证受阻，应说明影响及尚未验证的部分。

分发时保留整个 `shannon-thinking/` 目录。入口通过相对路径按需引用[方法](../../skills/shannon-thinking/references/methods.md)和[案例](../../skills/shannon-thinking/references/cases.md)。演讲 PDF 供核对原文时查阅，常规使用只需能读取 Markdown。

[客户端适配和安装器](planning.md)尚未实现，没有对应的可调用接口。
