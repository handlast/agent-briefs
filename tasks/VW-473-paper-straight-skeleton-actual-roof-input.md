# VW-473｜直骨架自动屋顶：真实城市屋顶、斜屋顶与墙轮廓的输入合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
实际执行 city/district.mjs planDistrict、city/grammar.mjs generateBuilding 及 bake.mjs 并采集 roof/deck、parF 等实际源构件，区分退台、屋顶设备和平/斜顶。追查仓内现有乡间斜顶或 TW form 入口（若没有可运行源则明确 WAIT），提取真实边缘来源、屋顶基准标高、局部 XZ 到世界的转换和完整材质属性。为一般二维简单多边形定义严格有限、有向、稳定边ID的候选合同。

## 验收与反例
真实两个seed、多栋、包含旋转并从源独立核对全部边。拒造假轮廓、重复点/边、零面积、自交、NaN、错标高、错误源或把平顶强制变斜顶。

## 交付
- 仅新增 `tools/vw_straight_skeleton_473/`、`tests/test_vw_straight_skeleton_473.*`、`docs/research/VW-473-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-28 20:00｜用户授权的构件关系准备
[E｜闭合轮廓自动建议可调屋顶（第二条可玩的反应）](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-04 / TG-11，真实墙轮廓和屋面输入，具体直骨架算法另核。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。
