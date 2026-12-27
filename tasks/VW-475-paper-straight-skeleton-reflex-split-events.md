# VW-475｜直骨架自动屋顶：L形和凹形建筑的内缩分裂事件

状态：REVISE（北京13:40最新根独验；仅离线工具）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
研究凹角内缩至非相邻边发生的分裂；做可独立运行的小型有界简单多边形候选，不默认全体一般形状可解。对原始边标签、分裂后两环、事件顺序、局部新邻接进行可验证更新，允许多事件同刻但必须明确合并处理或拒绝。

## 验收与反例
独立有解析/明确几何真值的L/T/U形、凹形碰撞端点、错误碰撞顺序、对称同刻、窄槽、自交、伪造事件。跨过真实凹角不得产生交叉/遗漏，未支持孔洞、自相交或复杂事件明确 WAIT。

## 交付
- 仅新增 `tools/vw_straight_skeleton_475/`、`tests/test_vw_straight_skeleton_475.*`、`docs/research/VW-475-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
原公开L/T/U样例V−E分别3/4/4，断开的骨架仍PASS；空事件与负时间仍过。必须验证完整连通骨架或明确返回不支持，独立核验边来源、事件时间及域内几何。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。


## 2026-12-27 13:40 根独验
VW-475 REVISE：等翼U等有限拓扑已绿，但把矩形skeleton.vertices[0]挪到(-4,0)在原轮廓之外仍valid；要求边端点对应独立源、整段在域内（凹边要查跨出）、非自相交，保留合规R/L/T/U范围。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。


## 2026-12-27 13:50 三份来源与真实反例补充
按[屋顶覆盖与参数特征身份合同](../batches/research-20261227-1350-roof-coverage-feature-identity.md)中本编号的条目，保留已证功能，真实核当前生成或编辑版本和局部面属性；未满足依赖标WAIT。不重复编号，状态维持REVISE。
