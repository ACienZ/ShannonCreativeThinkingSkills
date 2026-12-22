# 模块职责与内部接口

安装阶段，命令行程序把包内 Skill 和可选的提示词放到用户选定的位置。使用阶段，客户端直接加载本地文件。外部使用者需要的命令和参数见[配置参考](../user/zh-CN/configuration.md)。

## 独立 Skill

客户端通过 [SKILL.md](../../skills/shannon-thinking/SKILL.md) 中的名称和描述发现 Skill，选中后加载正文。入口说明如何理解用户目标、选择探索深度和完成请求。权限与用户约束来自当前会话。

入口通过相对路径引用[方法](../../skills/shannon-thinking/references/methods.md)、[案例](../../skills/shannon-thinking/references/cases.md)和[演讲原文](../../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)。手动复制、安装器和独立 ZIP 都要保留这四个文件及目录关系。

## 安装计划与预览

[命令入口](../../installer/cli.mjs)先解析操作与选项，再读取安装包中的文件。安装、更新和卸载都由 [lifecycle.mjs](../../installer/lifecycle.mjs) 的 `prepare(request, bundle, context)` 生成计划。

| 输入 | 来源与作用 |
| --- | --- |
| `request` | [options.mjs](../../installer/options.mjs) 从命令行和交互选择得到操作、范围及安装选项。重复、冲突或不适用于该操作的参数会报错。 |
| `bundle` | [payload.mjs](../../installer/payload.mjs) 的 `bundled()` 读取版本、提示词和四份 Skill 文件。缺少文件或路径异常时停止。 |
| `context` | 默认使用当前工作目录、个人主目录和环境变量。测试可以传入临时目录和替代安装函数。 |

[layout.mjs](../../installer/layout.mjs) 计算范围根目录、Skill 路径、相对链接和指令文件。解析时逐层检查父目录，拒绝越界路径和经过软链接的父目录。双客户端可以通过同一规则文件、软链接或显式导入共享提示词。具体路径见[提示词写入位置](../user/zh-CN/configuration.md#提示词写入哪个文件)。

`prepare` 返回根目录、原始请求、目标布局、[预览](../../installer/preview.mjs)、文件变更清单和待清理目录。每项变更包含路径及变更前后的内容。遇到同名目录、断链、重复标记或安装记录冲突时停止。没有变更时，命令直接结束。

## 写入与回退

用户确认后，`apply(plan, bundle, context)` 按顺序执行以下操作。

1. 安装或更新时，[payload.mjs](../../installer/payload.mjs) 调用 [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/api.md) 将包内 Skill 复制到临时项目。核对文件内容后清理临时项目。卸载跳过此步。
2. 再次执行 `prepare`。若等待确认或准备文件期间计划发生变化，要求用户重新预览。
3. [transaction.mjs](../../installer/transaction.mjs) 在选定范围内创建 `.shannon-thinking/install.lock` 目录。逐项核对原内容，普通文件先写入同目录临时文件，再改名替换。安装记录最后写入。
4. 若出现可捕获异常，按相反顺序恢复已写入的内容。回退期间遇到外部改动时，保留改动并报告需人工核对的路径。成功时返回清理警告列表。

进程被强制终止或设备断电时，可能残留锁和部分写入。先确认没有安装进程，备份目录和安装记录，再对照原安装包检查文件、软链接与提示词。确认处理完中断的写入后，再清理残留锁并重新预览。

## 更新与卸载

`.shannon-thinking/install.json` 保存记录格式版本、安装包版本、选项、相对路径、受管文件的校验值、指令段信息及新建目录。安装器根据允许的目录重新计算目标路径，再与记录核对。记录不包含完整的用户指令文件。

- **更新**沿用原选项。文件被修改、链接目标改变或指令位置变化时，安装器停止并指出冲突。
- **卸载**按原位置移除内容仍匹配的文件、软链接和指令段，只清理安装器创建且已经为空的目录。
- **指令文件**由 [instructions.mjs](../../installer/instructions.mjs) 记录标记段的校验值、原文件是否存在，以及安装时补入的换行。卸载保留标记外的文字和用户后来添加的规则。
