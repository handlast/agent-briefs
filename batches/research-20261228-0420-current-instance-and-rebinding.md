# 2026-12-28 04:20 北京｜精确构件定位、重生成和旧选择失效

产品 main c24d267347167d932f0bc8b84139ff7ddfd53852 不变；归档 eaf72cc0ed0c5b6e14d0d0d3633c861b86ee9652（17套）。本轮核对三个新技术资料和现有工具接口，未运行新测试、未新增编号或派出外部任务。

## 三源 #294–296
- #294 Rust slotmap 1.1.1，[库官方文档](https://docs.rs/slotmap/1.1.1/slotmap/)。带代际的键能够识别同存储位置的旧值，但不同容器键串用并不能自动检测；版本回绕也是明确边界。借鉴“位置可复用、旧对象引用不复用”的模型，不能凭整数/哈希/名字宣称跨会话唯一。此处不迁移 Rust。
- #295 EnTT，[作者项目 Entity 文档](https://github.com/skypjack/entt/blob/main/docs/md/entity.md)，Registry、Snapshot loader、Continuous loader。对象释放可回收原标识但通常递增版本；完整空目标快照与增量加载有不同的映射语义，后者需要明确原到新对象映射及其生命周期。不引入 ECS，不把恢复配方当作恢复同一活动引用。
- #296 LLVM 项目，[ValueHandle.h 原始接口与说明](https://llvm.org/docs/doxygen/ValueHandle_8h_source.html)，[AssertingVH](https://www.llvm.org/docs/doxygen/classllvm_1_1AssertingVH.html)、[WeakTrackingVH](https://llvm.org/docs/doxygen/classllvm_1_1WeakTrackingVH.html)。存在明确失效和显式跟随替换两种引用策略；会跟随替换的引用不应作为稳定查找键。借鉴语义，不移植编译器或复制其 API。当期三个均为官方技术资料，无论文 DOI，核对当日可见文本；不承诺这些项目工具性能可复现。

## 当前项目的不同身份（取自已归档真实接口指南）
- 605 `generateTaggedBuilding` 返回原始记录，具有对象代 objectRev、内容版本 geomRev 和源码版本 sourceVersion；`validateTagsAgainstBuilding` 通过真实原件与同模块身份核对。**自洽旧原件仍可验证为旧源，不代表它是 HOST 当前代。** 真正当前态由 HOST 的 current/实际构件对象、`host.validateAnchors` 与 PREVIEW 的活动桥限定。
- PREVIEW `getMemberKey`/ `lookupMemberByKey`、`readBuffers`、`memberAt` 属于当前载入实例和活动LOD，重新 load/host.edit 后旧桥失效。可保存配方/用户描述但它不是活动引用。显示壳派生构件无605标签；宽深改变后尚 UNVERIFIED，不为这些对象发“真实源”键。
- ENGINE 活动 indexStart/end 是当前绘制索引的半开区间，不是对象身份。其独占静态颜色会话不能与其他写者并行；BAKE_MATCH 仅创建时内容一致，不是打开后持续几何未变证明。选择读取不应隐式创建写色会话。

## A1 457/458/459：先将定位与语义读取成为一个真实消费入口
本次刷新后的最小可交付切片（保持 [02:50 准备](research-20261228-0250-identity-path-and-edit-contract.md)）。既有 PARTIAL 不提前升级。
1. 从 `plannedRecipe(seed,1,0)` 取得实际规划配方，`session.load(...,lod)` → `bridge.getHost/getRecord` → 已验当前对象和真实标签。保留原 457 层次核内可验证计数、458 真实可逆位置、459 真实 role/LOD 过滤，调用当代现有函数。仅支持该入口实际提供的楼层与立面，未提供列或完整派生树时明示不支持。禁止再开独立 registry 或以 `f999` 等ID文字认定标签。
2. 定位地址为描述符：同名/同几何只表示候选相似，永不自动赋予写权限。查询必须经过当前桥并与实际 sourcePart、605 tag、活动范围闭合相符；拒绝重复、跨源或未知选择条件，不以0/空数组掩盖字段错误。无单层/面标签的 multi/NOT_APPLICABLE 保留真实语义。
3. 独立测试顺序：三 seed11/17/23，至少 macro/detail 两种 LOD；对比直接读取已核 labels 与实际活动范围的独立交集。测试(1)原对象合法当前；(2)两个独立同seed同几何实例，key不互通；(3)另一seed同名楼；(4)合法高度重生成后旧对象仍可在605原上下文验证，但不能被新HOST使用；(5)恢复null内容回到A但旧A键失效；(6)隐藏LOD与可见LOD；(7)显示派生件无源标记；(8)旧配方/复制标签、重复键、假f999/未知查询条件。以上为待跑矩阵，不是已通过数。
4. 可以用 PREVIEW 已有 `memberAt` 和 HOST 的 `anchors` 作为两个真实只读消费者共同验证；不同消费者不能独立重生楼体来伪造共享身份。若暂无真实可传递入口，保留局部PASS及诚实WAIT，绝不改旧R3/VW425 pin。

## A2/A3 后续判定
- 461：把稳态的可保存配方/定位描述与仅在当前有效的运行期引用分开。允许用户确认后以新当前源重选、重新应用合法显示色；不得默认把旧覆盖跟随同名新成员。若无法唯一确认新目标则冲突/待选，旧值保持，计数历史不增加。不声称任意几何/跨进程持久复绑已支持。
- 464：必须实际独立创建/执行 A1、B、A2；独立会话的内容相同可用于后续比对，不等于引用相同，反之不同自报 token 也不证明独立执行。比较真实几何、色、法线、UV、语义、活动索引、triangle_member 和全部目标外保留；用 A2 新钥匙检验旧A拒绝且当前A成功。继续保留原三seed假A2、错源和伪索引历史反例。旧R3严格门禁不改，当前真实新源尚无正式完整认证时报告限定PARTIAL/WAIT。

此次仅为458/461/464三现有项追加代际和重新定位测试细则，避免在已有任务堆积之上重复编号。原 A 组六份回执与联合树证据见[00:41 独立复核](cold-start-and-batch-a-review-20261228-0041.md)。未新验证。21页邮件无新增，额度04:16仍4%/周44%，预计05:47正常刷新前不启动高级模型。累计296来源、652任务。
