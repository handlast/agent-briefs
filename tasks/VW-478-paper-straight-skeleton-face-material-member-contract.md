# VW-478｜直骨架自动屋顶：屋脊、坡面和檐口生成向量构件与材质映射

状态：REVISE（北京13:40最新根独验；仅离线工具）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
从真实 city roof/source 及R3 bake七缓冲提取实际语义，定义坡面候选的多边形/薄几何表达、源面与材质、真实UV米尺度、法线、屋面身份。用已有可表示的向量多边形候选适配，不为每种房屋编写特例；如果当前编译器不能表示斜面则适配器只返回不支持与原因。

## 验收与反例
保持生成边ID/构件ID关联，边界几何、UV连续、法线、正确材质角色独立核验；测试旋转、篡改材质、丢三角/LOD重复/假源。旧平屋顶和设备不改，不以显示面替代碰撞实体。

## 交付
- 仅新增 `tools/vw_straight_skeleton_478/`、`tests/test_vw_straight_skeleton_478.*`、`docs/research/VW-478-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实源衍生6三角打包有用，但NaN位置/法线、全部越界范围、分数语义/索引、退化、假源、错UV/颜色全部PASS。须逐原始构件与全属性绑定，独立校验索引范围、数值、拓扑及材质来源。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。


## 2026-12-27 13:40 根独验
VW-478 REVISE：错UV/首点法线等旧反例已修，翻转真实第二顶点法线仍valid；逐三角三顶点法线/语义/实际源、索引和覆盖；不能只验首顶点。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。


## 2026-12-27 13:50 三份来源与真实反例补充
按[屋顶覆盖与参数特征身份合同](../batches/research-20261227-1350-roof-coverage-feature-identity.md)中本编号的条目，保留已证功能，真实核当前生成或编辑版本和局部面属性；未满足依赖标WAIT。不重复编号，状态维持REVISE。

## 2026-12-27 16:50 住宅回执与研究补充
三源与真实house：现有三屋顶件只双坡，既有已证矩形四坡/双坡明确source role及有限面域；不假称现有bake支持所有斜面，保留逐角法线反例。649先做已有双坡参数；不重复造骨架。 详[真实验收及三来源](../batches/research-20261227-1650-house-viewer-roof-variants.md)。原优先级及验收状态不改。


## 2026-12-28 20:00｜用户授权的构件关系准备
[E｜闭合轮廓自动建议可调屋顶（第二条可玩的反应）](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。
