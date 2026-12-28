# VW-540｜无固定网格的范例图语法：含闭环的图语法规则推导

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Paul Merrell (2023), *Example-Based Procedural Modeling Using Graph Grammars*, ACM Transactions on Graphics 42(4), DOI 10.1145/3592119，[作者项目与论文](https://paulmerrell.org/grammar/)。借鉴从范例学习局部图结构及后续连续几何布局；区别VW457–464既有语法交互编辑、VW465–472都市分层、VW481–488持久命名。重点是自制虚拟建筑造型候选的自动规则学习，先限于平面立面/轮廓小域。论文局部相似不等于整体建筑美观、可居住或真实结构合法；3D扩展仍有搜索限制。原始向量源只读，不改权威、碰撞、生产，不复制论文图、源码或资产。

## 独立工作
借鉴范例学习图语法，研究有界图结构搜索，找到接口一致的替换候选，能处理房间外围、院落、门窗轮廓中的闭合回路。只尝试小型平面子域，不声称覆盖任意3D。 不依赖其他候选回执。

## 验收与反例
以独立枚举小图及真实范例局部回路验证，不丢边、不悬空、正确保留内外环和语义；不可将只适用于树的规则用于闭环；超预算诚实停。 使用实际仓内生成器、R3记录及独立真值，明确适用域与未测部分。

## 交付
- 只新增 `tools/vw_example_graph_grammar_540/`、`tests/test_vw_example_graph_grammar_540.*`、`docs/research/VW-540-EXAMPLE-GRAPH-GRAMMAR.md` 等必要独立文件，不修改原工具/生产，不推，不自行派代理。
- 实际调用链、源hash、输入/输出SHA和字节、独立正反例、复跑、实际CPU；浏览器/GPU/游戏表现未测标WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

## 2026-12-26 08:45 独立复核：REVISE
固定9b03fe4原件SHA/字节/候选tree匹配，随附单测通过。只有DFS检环，合法四边闭合轮廓返回rule_safe=False，空图反而True，1500链抛栈溢出；未实现可保留闭环的接口替换与推导、内外环和预算。
本次仅独立离线复核，真实GPU、浏览器、实战/联机均WAIT_INPUT。保留有限数学/检查内核，未改产品或推送；需原任务范围独立文本补丁及实证，不自动派返修。


### 2026-12-26 返修 v2 独立复核：REVISE
- 基线 `9b03fe4767bcee809bf2a7d79878bca23d84a215`，独立候选 SHA/字节/tree 一致；同批原单测 20/20（实际方法数）。
- 1500链与普通闭环已修；重复节点/边仍rule_safe且cycle_count=0，任意三角环均称closed_contour，没实现几何接口替换。
- 保留原编号、原优先级和已有可复用原型，不视作生产可用；GPU/浏览器/实战 WAIT_INPUT，不自动派发。无产品改动。


### 2026-12-26 10:14 v3独立复核：REVISE
- 固定9b03fe4，10/10补丁字节/SHA/tree精确；随附实际原单测13/13。
- 重复节点边已拒，普通闭环可过，但孤立节点+三角环仍标closed_contour；无几何内外环及接口替换真值。
- 原编号与优先级不变。保留有效修正，真实GPU/实战WAIT_INPUT，不自动派发、不改产品。

## 2026-12-28 02:20 D组真实独立复验（REVISE）
真实节点闭环maxNodes=NaN仍过；正安全整数预算，图拓扑不是几何有效。 保留原7/7自测，见[三源及真缺口](../batches/research-20261228-0220-graph-signature-source-topology.md)，不重新发同号、不改main。


## 2026-12-28 09:44 新版本独验：REVISE
9/9原测通过，旧非法预算与proper crossing修复保留；两个不连通三角形分别闭合，6节点却重复遍历一组三角形，返回 ok:true nodeCount:6 area:4；非相邻顶点触边的轮廓也返回 planarValid:true。真实遍历去重并要求单环访问全节点，验证非相邻相切、重复坐标/重叠、面积有限，预算覆盖所有阶段。复用既有轮廓稳健判据。
[实际复验与精准返工](../batches/helium-consolidation-prep-and-four-rework-20261228-0944.md)。原级别、旧成果可用范围保留，不将本轮新版本当PASS。