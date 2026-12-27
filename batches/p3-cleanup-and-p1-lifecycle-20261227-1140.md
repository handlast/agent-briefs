# 北京11:40–11:45｜P3清账与P1显示生命周期独立复验

29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。

## P3
原221项状态22 READY、39 PREP_REVIEWED、113 PARTIAL、26 REVISE、21早期未确认；这22个READY全部已提交并经审查，现在0 READY、39 PREP_REVIEWED、131 PARTIAL、30 REVISE、21早期未确认。不是221全通过，更不是都要返工。531–535旧源已在OCC-DAG-1限定封装，新版仅候选，不重复造包。

- [VW-531 稀疏八叉树占用基线](../tasks/VW-531-paper-sparse-voxel-dag-octree-occupancy-reference.md)：PARTIAL：原正反测试5/5，真实4层SAT代表占用样本可保；新版本不覆盖已封OCC-DAG-1。共同capture loader只核自报哈希，需R3真实源；GPU/运行WAIT。
- [VW-532 自底向上相同子树合并](../tasks/VW-532-paper-sparse-voxel-dag-bottom-up-subtree-sharing.md)：PARTIAL：4/4原测真实捕获，有限DAG重建；原OCC-DAG-1已采用旧版，不重复封装；真实来源绑定/性能收益仍待实测。
- [VW-533 紧凑节点表与独立完整解码](../tasks/VW-533-paper-sparse-voxel-dag-packed-node-table-and-decoder.md)：PARTIAL：4/4真实捕获、有限序列化与往返；旧版已在OCC-DAG-1，避免重复；不把自报hash作可信来源。
- [VW-534 共享数据中的空间路径及观察来源](../tasks/VW-534-paper-sparse-voxel-dag-spatial-path-and-provenance.md)：PARTIAL：3/3真实捕获有限路径身份，旧版已封装；尚未与真实眼睛运行绑定。
- [VW-535 分区构建、共享率和资源预算](../tasks/VW-535-paper-sparse-voxel-dag-chunk-build-memory-budget.md)：PARTIAL：3/3真实捕获成本合同，旧版已封装；测量仅CPU，不能宣称实际收益，来源须R3。
- [VW-536 真实静态场景派生占用的独立A/B/A](../tasks/VW-536-paper-sparse-voxel-dag-independent-occupancy-ab-gate.md)：REVISE：旧4/4同rev独立重采测试过；把A1整个目录复制到另路径仍run_aba_occupancy_gate SELF_CHECK_PASS；真实新scene_revision=3但七缓冲相同报source diverged。区分源几何相等与观测身份，绑定真实独立采集，不靠同路径/记录SHA。
- [VW-545 眼睛真实静态稀疏查询键合同](../tasks/VW-545-paper-perfect-spatial-hash-actual-static-sparse-key-contract.md)：PARTIAL：4/4真实捕获稀疏键原测，源loader自报hash边界；保留有限CPU键集合，非真正可见/GPU。
- [VW-546 有限域无冲突偏移表构建](../tasks/VW-546-paper-perfect-spatial-hash-bounded-offset-table-construction.md)：PARTIAL：3/3真实样本静态哈希内核，源身份、完整路径/适用范围未验。
- [VW-547 缺失键判定与完整负载回读](../tasks/VW-547-paper-perfect-spatial-hash-membership-and-exact-payload.md)：PARTIAL：3/3真实样本查询内核，来源限制；GPU/Rust与实际生产索引WAIT。
- [VW-548 空间相干查询与访问局部性实测](../tasks/VW-548-paper-perfect-spatial-hash-spatial-locality-trace.md)：PARTIAL：2/2真实输入空间访问轨迹，有限CPU参考，不宣称实际加速。
- [VW-549 二进制偏移表与记录表编码](../tasks/VW-549-paper-perfect-spatial-hash-binary-table-codec.md)：PARTIAL：2/2真实输入编解码，有限静态源/往返，未生产接入。
- [VW-550 静态快照版本失效与安全重建](../tasks/VW-550-paper-perfect-spatial-hash-revision-and-immutable-snapshot.md)：PARTIAL：3/3真同rev重采及旧snapshot不匹配拒；rev3同几何拒旧snapshot符合版本约束；只在真实源确认时可用，不假称GPU与完整可变城。
- [VW-551 构建成本与内存盈亏点](../tasks/VW-551-paper-perfect-spatial-hash-build-memory-cost.md)：PARTIAL：2/2真单栋双楼基准；10/30栋/Rust/GPU收益仍WAIT，不以理论判断。
- [VW-552 真实只读稀疏索引独立验收门禁](../tasks/VW-552-paper-perfect-spatial-hash-independent-real-sparse-index-gate.md)：REVISE：原2/2复跑，A1复制目录仍run_psh_aba_gate SELF_CHECK_PASS；独立A2 rev3七缓冲等值仍报source divergence。必须以真实采集来源/身份和语义对照独立验，而非路径/record SHA。
- [VW-553 固定机位深度图实际来源与坐标合同](../tasks/VW-553-paper-layered-depth-images-actual-pinned-view-depth-source.md)：PARTIAL：2/2真实捕获软件投影/静态数据，真正可见/像素/GPU未证。
- [VW-554 像素反投影与多视图坐标变换](../tasks/VW-554-paper-layered-depth-images-depth-reprojection-coordinate-reference.md)：PARTIAL：2/2真实捕获软件视图与层身份，三角样本不是真实像素。实际源绑定待R3。
- [VW-555 多次可见采样的分层记录插入](../tasks/VW-555-paper-layered-depth-images-visible-sample-layer-insertion.md)：PARTIAL：2/2真实三角投影层核心，有限样本、未原生GPU。
- [VW-556 变长深度层的紧凑表示与独立解码](../tasks/VW-556-paper-layered-depth-images-packed-variable-layer-image.md)：PARTIAL：2/2真实捕获软件层序列化/回退，原生帧缓冲未验证。
- [VW-557 视图变换后的采样覆盖范围与缺口标记](../tasks/VW-557-paper-layered-depth-images-resampling-footprint-and-coverage.md)：PARTIAL：2/2真实采样可保，遮挡覆盖不等实际像素/可见；仅CPU样本。
- [VW-558 静态显示预览的深度顺序与合成对照](../tasks/VW-558-paper-layered-depth-images-preview-layer-ordering-composite.md)：REVISE：原2/2通过，但depth_z=NaN仍进入排序并合成(0.5,0,0.5,1)；拒无效/非有限深度与不确定排序；保留正常alpha核心。
- [VW-559 静态多视图缓存的误差和资源盈亏点](../tasks/VW-559-paper-layered-depth-images-view-reuse-resource-budget.md)：PARTIAL：2/2实际软件投影成本工具，不能宣称真实GPU收益；保留有限预算比。
- [VW-560 新机位静态预览的独立证据门禁](../tasks/VW-560-paper-layered-depth-images-independent-new-view-evidence-gate.md)：REVISE：原2/2过；A1复制到新目录仍SELF_CHECK_PASS，A2 rev3七缓冲相同报source mismatch；根不承认独立A/B/C/A2。必须绑定真实采集流程与候选新视角，GPU等WAIT。
- [VW-606 街区切换时界面配置与实际场景一致](../tasks/VW-606-city-preview-config-publication.md)：REVISE：实际同seed/count/preset改geo=false被sameBuildConfig误去重（geo仍true）。更严重：真实scene/createCity，onConfigPublished抛错后返回fail但state.seed=17，旧scene已dispose、新scene从scene移除，children=0。需发布先后明确，回调异常不破坏已提交场景，旧资源仅一次释放。
- [VW-607 城市预览构建中途失败的资源收尾](../tasks/VW-607-city-preview-construction-unwind.md)：REVISE：真实Geometry dispose事件监听抛错，unwind中断；更早已跟踪资源事件0，第二次unwind=0且disposed=true，漏回收。逐资源finally并聚合错误、关闭后拒track，保留真实资源清单。独立buildCityWithUnwind只是阶段子集，不冒充完整createCity。
- [VW-608 真实城市对象释放后的终态保护](../tasks/VW-608-city-preview-instance-terminal-state.md)：PREP_REVIEWED：真实createCity包装后重复dispose只1事件，旧wrapper.setFlags拒；限调用者仅持受控wrapper，未封装原生UI/直接raw引用。
- [VW-609 昼夜预设与新阴影纹理原子切换](../tasks/VW-609-city-preset-shadow-transaction.md)：REVISE：真实city注入只含有效tex但缺U/V等的影子烘焙结果，stage2抛异常，preset已day、oldSun与oldTexture均不再持有；全量核新结果、事务恢复/候选释放，不能假称原子。
- [VW-610 玩家预览显示开关的完整合法状态](../tasks/VW-610-city-feature-option-validation.md)：PREP_REVIEWED：真实city合法patch geo=false保留完整布尔flags，uniform有限；旧直接setFlags非有限例由包装修复，范围只验证调用guard的路径，不改真实入口。
- [VW-611 基准或场景循环失败后恢复玩家状态](../tasks/VW-611-city-preview-benchmark-cancel-recovery.md)：REVISE：getState首次抛错在try之前已设置activeRunId，随后运行RUN_ALREADY_ACTIVE永久卡住；snapshot/初始set/恢复/重建异常均保证finally释放run所有权，明确恢复失败不假称成功。
- [VW-612 虚构建筑宽深参数配方保存与重开](../tasks/VW-612-editable-building-recipe-source-roundtrip.md)：REVISE：与真实FREEDRAW宽深6–40合同不兼容，save+materialize接受80m×4m并生成1039构件；expectedSourceVersion可省略的材质化不核源版本；绑定真实已支持域、源和完整七缓冲，不冒充可直接复用保存。

原357编号候选账本新增24个未封装编号（5个531–535已在旧包，排除重复），粗筛**381**：58 PREP、234 PARTIAL、89 REVISE。不能把原件文件数、任务状态和可直接采用混淆。先采用有效核心，不改生产main、不擅自发新编号或重做原工具；旧清单见[11:37候选账本](packaging-backlog-20261227-1137.md)。