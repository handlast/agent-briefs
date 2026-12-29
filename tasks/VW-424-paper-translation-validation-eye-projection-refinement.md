# VW-424｜向量编译器与眼睛的有限转换校验：眼睛投影记录与分页的有界无损验证

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
针对web/arena/typed_shape_eye.js的readBatch/page/makeShapeEye已存在实际观察代码，使用真实有限box/异形数据及可取得实际viewer capture验证读出的成员位置、方向、尺寸、来源、页边界；定义只读观察语义与有界输出，不依赖新IR/候选。区别旧盲读任务：这里比较有限原始输入与变换后记录的精确适用域。

## 验收与反例
实际renderer可合法抓取时至少同版本真实帧/静态观察；另独立小fixture枚举不同ID、负坐标、形状、区域边界、页大小1–32记录、重复游标、帧切换、缺字段/预算不足。绝不可将未知形状/截断当空；UTF-8字节与记录数实际测，降级保留来源和未知，真实屏幕像素/实战缺输入WAIT_INPUT。

## 交付
- 只新增 `tools/vw_translation_validation_424/`、`tests/test_vw_translation_validation_424.*`、`docs/research/VW-424-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-424.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。


## 2026-12-25 17:05 独立复验：REVISE
固定10a9fb36的补丁SHA/bytes/tree匹配。原1/1；真实基线makeShapeEye读取360单元（非浏览器）、360/52页，8cap真截断8/2页，旧capture过期。候选原记录没有id/capture_id直输FAIL；手拼ID后位置改999、尺寸负/材质9000、混帧重标、截8/360当无损、倒序/巨页/空页均PASS。需消费真实API捕获、源帧/页cursor/记录内容/字节与截断、非零整体覆盖，伪造与遗漏拒绝。 未接生产、GPU与实战WAIT_INPUT。只按该编号返工；不得把合成测试替代真实入口验证。交完整独立文本patch及复验报告。


## 2026-12-26 PR #3 替换返修独立复核：REVISE（P0）
- [替换候选PR #3](https://github.com/handlast/vector-world/pull/3)，head `218dec9e3306d1460468eb0c879743143a762e69`；该任务独立SHA/bytes/候选tree/新增文件manifest精确核对。
- 360真实Node眼睛记录仍可整体改id=99/draw=999/scene=fake_scene，VERIFIED_LOSSLESS 360，无拒绝，只有页内一致性而非真实帧绑定。
- 保留已修正功能、维持P0/REVISE；离线范围，GPU/实战WAIT_INPUT。不合入，不自动重新派发。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：凭空10项元数据、假pairings/布尔pixels通过，必须实际采集与真实独立A2。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。


## 2026-12-29 15:38｜玩家体验原号优先队列
[具体证据、范围与验收](../batches/helium-p012-playability-priority-20261229-1538.md)。保留原状态/P级/既有负责人；只在真实输入明确且无人领时领取，已领取增量转原负责人，P2人工；不重复M材质/G拖绘、共用验收器，不改产品main。
