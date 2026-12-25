# VW-522｜协作自由建造：单调增长的协作编辑提议集合

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Marc Shapiro, Nuno Preguiça, Carlos Baquero, Marek Zawirski (2011), *Conflict-Free Replicated Data Types*, SSS 2011, LNCS 6976:386–400, DOI 10.1007/978-3-642-24550-3_29，[作者页面](https://cbaquero.github.io/web/papers/conflict-free-replicated-data-types/)。从论文的状态合并和并发操作条件借鉴协作编辑提议，不等价于可自动合并建筑几何。服务于以后联机建造（乡村和都市）；区别 VW292–298 展示差分传输、VW457–464 单机编辑身份/账本、VW481–488 持久命名。只在离线草稿数据层模拟，权威建筑、玩家状态及游戏协议不写入，不连接真实网络。原创，不复制论文代码或图。

## 独立工作
基于状态式合并思想设计只追加的编辑提议记录，包含唯一作者/计数、目标成员/版本、字段、有限值及父依赖；合并状态不直接重新生成物体。实现确定性集合等价及规范序列化。 不依赖其他候选回执。

## 验收与反例
三份状态任意排列合并、重复合并、分组不同结果完全一致；同ID异payload不能静默丢弃，伪scope、过期目标、非有限值及空输入不能PASS；用真实建筑成员。 采用真实生成器/R3读取证据，固定版本及作用范围，明确未实现和未验证部分。

## 交付
- 只新增 `tools/vw_crdt_522/`、`tests/test_vw_crdt_522.*`、`docs/research/VW-522-CRDT.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供实际源码链、源hash、真实输入输出SHA/字节、独立正反例、复跑与实际CPU；真实网络、浏览器、GPU、游戏体验未测则WAIT_INPUT；模型收敛不能替代权威几何校验。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。
