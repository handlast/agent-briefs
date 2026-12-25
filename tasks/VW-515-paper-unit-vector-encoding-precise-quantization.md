# VW-515｜单位方向编码与眼睛：等字节法线量化的候选选择

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
参考论文量化精确化思想，自行实现8/10/12/16位分量的量化候选与独立角误差比较，比较朴素就近与在合法邻近码字中择角误差较小者；记录同等位宽、舍入约定、确定性tie，不直接照抄论文代码。 不依赖其他候选回执。

## 验收与反例
独立遍历固定网格及真实方向/随机单位球面，报告逐方向差异、最大角误差、p95/均值、码字选择是否不劣；下半球、边缘、负零、非法位宽、非有限均覆盖。不可借整体误差隐藏少数方向翻转。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_515/`、`tests/test_vw_unit_vector_encoding_515.*`、`docs/research/VW-515-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：PARTIAL
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。10000随机方向8bit最大误差0.934→0.625°，10bit 0.225→0.156°，12bit 0.0585→0.0392°，16bit 0.00358→0.00245°，0例变差；真实23160条轴向法线本身0°，不能用此夸大普遍收益，8.0 bitwidth抛TypeError。尚缺打包/实际显示及适用域。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。