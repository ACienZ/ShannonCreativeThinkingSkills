# Shannon Thinking

当 Agent 反复尝试同一个办法时，`shannon-thinking` 帮它换个角度，做一次能分清原因的验证。适合陌生工具、调试、科研和开放式设计。熟悉的简单任务直接完成。

## 它能帮我做什么？

假设日报一直漏行，刷新缓存和调整排序都没用。可以这样请 Agent 排查。

> 两条不同的记录合并了。请用最少的数据复现，找出原因。修好后要保留原来的顺序，编号里允许出现任意分隔符。

把数据缩到两条，问题就能看清了。`("c:a", "b")` 和 `("c", "a:b")` 用冒号拼接都会得到 `c:a:b`。换个分隔符仍可能撞上。保留两个字段作为一组，再用原始数据检查顺序和去重，才能知道修复是否有效。

这是一个简化问题、换种问法再恢复约束的例子。[三个完整案例](skills/shannon-thinking/references/cases.md)还演示了怎样从照片推回数量、定位旧稿覆盖新稿的环节，以及判断旋律转调后保留了什么。

## 在一个项目里试用

从本仓库取出整个 [shannon-thinking](skills/shannon-thinking/) 文件夹，放进要使用它的项目。保留文件夹里的 `references/`，已有同名目录时先核对内容。

| 客户端 | 放好后应当能找到 | 在新会话里点名使用 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/shannon-thinking/SKILL.md` | `$shannon-thinking` 加上你的问题 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/shannon-thinking/SKILL.md` | `/shannon-thinking` 加上你的问题 |

Skill 自身只需要 Markdown。试用时可以让它分析上面的日报问题。检查它有没有给出能复现错误的例子，以及如何验证修复。能在列表里看到 Skill，只说明客户端发现了它，自动调用还取决于客户端和当前任务。

## 方法从哪里来？

[香农 1952 年的演讲原文](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)随包提供。简化、重述、泛化、分解、反演和类比来自这次演讲。选择探索深度、调用工具和核对结果是针对 Agent 的扩展，详见[方法与出处](skills/shannon-thinking/references/methods.md#source)。

[项目文档](docs/README.md) · [交互式安装器规划](https://github.com/ACienZ/ShannonCreativeThinkingSkills/issues/1)
