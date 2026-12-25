# VW-517｜单位方向编码与眼睛：真实法线压缩角度误差的独立真值

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
实现独立高精度点积/叉积误差算法，与候选不同代码路径。对真实平面法线与非轴向采样分别统计、按材质/可见性分组，报告每个最大误差样本及身份、角分布和离群值；原始来源用于对照而非用解码结果当真值。 不依赖其他候选回执。

## 验收与反例
实际多楼原始数据和合法球面采样，双面反向、共面不同成员、极点折边、大量同方向不能掩盖不均匀误差。错误角单位、空输入、负/NaN阈值、漏采样或假分布一律拒。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_517/`、`tests/test_vw_unit_vector_encoding_517.*`、`docs/research/VW-517-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：PARTIAL
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。真实23160条角度与独立半角公式0差；NaN输入使p50=NaN却max=0°掩盖坏标签，极端正交1e308向量错误0°。只保留正常有限范围角度函数，严格拒非有限/超域。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。