# VW-518｜单位方向编码与眼睛：法线压缩对都市材质显示的敏感性

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Zina H. Cigolle, Sam Donow, Daniel Evangelakos, Michael Mara, Morgan McGuire, Quirin Meyer (2014), *Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。 借鉴不同单位方向表示的精度与存储比较，研究真实法线数据的可选离线派生编码，不重写几何真值、不把法线映射成碰撞、观察或物理权威。区别260–267深度法线测量、426–433材质法线生成、276–283网格连接无损压缩；本轮有损显示/观察表示，原值必须保留。原创算法，不复制论文受保护代码或图。

## 独立工作
在独立离线诊断中，用实际混凝土、玻璃、金属的法线属性比较不同码宽对漫反射及固定可复跑的光照响应的影响，分列角误差和颜色/亮度偏差，比较材质粗糙程度的差异。只研究光学显示，不改变材质或几何权威。 不依赖其他候选回执。

## 验收与反例
真实原始方向和同一光照参数，在独立CPU参考同样本逐点对照；尖锐高光、掠射、正背面、低粗糙度误差独立报告，未做真实原生GPU/浏览器画面就WAIT，不把CPU颜色冒充屏幕像素。

## 交付
- 只新增 `tools/vw_unit_vector_encoding_518/`、`tests/test_vw_unit_vector_encoding_518.*`、`docs/research/VW-518-UNIT-VECTOR-ENCODING.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 提供真实调用链、源hash、原始输入输出SHA/字节、独立正反例、复跑及实际CPU；没有实测GPU、浏览器与真实游戏则WAIT_INPUT。派生编码绝不反写权威数据。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。


## 2026-12-26 00:48 独立复验：PARTIAL
固定9b03fe4补丁SHA、字节、独立候选tree匹配，原2/2单测通过。Lambert单项可量化漫反射变化，但roughness=0/1完全同结果，残缺/非单位输入ndotl>1、NaN被吞成0；尚无真实材质角色、镜面/粗糙度与像素，非完整都市材质敏感性。 未接生产，真实GPU/像素/实战WAIT_INPUT；只保留明确受限的离线成果，不自动派返修。