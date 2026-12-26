# Helium | 首轮强制自测试点，14项独立反例返工（2026-12-26 23:46 北京）
所有者明确要求标记并测试。全部来源是真实独立复验的14个失败用例，不是凭空分配的新任务；不创编号，不改优先级，不重复领取其他在途任务。现有原件由执行端按原批次取用；缺原件诚实WAIT_INPUT。基线产品main c24d267347167d932f0bc8b84139ff7ddfd53852，tree 031f1e56c44b5c59385326641c1f3e8a7841e388。参见README独验 23:34及23:35–39 记录。全程采用[强制自测合同](../HELIUM-SELF-CHECK.md)。

|编号|失败及修复目标|
|---|---|
| [VW-174](../tasks/VW-174-building-constraint-grammar-schema-priority.md) | validateGrammarSpec({schemaVersion:SCHEMA_VERSION,intent:'residential',width:10,depth:10,floors:1,constraints:[{id:'x',priority:'INVALID'}]}) 返回 ok:true,requiredCount:0,softCount:0。 → 必须拒绝未知优先级且明确错误；同时检测重复约束id、NaN/非法范围与不可满足必需约束，不得忽略再宣称有效。旧PREP_REVIEWED稿保留，当前新候选REVISE。 |
| [VW-177](../tasks/VW-177-building-opening-facade-edit-constraints.md) | validateFacadeOpenings({id:'w',width:4,height:4},[{id:'p',hostId:'w',x0:0,y0:0,x1:1,y1:1,depth:-1}]) 返回 coverage:0.0625。 → 负深度拒绝，合法重叠面并集保持正确；NaN、错误宿主、重复ID、边界外输入继续拒绝。只做虚拟显示规划，不代表真实建筑/游戏碰撞。 |
| [VW-181](../tasks/VW-181-building-editor-gesture-constraint-feedback.md) | 真实createDimensionEditor()；stage({frontageW:24})成功；stage({lotDepth:-1})无效；commit() 竟返回ok:true并提交24。 → 无效stage必须清除/失效旧待提交值，commit拒绝、原几何/版本不变；再测取消、连续成功/失败、撤销后旧pending不存在。 |
| [VW-561](../tasks/VW-561-preview-command-atomic-group.md) | 真实createAtomicAppearanceGroup()；同一member先组A设0x112233，后组B设0x445566，调用A.undo()实际变13946823（旧色），覆盖了B。 → 旧命令拒绝或明确版本化冲突，不覆盖最新状态；正常按序撤销与其他成员未选状态保持；重复/跨楼错源组必须拒。 |
| [VW-564](../tasks/VW-564-preview-buffer-color-subrange.md) | 真实createColorSubrangeSession()；对同一member两次应用0x445566，第二次 uploadBytes=288，version 1→2。 → 无变化时不修改数组、不追加updateRange、不增version、uploadBytes=0；对真实不连续/共享范围报告限制或确证隔离；覆盖不同成员、恢复原色与非目标缓冲哈希。 |
| [VW-572](../tasks/VW-572-room-json-browser-adapter.md) | parseRoomJson({building_id:'b',cell:.4,furniture:[{id:'f',x:0,z:0}],portals:[{id:'p',bounds_xz:[1,0,NaN,4]}]}) 返回OK；缺 bounds_xz 抛TypeError。 → 拒绝非法或缺失门洞、反向/NaN边界并返回结构化错误而非异常；合法仓内MAGNET/Koen/QFRONT来源标未测绘；核重复ID、伪路径与来源缺失。 |
| [VW-573](../tasks/VW-573-preview-member-consumer-bridge.md) | 对seed11、17真实生成器的nw_01/core/main，position SHA确实不同；同 worldId/revision/building/memberId 的旧键仍 lookup.ok=true。 → 身份绑定真实场景版本/种子或独立生成摘要，变更前旧键不能命中不同几何；真实两楼、切seed、LOD变动、缺version与重复key反例；不得把任意自报版本当来源。 |
| [VW-575](../tasks/VW-575-preview-real-capture-handoff.md) | validateCaptureReceipt({pngPath:'nonexistent.png',rendererString:'WebGL fake'}) 返回READY_FOR_VISUAL_REVIEW。 → 不存在的文件、伪renderer、纯标签、复制A1均WAIT_INPUT或拒绝。只接受实际可核文件、真实采集身份与A1/B/A2文件来源；无浏览器保持WAIT，不伪造截图，不再扩自报字段工具。 |
| [VW-577](../tasks/VW-577-linear-layout-edit-constraint-session.md) | createConstraintSession初始totalWidth10,leftMargin1,rightMargin1，先propose({leftMargin:2})，再lock('leftMargin')，undo后锁定leftMargin被改回1。 → 锁定后旧历史冲突必须可识别，不得无提示改锁定值；按明确约定拒绝或先合法解除锁定，再处理redo；拒未知字段、无效提案不保留pending。 |
| [VW-578](../tasks/VW-578-shape-projection-planar-decoration.md) | projectPointsToBestPlane([[0,0,0],[1,0,0],[1,1,1],[0,1,0]],{fixedIndices:[0,1,2,3]}) 输出不共面原值但maxResidual=0。 → 不能以忽略固定点方式报零误差；不共面全锁冲突明确拒绝或标不满足、量化真实残差；合法平面/自由点/边界输入性能和原始虚拟装饰数据保留。 |
| [VW-580](../tasks/VW-580-shape-projection-locked-detail-alignment.md) | alignDecorationSeam([[0,0],[1,1]],[0,[NaN,0]]) 返回aligned=[[NaN,0],[NaN,1]]（JSON null）。 → 非有限输入、非整数/重复或无效索引拒绝且原候选不变；检查固定端点不变、合法独立虚拟装饰编辑、跨对象不串联。 |
| [VW-581](../tasks/VW-581-shape-projection-visible-residual-overlay.md) | computeResidualOverlay([[0,0]],[[NaN,0]]) 返回 WITHIN_TOLERANCE、violations=0、maxResidual=NaN。 → 非有限残差/阈值/迭代数据拒绝，不得出现NaN也满足；合法数据超预算与无改变两类状态准确；从真实原始/候选点算而非自报。 |
| [VW-582](../tasks/VW-582-three-shared-material-texture-ownership.md) | 实际Three MeshBasicMaterial 同一对象 register('a',mat,'material') 和 register('b',mat,'material')，ownerA/B各acquire，release(ownerA,'a') 结果b.refCount=1但b.disposed=true。 → 同一个实际引用不能被独立所有权重复登记，或必须统一计数；释放a禁止销毁b仍使用的资源；末尾一次真实dispose，重复释放、对象别名与跨registry/错误owner不可错计。仅展示资源。 |
| [VW-585](../tasks/VW-585-three-renderer-info-visual-lifecycle.md) | captureRendererInfo({info:{memory:{geometries:-1,textures:NaN}}}) 返回CAPTURED，geometries=-1,textures=NaN。 → 假renderer/非法计数不能判真实捕获；缺真实浏览器上下文、非有限/负计数、不同采集上下文diff均WAIT_INPUT/拒。真实 renderer.info 仅是实际计数非显存/GPU耗时。 |

## 执行顺序
先P1 564/573/575/582、其他现有P1按索引；其余同类并行。旧174资料保留、当前候选返工。交付前每项真实正例、至少3个适用独立反例（必须含上述旧反例一项）、预期与实际、实际复跑命令、无环境仅WAIT；根随后独立复验。允许按两封各7项发送，所有者确认。只做获指派的虚拟游戏展示与建造前置，不改产品main，不自行启动高模，不外联。
