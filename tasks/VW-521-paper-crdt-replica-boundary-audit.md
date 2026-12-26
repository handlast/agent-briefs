# VW-521｜协作自由建造：联机建造草稿的真实数据源与权威边界

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Marc Shapiro, Nuno Preguiça, Carlos Baquero, Marek Zawirski (2011), *Conflict-Free Replicated Data Types*, SSS 2011, LNCS 6976:386–400, DOI 10.1007/978-3-642-24550-3_29，[作者页面](https://cbaquero.github.io/web/papers/conflict-free-replicated-data-types/)。从论文的状态合并和并发操作条件借鉴协作编辑提议，不等价于可自动合并建筑几何。服务于以后联机建造（乡村和都市）；区别 VW292–298 展示差分传输、VW457–464 单机编辑身份/账本、VW481–488 持久命名。只在离线草稿数据层模拟，权威建筑、玩家状态及游戏协议不写入，不连接真实网络。原创，不复制论文代码或图。

## 独立工作
读取固定main的 city 生成器、R3 record 及编辑/存档相关入口，区分真实存在和未来接口。用至少三种真实构件家庭（墙/窗/装饰）导出只读可编辑候选身份；设计字段级合并分类：独立装饰、同字段竞争、几何尺寸/楼层/关联必须由唯一权威校验。 不依赖其他候选回执。

## 验收与反例
真实源和成员ID、rev/seed/owner及实际七缓冲关联；错误来源、假ID、同名不同世界、显示数据反写全部拒绝。若无网络编辑入口明确WAIT_INPUT，而非虚构已有。 采用真实生成器/R3读取证据，固定版本及作用范围，明确未实现和未验证部分。

## 交付
- 只新增 `tools/vw_crdt_521/`、`tests/test_vw_crdt_521.*`、`docs/research/VW-521-CRDT.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供实际源码链、源hash、真实输入输出SHA/字节、独立正反例、复跑与实际CPU；真实网络、浏览器、GPU、游戏体验未测则WAIT_INPUT；模型收敛不能替代权威几何校验。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

## 2026-12-26 08:45 独立复核：REVISE
固定9b03fe4原件SHA/字节/候选tree匹配，随附单测通过。仅检查自报target与replica_id；真实R3未被消费，ghost/缺命令ID/伪world/负revision仍ok。需真实墙窗装饰成员、源版本和字段级权限校验，不能用自报target证明写入边界。
本次仅独立离线复核，真实GPU、浏览器、实战/联机均WAIT_INPUT。保留有限数学/检查内核，未改产品或推送；需原任务范围独立文本补丁及实证，不自动派返修。
