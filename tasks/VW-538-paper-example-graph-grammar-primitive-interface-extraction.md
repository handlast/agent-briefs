# VW-538｜无固定网格的范例图语法：可复用构件原语和连接端口提取

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Paul Merrell (2023), *Example-Based Procedural Modeling Using Graph Grammars*, ACM Transactions on Graphics 42(4), DOI 10.1145/3592119，[作者项目与论文](https://paulmerrell.org/grammar/)。借鉴从范例学习局部图结构及后续连续几何布局；区别VW457–464既有语法交互编辑、VW465–472都市分层、VW481–488持久命名。重点是自制虚拟建筑造型候选的自动规则学习，先限于平面立面/轮廓小域。论文局部相似不等于整体建筑美观、可居住或真实结构合法；3D扩展仍有搜索限制。原始向量源只读，不改权威、碰撞、生产，不复制论文图、源码或资产。

## 独立工作
在受限平面图中从范例拆出局部顶点/边/面标签和有向连接端口，保存来源及角色、相对角度、允许的长度范围，寻找真正可复用的局部形态而非固定格模板。 不依赖其他候选回执。

## 验收与反例
正反向端口与真实邻接独立核对；镜像/有向角色不同、跨墙夹层、零长边、重合端口不可误合；不完全范例标不支持。 使用实际仓内生成器、R3记录及独立真值，明确适用域与未测部分。

## 交付
- 只新增 `tools/vw_example_graph_grammar_538/`、`tests/test_vw_example_graph_grammar_538.*`、`docs/research/VW-538-EXAMPLE-GRAPH-GRAMMAR.md` 等必要独立文件，不修改原工具/生产，不推，不自行派代理。
- 实际调用链、源hash、输入/输出SHA和字节、独立正反例、复跑、实际CPU；浏览器/GPU/游戏表现未测标WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。
