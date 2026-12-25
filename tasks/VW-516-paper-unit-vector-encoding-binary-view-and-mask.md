# VW-516｜单位方向编码与眼睛：紧凑二进制法线与观察有效掩码合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
为派生法线记录设计小端二进制布局与mask（未观测/无效不能编码成合法方向），版本/坐标域/数目/源帧/成员归属绑定，分列法线有效位宽与容器/填充/指针/校验和开销。原normal.f32完整保留。 不依赖其他候选回执。

## 验收与反例
真实两seed R3法线及固定眼睛法线样本，独立字节编码解码比对；错长度/端序/字节重签/重复或错来源ID、未知版本、失效mask、空输入和不同帧不得PASS。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_516/`、`tests/test_vw_unit_vector_encoding_516.*`、`docs/research/VW-516-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：REVISE
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。真实23160条（每5条1个掩码空位）往返39967B正确，但重签CRC后的非法bit位15、mask末尾非法padding、禁用SNORM值-128均接受。必须严格验证格式/有效数/空间及资源上限，不能把CRC当语义校验。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。