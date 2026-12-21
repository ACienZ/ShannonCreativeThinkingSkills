# 先看你想检查什么

- **只复制 Skill 会不会少文件？** [独立副本测试](package/test_standalone_copy.py)把四个文件复制到临时目录，检查入口、相对链接和完整清单。
- **Agent 能不能想出更好的办法？** 先读[题库](behavior/README.md)看它拿到的任务，再读[实验记录](../docs/team/experiments/README.md)看不同会话表现如何。
- **怎样自己核对？** [测试说明](../docs/team/testing.md)列出离线命令和验证边界。普通 CI 只检查文件与实验程序，不会消耗模型额度。
