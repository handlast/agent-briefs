# VW-479｜直骨架自动屋顶：拖动墙体后屋顶局部更新和保留身份

状态：REVISE（北京13:40最新根独验；仅离线工具）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
基于真实旧屋顶记录和有界合成的可编辑轮廓，设计墙新增/缩放/并入后重建候选屋面的方法与 dirty 集，先以完整重建作独立参照，再记录真正变化的边/面与需要重新绑定的覆盖。重点自由建造的屋顶自动响应，不重复VW457–464一般语义选择器。

## 验收与反例
实际重新计算 A1→B→A2、输入顺序改变、移动一面墙、凹角分裂、边删除复生、非法变形。全部未变区域与合法ID对照；对不支持的复杂轮廓明确拒绝，记录实算 p50/p95 和构件数而非自报加速。

## 交付
- 仅新增 `tools/vw_straight_skeleton_479/`、`tests/test_vw_straight_skeleton_479.*`、`docs/research/VW-479-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实宽度变化四面均变，但坡度从0.5→0.8时四面全标保留、state hash相同。须把真实坡度与变形几何纳入变化检测，独立重算而非只比较平面足迹。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。


## 2026-12-27 13:40 根独验
VW-479 REVISE：坡度0.5→0.8真数据变化已修；把新版state_hash和第一face.geom_hash替换为旧值仍报hash_changed=false及该面retained。需要从实际几何计算hash，而非信任自报。同6×12狭长矩形四面apex同一个点，不能冒充纵向完整屋脊，先限定或真实覆盖。保留有证编辑核心。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。


## 2026-12-27 13:50 三份来源与真实反例补充
按[屋顶覆盖与参数特征身份合同](../batches/research-20261227-1350-roof-coverage-feature-identity.md)中本编号的条目，保留已证功能，真实核当前生成或编辑版本和局部面属性；未满足依赖标WAIT。不重复编号，状态维持REVISE。

## 2026-12-27 16:50 住宅回执与研究补充
真实house屋脊局部Z、世界Yaw有变；补同源合法脊向/坡高编辑、未选墙面保留、完整屋脊形状及A/B/A实际哈希。L/U等仍待已有算法，合并覆盖显式配置。 详[真实验收及三来源](../batches/research-20261227-1650-house-viewer-roof-variants.md)。原优先级及验收状态不改。


## 2026-12-27 19:20 真联合取证
Tiny Glade开发日志显示宿主边界与配件协调价值；等真实墙/洞/材质最小闭环后，再按原479处理屋顶边界，既有直骨架状态不变。 [详细报告](../batches/research-20261227-1920-tiny-glade-building-chemistry.md)。原状态不变。


## 2026-12-28 20:00｜用户授权的构件关系准备
[E｜闭合轮廓自动建议可调屋顶（第二条可玩的反应）](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-05 / TG-11，局部搭接/屋顶编辑及稳定身份。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。
