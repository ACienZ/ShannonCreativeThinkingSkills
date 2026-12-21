# 现在谁调用谁

目前只有一个独立 Skill，没有跨模块接口或需要启动的服务。

假设用户在 Codex 里输入 `$shannon-thinking 请找出日报漏行的原因`。客户端把任务和会话中已有的约束交给 Agent。Agent 读取 [SKILL.md](../../skills/shannon-thinking/SKILL.md)，选一个能区分原因的验证，运行后按用户要求交付结果。缺少样本或权限时，要告诉用户哪一步仍未验证。

使用时可以只读入口。几个方案共用同一条可疑假设时，再看[方法](../../skills/shannon-thinking/references/methods.md)。测试通过仍可能答错时，再看[案例](../../skills/shannon-thinking/references/cases.md)。需要查出处时打开随包 PDF。分发要保留整个 `shannon-thinking/` 目录，确保这些相对链接有效。

客户端负责发现 Skill 和载入项目指令。当前核心不会创建、修改或删除用户配置。[安装器的输入、输出和失败处理](planning.md#拟议模块与交付顺序)是后续实现的设计，暂时没有对应命令。
