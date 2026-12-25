# VW-513｜单位方向编码与眼睛：真实眼睛与展示法线数据流审计

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
审计现有 tools/vw_toolchain/capture_building.mjs、ir_validator.py 及 tools/vw_depth_light/，把真实 normal.f32 顶点属性与固定机位严格法线像素样本区分，记录数量、端序、坐标空间、单位长度、成员/三角/像素对应关系和真实字节。不能把显示法线解释为碰撞或玩家实机。 不依赖其他候选回执。

## 验收与反例
至少两seed的实际R3采集与固定深度法线快照独立读回；真实非空覆盖、源/帧/材质/坐标空间身份明确；不兼容的seed/相机诚实WAIT。错长度、非法索引、跨源以及几何法线和着色法线混用拒绝。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_513/`、`tests/test_vw_unit_vector_encoding_513.*`、`docs/research/VW-513-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：PARTIAL
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。真实seed11/17的9288/13872条normal.f32全部通过，但任意world/view重标、tol=NaN的9倍向量、空流仍valid；缺真实来源、角色、坐标空间/版本绑定，只保留有限单位长度检查。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。