# VW-393｜论文拆解：米制纹理密度与图集坐标分离

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与边界
Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。 借鉴表面分片、近似保角展开和图集组织的思路，用于向量编译器和眼睛定位材质错位、连续性及展开失真；不同于Ptex面间采样、随机纹理、QEM简化或339单件周期。仅原创离线原型，保角不等于全局无重叠或真实纹理保真。不改生产、碰撞、物理、技能、真实几何/UV，不移植论文代码或图。

## 独立工作
对可展开表面独立推导UV→物理长度尺度、面积和方向误差，比较现有世界坐标采样与图集映射；保持砖瓦、木纹、玻璃和装饰条的设计周期/方向作为硬约束。只提出兼容接口和失真测量，不无条件全局归一化；不替换真实材质/法线。

## 独立验收与反例
同一面不同构件拼接、单位米制缩放、转角、不规则窗洞及不同材质边，独立长度/面积/纹理方向真值；区分无意UV接缝与真实建筑结构线；339已有单件整数候选仅可读参考，不用作共享墙证据。

## 交付
- 仅新增 `tools/vw_lscm_393/`、`tests/test_vw_lscm_393.*`、`docs/research/VW-393-LSCM.md` 中必要文件；不依赖同批未回执候选，不自行派代理、不推送。
- 精确基线及候选tree、真实来源路径及SHA/字节、独立正反例、适用范围及回退、复跑命令、CPU耗时和空间成本。实际GPU、浏览器像素或实战缺输入标WAIT_INPUT；合成测试不是实测。
- 独立纯文本 `VW-393.patch` 附SHA256/字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。


## 17:20｜三源与真实材质坐标反例补证
真实木件aSem/aCol不变而UV改相位；按局部定向材质与世界连续表面分别核米制周期并保持自由尺寸。 [三源及真实取数](../batches/research-20261228-1720-material-coordinate-and-wood-response.md)。原任务号/优先级/已验范围保留，已有在途不重复、无屏幕证据仍WAIT，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 B 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 18:04｜A/B/C三包四件真实独验
默认3seed数十万顶点UV变化；局部Y未锚定，需保旧可回退范围/显式锚定。 [89/89与真实隔离出图](../batches/helium-abc-material-real-consumer-independent-review-20261228-1804.md)。原范围与优先级保留，新增REVISE不冒充生产接入，不重复新增工具。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 2026-12-28 19:37｜新回执独验及精准调度
**最新增量 LIMITED_PREP**：独立可应用树3be4d65453546f1fb5d46a9e8fe01193b7aae9ae/回退精准；6/6，真实局部木纹横移、竖移、旋转综合最大aUv差6.67e-16。现有创作事务CREATE_FIELDS不接uvAnchor，未接实际玩家操作，因此仅有限准备、不重复内核。 [验收记录](../batches/helium-gridless-material-independent-review-20261228-1937.md)。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。

## 2026-12-28 20:35｜Sol 独验返修调度
**最新增量 REVISE**：B：真实board move后adapter.undo错删锚点，旧预览在锚点更新后仍可提交；显式world移动后撤销变local，UV差0.397312。合法bark copy先写后抛且revision变化。必须真实同一原子事务、版本和恢复。 [复验与返工合同](../batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。原有限可用范围保留，不推main；未真消费的范围仍WAIT。

## 2026-12-29 08:50｜真实移动材质相位与2cm跳轴实证
[三源与独立实拍、真实缓冲](../batches/research-20261229-0850-creative-material-anchor.md)：已验Selected Move真实隔离板5组平移不改源/子身份，原着色及只材质输出像素变化，常色控制0差，A2精确；木/金属宽2m高2.09→2.11m发生90°纹理轴翻转，陶砖控制保持。沿原B组REVISE实际消费者验收追加，明确局部物料、显式世界/环境两种语义，不重领、不新建工具、不改状态优先级、不推main。


## 2026-12-29 10:00｜所有者指定材质主线优先
[实际材质专项12条验收与分工](../batches/helium-material-first-20261229-1000.md)。沿本编号尚未解决的真实范围，保留已证原件、旧反例、已领取与WAIT；Helium仅做前置定向返修/证据，Neon联合消费范围已给用户提示词，待真实启动确认，避免重复整合。无新VW号，不改产品main。

## 2026-12-29 10:28｜新回执 REVISE（05:50实际材质组合/真实分片种子与非有限UV）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。


## 2026-12-29 11:03｜Neon 材质联合独验精准返修
[独立实证及前置分工](../batches/creative-material-realism-1-independent-20261229-1103.md)：真实四砖片aSem.y全变和3/4同世界点纹理坐标漂移，保持独立加工单元稳定锚/子几何身份。保留旧有限通过、状态/优先级/认领；按本号对应边界，缺依赖WAIT，不重复启动整个Neon联合包，产品main不动。


## 2026-12-29 11:07｜玩家反馈必须过关
[两项真实复现和优先工作包](../batches/creative-player-feedback-20261229-1107-grain-and-draw.md)。现真实0.28×2.4m木柱横纹与金属过密条纹，明确加工轴、真实材理防周期及采样防闪。沿本号边界补正反例，原认领/状态保留，不新造工具、不推main。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：真实board仍rev1但独立store rev2，undo复用rev2；绑定实际材质源、修订和加工锚，真实过滤实际缩放后的坐标。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

## 2026-12-29 11:50｜真实木柱端面仍错误
[真实三面WebGL2与一手木料研究](../batches/research-20261229-1150-wood-volume-faces.md)：显式y修复纵面方向，但顶面仍用规则条纹、solidPattern全部6面为true。依本号原范围完成M包同源材理、独立工艺与真实端面验收；原优先级/状态/认领保留，不另起工具或重复领，不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。
