# VW-477｜直骨架自动屋顶：由二维屋脊图生成连续三维坡面

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
在明确同坡度、单简单外轮廓约束内，把可信骨架事件时间及源边所扫过的面提升为三维坡屋顶候选。定义坡度、檐口高、顶面法线、绕序、可三角化的面和相邻脊线共享；每面保持来源原边及稳定身份。允许真实街区平顶继续原样，不把所有楼改坡顶。

## 验收与反例
独立比较各面的平面方程、坡度、檐口连续、共享脊两侧相同坐标、无缺漏/正面积叠加、完整投影覆盖、退化三角。凹形不可把到所有支撑线最小距离误当一般骨架；无可信骨架时拒绝输出。

## 交付
- 仅新增 `tools/vw_straight_skeleton_477/`、`tests/test_vw_straight_skeleton_477.*`、`docs/research/VW-477-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-28 20:00｜用户授权的构件关系准备
[E｜闭合轮廓自动建议可调屋顶（第二条可玩的反应）](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。


## 2026-12-29 03:20 真实旋转反例（P3→P2，仅用户手动选择）
24组真实闭合墙→实际候选三角输出，所有旧verify自称valid但长方转角丢屋脊/坡度、0.4m檐口被忽略，见[24组原件及精准验收](../batches/research-20261229-0320-roof-rotation-local-geometry.md)。原有验收与认领状态不变，E组473/479/480已有返工；不重领、不重写整套工具。按该路径的局部实际输入/独立几何验收补充，缺真实消费者则WAIT_INPUT。


## 2026-12-29 15:38｜玩家体验原号优先队列
[具体证据、范围与验收](../batches/helium-p012-playability-priority-20261229-1538.md)。保留原状态/P级/既有负责人；只在真实输入明确且无人领时领取，已领取增量转原负责人，P2人工；不重复M材质/G拖绘、共用验收器，不改产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。
