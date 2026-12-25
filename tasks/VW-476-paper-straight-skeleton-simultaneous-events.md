# VW-476｜直骨架自动屋顶：屋顶内缩的共时事件、有限精度与退出策略

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
利用现有 tools/numeric_truth 的可信精确谓词范围作为只读参考，对候选事件时间排序、几何相等、同刻批处理、退化或近退化的确认设计独立事件验证器。不同输入点的排序不应任意决定屋脊拓扑；不得用随意大epsilon吞掉真实不同事件。

## 验收与反例
用合法正方形/三角形收缩、窄矩形、近对称、旋转、尺度变化与非法Infinity、bool、零边，独立高精度对照并做全账本验证；界外失败闭合，报告无法确定域。

## 交付
- 仅新增 `tools/vw_straight_skeleton_476/`、`tests/test_vw_straight_skeleton_476.*`、`docs/research/VW-476-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。
