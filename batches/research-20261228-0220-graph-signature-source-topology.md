# 2026-12-28 02:20 北京｜图语法的真实来源、匹配和轮廓
D组旧基线9b03fe4，联合 a9986425601875fcb6fc67c592120d3a480339c9，7/7旧自测已过，不盲与最新候选叠加。

## 三份研究 #282–284
- #282 IETF RFC8949 (2020), [CBOR §4.2.1](https://www.rfc-editor.org/rfc/rfc8949.html)：确定性编码、独立字段和长度。应用：结构化数组、明确类型/键顺序，不能通过带分隔符拼串冒充唯一身份；不引入CBOR依赖。
- #283 Shervashidze, Schweitzer, van Leeuwen, Mehlhorn, Borgwardt (2011), [Weisfeiler-Lehman Graph Kernels](https://www.jmlr.org/papers/v12/shervashidze11a.html), JMLR12:2539–2561。论文是节点标签与图拓扑的相似特征，不代表单跳局部签名可以证明图同一或源可信。只将相似作为候选筛选。
- #284 JTS 1.20.0 [LinearRing](https://locationtech.github.io/jts/javadoc/org/locationtech/jts/geom/LinearRing.html) 及 [IsValidOp](https://locationtech.github.io/jts/javadoc/org/locationtech/jts/operation/valid/IsValidOp.html)。封闭轮廓不是仅每个点度2或残差0，还须几何有效性。用于游戏虚拟装饰曲线，不引入依赖、不现实工程。

## 真三seed复验
Node24、实际planDistrict→generateBuilding→bakeSector，三个seed 11/17/23、nw_01。
- 537：真实首构件origin平移500m仍返回完全不变的AABB候选边数，原首件相邻候选124/175/211；本实现只取局部poly，漏世界变换。REVISE，真实世界AABB也只能叫候选，不能当确认共享边。
- 539：两种不同 typed neighbor tuple（direction='front|x',rel='candidate' 对 direction='front',rel='x|candidate'，使用真role和成员ID）产生相同签名3/3。REVISE，使用明确字段边界与结构化编码，签名仅相似索引。
- 540：真实四点轮廓节点和边，maxNodes=NaN仍3/3接受，预算契约未有效拒。REVISE，正安全整数上限，图闭环结果仅拓扑、不得用来代替真实几何无自交。
- 541：取真实边长度构造共线往返，残差0；另调用者填maxAllowedTolM=100、tolM=100接受明显开放结果3/3。REVISE，固定支持域、不可自行改宽门槛；残差闭合不等有效平面轮廓，需真实轮廓验证。
- 542：用实际成员ID加ghost，调用者自行给同名validHosts集合则3/3接受。局部输入验证器在受信任集合下可保留，但真源门禁不可由调用者自行填集合，PARTIAL/真实绑定WAIT，沿605/HOST实际共同接口，不重复造假校验。
- 544：真实A1复制几何作为A2、修改A2的aCol并换自报token；B实际生成位置改变。3/3仍OFFLINE_GRAPH_GRAMMAR_ACCEPTED。REVISE，真正独立执行+实际七缓冲、来源/版本/成员对应；不要把clone/自报token视为证据。
543本轮未新判，原范围留。D组六项真缺口记录已有编号，零新编号；后续537/539/542同源真实图候选、540/541真实轮廓、544真实回归。652任务、284来源，21页邮件无新。产品main未变，用户休息不催。
