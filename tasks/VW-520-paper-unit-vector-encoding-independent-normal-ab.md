# VW-520｜单位方向编码与眼睛：真实法线派生层同源A/B/A独立验收

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
A1真实原始normal.f32及固定眼睛样本，B独立压缩解码候选，A2独立再采原始数据；严格证明原始记录、成员、几何及其它六缓冲不改。分离原始数据逐字节一致、B误差范围、未观测及真实设备未测。 不依赖其他候选回执。

## 验收与反例
两seed及非轴向有效样本，原始源哈希与独立实际采集；B非空且有真实取舍，逐方向对照、查掩码和身份；复用A1冒A2、错版本、删点/改材质/翻向、重签非法index/法线、NaN阈值与空均拒。真实GPU/运行时未执行时标WAIT。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_520/`、`tests/test_vw_unit_vector_encoding_520.*`、`docs/research/VW-520-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：REVISE
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。独立Node24三次真实capture A1(seed11)/B(seed17)/A2(seed11)及实际量化B可测，但候选接受fake/garbage/fake+wrong base、以不相关seed17 B卡位、A2直接复制均PASS。必须真实独立A2、同源真实B解码、源/版本/空间及全部必需缓冲/身份绑定，拒绝无证据通过。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。