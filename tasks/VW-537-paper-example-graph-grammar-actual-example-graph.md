# VW-537｜无固定网格的范例图语法：从真实向量建筑提取范例关系图

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Paul Merrell (2023), *Example-Based Procedural Modeling Using Graph Grammars*, ACM Transactions on Graphics 42(4), DOI 10.1145/3592119，[作者项目与论文](https://paulmerrell.org/grammar/)。借鉴从范例学习局部图结构及后续连续几何布局；区别VW457–464既有语法交互编辑、VW465–472都市分层、VW481–488持久命名。重点是自制虚拟建筑造型候选的自动规则学习，先限于平面立面/轮廓小域。论文局部相似不等于整体建筑美观、可居住或真实结构合法；3D扩展仍有搜索限制。原始向量源只读，不改权威、碰撞、生产，不复制论文图、源码或资产。

## 独立工作
用固定main中自行生成的两种风格（现代都市与乡间）的立面或平面轮廓，提取点边面、角色、明确邻接关系与源ID；分别记录坐标和拓扑，不从画面像素猜材质，不将整楼AABB替代真实边界。 不依赖其他候选回执。

## 验收与反例
至少两seed、凹轮廓和窗洞，实际三角/轮廓源可追溯；重复ID、跨楼误边、错source或无真实数据拒绝；明确断开与共边类别。 使用实际仓内生成器、R3记录及独立真值，明确适用域与未测部分。

## 交付
- 只新增 `tools/vw_example_graph_grammar_537/`、`tests/test_vw_example_graph_grammar_537.*`、`docs/research/VW-537-EXAMPLE-GRAPH-GRAMMAR.md` 等必要独立文件，不修改原工具/生产，不推，不自行派代理。
- 实际调用链、源hash、输入/输出SHA和字节、独立正反例、复跑、实际CPU；浏览器/GPU/游戏表现未测标WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

## 2026-12-26 08:45 独立复核：REVISE
固定9b03fe4原件SHA/字节/候选tree匹配，随附单测通过。实际任务P1。真实seed11 R3 387成员/4644tri直接输入缺id/kind拒，seed17 578/6936；只有人工nodes/edges检查，无实际提取。跨world ghost边/缺rel与bool ID均valid。须真实源点边面/有向邻接/角色及独立两风格、真实轮廓与窗洞验收。
本次仅独立离线复核，真实GPU、浏览器、实战/联机均WAIT_INPUT。保留有限数学/检查内核，未改产品或推送；需原任务范围独立文本补丁及实证，不自动派返修。


### 2026-12-26 返修 v2 独立复核：REVISE
- 基线 `9b03fe4767bcee809bf2a7d79878bca23d84a215`，独立候选 SHA/字节/tree 一致；同批原单测 20/20（实际方法数）。
- 真实A1/B/A2 387/578/387成员及1467/2248/1467边；倒序A1 stacked_z 149→103，固定方向/轴错误，ghost无world仍valid，不是真实有向邻接。P1不变。
- 保留原编号、原优先级和已有可复用原型，不视作生产可用；GPU/浏览器/实战 WAIT_INPUT，不自动派发。无产品改动。
