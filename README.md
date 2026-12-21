# Shannon Thinking

让 Codex 和 Claude Code 在卡住时换个办法，再用一次小实验判断方向对不对。

例如，日报少了一行。刷新缓存、调整排序都没用。能不能只用两条记录重现问题？如果换个分隔符今天能修好，明天编号里出现这个字符怎么办？

## 在一个项目里试用

需要 Node.js 22.20.0 或更高版本。在[私有发行页](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases)选安装器 `.tgz`。还没有发行包时，可以[从本仓库打包](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md#从本仓库打包)。项目尚未发布到公共 npm。

在**要使用它的项目根目录**打开终端。以下以下载目录为例，文件名换成你拿到的版本。

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.1.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

选当前项目和客户端。希望 Agent 碰到陌生任务时主动想起它，就选“添加”短指令。最后看一遍路径，确认才写入。想只复制文件，也可以[手动安装](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md#手动安装)，无需 Node.js。

## 新开会话，试一道题

在 Codex 输入下面这句。Claude Code 用户把开头换成 `/shannon-thinking`。

> $shannon-thinking 日报按“客户号:订单号”去重。客户号和订单号里都能出现冒号。请复现漏行，给个修法，检查去重和顺序。

两笔不同的订单都要留下，真正重复的订单只保留第一次。看它能不能构造例子验证这两点。[日常用法](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)里有完整示例和其他领域的问法。

## 方法从哪里来

简化、重述、泛化、分解、反演和类比来自[香农 1952 年的演讲](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)。选择探索深度、调用工具和验证结果是给 Agent 增加的做法。可以看[方法与出处](skills/shannon-thinking/references/methods.md#source)和[三个案例](skills/shannon-thinking/references/cases.md)。

[安装、升级与卸载](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md) · [选项与排障](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md) · [全部文档](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.md)
