# VW-431｜都市材质表面细节：都市材质的多尺度微细节参数草稿

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。参考表面梯度统一不同局部高度/法线细节、组合多个坐标系及体积式投影的思想，只做独立原创研究，不复制原文、图像、示例源码或资源。 用户要求前端建筑表现优化；Opus负责独立美术创作，AGY负责上下游工具封装，本批只做可选数学/原型/真实诊断。先查现有[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)及当前shader。区别LSCM UV重排、旧独立深度法线与材质噪声，不修改真实几何/UV/碰撞/破坏/眼睛权威、不重新造现有bumpN。保持单一事实源，真实构件与全局LOD range/role/属性/源版本一致；着色衍生法线不等于真实几何法线，缺证据标WAIT_INPUT。

## 独立工作
在现有CITY_ROLE_SEM及TW bridge支持范围内，提出混凝土、金属、砖石、木材、玻璃、涂层的多尺度细节参数和合成层选择，保持可选审美、真实结构边/窗框，不使用固定样板。突出低频材料质感而非随机铺满重复方格；不限制Opus独立美术创新。

## 验收与反例
用实际原角色/构件至少3栋不同风格，独立核真实role及几何属性，注明材质物理语义和意图，区分天然结构接缝与人为网格；不允许盲目给发光/水/植被/真实切面加相同法线。合成着色示例需明确不是实机画面。

## 交付
- 只新增 `tools/vw_surface_gradient_431/`、`tests/test_vw_surface_gradient_431.*`、`docs/research/VW-431-SURFACE-GRADIENT.md` 必要独立文件；不改原工具/生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线及候选tree、实际源路径/输入输出SHA及字节、独立可复现正反例、适用域/失败回退与实际CPU成本；硬件GPU/屏幕像素/真实实战无输入必须WAIT_INPUT，不把理论或合成示例称实测。
- 独立纯文本 `VW-431.patch` 附SHA256及字节、报告，4–10项合并一次人工确认回执，不打ZIP、不合并、不包含个人日志/配置。


## 17:20｜三源与真实材质坐标反例补证
七组角色共享着色图样；真实643木件及涂层分别可见，别用硬编码砖缝当裸漆；真实同材多构件验证。 [三源及真实取数](../batches/research-20261228-1720-material-coordinate-and-wood-response.md)。原任务号/优先级/已验范围保留，已有在途不重复、无屏幕证据仍WAIT，不改main。


## 17:27｜实际增量补证
材质先看可见效果；程序化与有限许可纹理同几何/相机对照，先选木、漆、石、金属/玻璃可表达面。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 C 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 18:04｜A/B/C三包四件真实独验
墙漆真实shader可见，需接入正常真实面消费；参照尺寸2/1.4m已核，目标分辨率/预算勿冒充资源实测。 [89/89与真实隔离出图](../batches/helium-abc-material-real-consumer-independent-review-20261228-1804.md)。原范围与优先级保留，新增REVISE不冒充生产接入，不重复新增工具。


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:04｜虚影与真实渲染消费，继续玩家反馈
[精确联合与反例](../batches/creative-ghost-material-1-actual-review-20261228-1904.md)，限定真实材质/虚影试跑范围；用户需要更醒目、触屏、放置反馈。原已过范围及WAIT保留，Sol UI在途不重复，按19:00自身原号独立修质感，不推main。


## 2026-12-28 19:37｜新回执独验及精准调度
**最新增量 PARTIAL_VISUAL / 434原REVISE**：独立实际软件Chromium WebGL2同机位A/B/A，8程序、18 draw、37476城市三角均相同，GL 0，无网络/页面错误，A1/A2像素完全一致，B变化限街景顶部区域。场景旧手建仍平涂，未有四材料同反照率的实际消费者像素证据；新增反序smoothstep(.05,.018,...)在GLSL中边界顺序不合法，需改定义明确形式和真实近远比较。不能宣称改善效果或真GPU。 [验收记录](../batches/helium-gridless-material-independent-review-20261228-1937.md)。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。

## 2026-12-28 20:35｜Sol 独验返修调度
**最新增量 LIMITED_PREP**：A：此次反序smoothstep修复在软件WebGL2同机位A/B/A像素相同，GL0，有限正确性通过；不证明视觉优化，另一个反序line149留独立欠账。 [复验与返工合同](../batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。原有限可用范围保留，不推main；未真消费的范围仍WAIT。


## 2026-12-29 05:50｜真实构法与重复纹理接缝
[八组真实软件WebGL2及实际子件ray取证](../batches/research-20261229-0550-creative-double-pattern.md)。原实际35片错缝砖和7木杆仍套整板假缝，真实内部色差可见；按真实构法选择整板纹理或真子件微材质，不覆盖实际开口、不改权威几何。保留原已验范围与旧返工，沿A既有认领，非新增领单；硬件/真机WAIT。


## 2026-12-29 10:00｜所有者指定材质主线优先
[实际材质专项12条验收与分工](../batches/helium-material-first-20261229-1000.md)。沿本编号尚未解决的真实范围，保留已证原件、旧反例、已领取与WAIT；Helium仅做前置定向返修/证据，Neon联合消费范围已给用户提示词，待真实启动确认，避免重复整合。无新VW号，不改产品main。

## 2026-12-29 10:20｜真实同色材质光照和独立饰面
[三源、六件真实软件WebGL2测量与接口反例](../batches/research-20261229-1020-creative-finish-response.md)。沿本号当前边界追加真实材质差异及饰面/基材/构法分离验收，旧范围和反例保持，未支持仍WAIT；Helium仅独立准备，Neon联合范围保留。无新VW号、无重复认领或状态升级，不改产品main。

## 2026-12-29 10:28｜新回执 REVISE（05:50实际材质组合/真实分片种子与非有限UV）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。


## 2026-12-29 11:03｜Neon 材质联合独验精准返修
[独立实证及前置分工](../batches/creative-material-realism-1-independent-20261229-1103.md)：35真实合法组合通过保留；独立漆面恢复raw仍覆盖基色，保住单一真实基材源和可选饰层、真实工艺光感及层分离。保留旧有限通过、状态/优先级/认领；按本号对应边界，缺依赖WAIT，不重复启动整个Neon联合包，产品main不动。


## 2026-12-29 11:07｜玩家反馈必须过关
[两项真实复现和优先工作包](../batches/creative-player-feedback-20261229-1107-grain-and-draw.md)。现真实0.28×2.4m木柱横纹与金属过密条纹，明确加工轴、真实材理防周期及采样防闪。沿本号边界补正反例，原认领/状态保留，不新造工具、不推main。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：5种真实自定义原色关饰层被重写；金属实际3组像素尺度诊断，未缩放的噪声采样需要真坐标滤波、保留低频纹理。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

## 2026-12-29 11:50｜真实木柱端面仍错误
[真实三面WebGL2与一手木料研究](../batches/research-20261229-1150-wood-volume-faces.md)：显式y修复纵面方向，但顶面仍用规则条纹、solidPattern全部6面为true。依本号原范围完成M包同源材理、独立工艺与真实端面验收；原优先级/状态/认领保留，不另起工具或重复领，不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。


## 2026-12-29 16:00｜美术目标改为三渲二
[六项原号增量/真实验收](../batches/creative-cel-shading-direction-20261229-1600.md)；原M/F/美术负责人继续，本号范围按新手绘动画风格约束，不再把照片级光泽/密集微观纹理当默认目标。真实几何、材质身份、旧有限成果保留，G不依赖新视觉预设，不开新号或改main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-02 / TG-06 / TG-13，保多尺度自然材质与真实几何身份。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。
