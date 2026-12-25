# VW-514｜单位方向编码与眼睛：单位方向的八面体映射与解码

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
原创实现从规范有限3D单位方向到二维八面体参数域及逆映射的CPU参考，保留上下半球与方向信息，处理极点、折边及零符号；仅作为可选有损表示，不改原始法线数据。 不依赖其他候选回执。

## 验收与反例
遍历真实 normal.f32 及合法球面抽样，独立解析方向/范数/角误差，特别是极点、符号翻转、折线附近、极小分量、零/NaN/Inf/非单位输入；明确归一约定或拒绝，禁止隐式变零向量。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_514/`、`tests/test_vw_unit_vector_encoding_514.*`、`docs/research/VW-514-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：PARTIAL
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。真实23160法线往返0°，10000随机方向最大约3e-14°；极端有限1e308输入ZeroDivisionError、bool仍接受。保留有限正规单位向量映射，不标通用解码。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。