# VW-544｜无固定网格的范例图语法：范例语法多样性与真实来源的独立门禁

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Paul Merrell (2023), *Example-Based Procedural Modeling Using Graph Grammars*, ACM Transactions on Graphics 42(4), DOI 10.1145/3592119，[作者项目与论文](https://paulmerrell.org/grammar/)。借鉴从范例学习局部图结构及后续连续几何布局；区别VW457–464既有语法交互编辑、VW465–472都市分层、VW481–488持久命名。重点是自制虚拟建筑造型候选的自动规则学习，先限于平面立面/轮廓小域。论文局部相似不等于整体建筑美观、可居住或真实结构合法；3D扩展仍有搜索限制。原始向量源只读，不改权威、碰撞、生产，不复制论文图、源码或资产。

## 独立工作
在真实不同范例中分别独立采集A1/A2，B实际生成新图及连续坐标候选；独立验证局部接口、完整闭环、来源、几何与语义，统计结构差异而非只改seed或颜色，区分新候选与原始七缓冲。 不依赖其他候选回执。

## 验收与反例
A1/A2独立读取真实源，B实际新连接/坐标且所有限制明确；拒假A2、重签伪源、交叉/断环、遗漏原语、仅换材质假多样性。实际生产仍WAIT_INPUT。 使用实际仓内生成器、R3记录及独立真值，明确适用域与未测部分。

## 交付
- 只新增 `tools/vw_example_graph_grammar_544/`、`tests/test_vw_example_graph_grammar_544.*`、`docs/research/VW-544-EXAMPLE-GRAPH-GRAMMAR.md` 等必要独立文件，不修改原工具/生产，不推，不自行派代理。
- 实际调用链、源hash、输入/输出SHA和字节、独立正反例、复跑、实际CPU；浏览器/GPU/游戏表现未测标WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

## 2026-12-26 08:45 独立复核：REVISE
固定9b03fe4原件SHA/字节/候选tree匹配，随附单测通过。仅hash A1/A2与B不等；空A、NaN ghost B/fake base及真实seed17非新图与复制A2均PASS。必须真实独立A1/B/A2、连接与连续坐标候选，约束、源身份、全部七缓冲和非零覆盖；不能把换seed当规则创新。
本次仅独立离线复核，真实GPU、浏览器、实战/联机均WAIT_INPUT。保留有限数学/检查内核，未改产品或推送；需原任务范围独立文本补丁及实证，不自动派返修。


### 2026-12-26 返修 v2 独立复核：REVISE
- 基线 `9b03fe4767bcee809bf2a7d79878bca23d84a215`，独立候选 SHA/字节/tree 一致；同批原单测 20/20（实际方法数）。
- 非空与固定base检查已修，但A1(a,b)、A2(x,y)、B(ghost,g)不同且七空缓冲仍accepted；缺独立A1=A2/真实新图几何验收。
- 保留原编号、原优先级和已有可复用原型，不视作生产可用；GPU/浏览器/实战 WAIT_INPUT，不自动派发。无产品改动。


### 2026-12-26 10:14 v3独立复核：REVISE
- 固定9b03fe4，10/10补丁字节/SHA/tree精确；随附实际原单测13/13。
- A1=A2及元数据格式检查加严，但复制A1、七伪bytes/hash、自报valid_nodes含ghost，B仍accepted；未真实独立生成/完整源与图形验收。
- 原编号与优先级不变。保留有效修正，真实GPU/实战WAIT_INPUT，不自动派发、不改产品。

## 2026-12-28 02:20 D组真实独立复验（REVISE）
真实A1 clone并改aCol、换自报token的假A2仍过3/3；真实独立执行与七缓冲及源绑定。 保留原7/7自测，见[三源及真缺口](../batches/research-20261228-0220-graph-signature-source-topology.md)，不重新发同号、不改main。
