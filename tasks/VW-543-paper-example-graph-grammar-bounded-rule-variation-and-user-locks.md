# VW-543｜无固定网格的范例图语法：有界随机变体与玩家锁定约束

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Paul Merrell (2023), *Example-Based Procedural Modeling Using Graph Grammars*, ACM Transactions on Graphics 42(4), DOI 10.1145/3592119，[作者项目与论文](https://paulmerrell.org/grammar/)。借鉴从范例学习局部图结构及后续连续几何布局；区别VW457–464既有语法交互编辑、VW465–472都市分层、VW481–488持久命名。重点是自制虚拟建筑造型候选的自动规则学习，先限于平面立面/轮廓小域。论文局部相似不等于整体建筑美观、可居住或真实结构合法；3D扩展仍有搜索限制。原始向量源只读，不改权威、碰撞、生产，不复制论文图、源码或资产。

## 独立工作
在固定语法草稿中，模拟玩家保留某些节点/接口和可变尺寸，提出新的局部形态候选；确定性seed、最大步数、拒绝原因与可复现轨迹。分离局部相似和整体建筑功能限制，不自动改权威。 不依赖其他候选回执。

## 验收与反例
多seed至少有真实新候选；完整规则核验、锁定节点不移动、不可解时不强制输出；比较有限搜索与穷举小样本，记录CPU/内存与拒绝率，不承诺全局最佳。 使用实际仓内生成器、R3记录及独立真值，明确适用域与未测部分。

## 交付
- 只新增 `tools/vw_example_graph_grammar_543/`、`tests/test_vw_example_graph_grammar_543.*`、`docs/research/VW-543-EXAMPLE-GRAPH-GRAMMAR.md` 等必要独立文件，不修改原工具/生产，不推，不自行派代理。
- 实际调用链、源hash、输入/输出SHA和字节、独立正反例、复跑、实际CPU；浏览器/GPU/游戏表现未测标WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。
