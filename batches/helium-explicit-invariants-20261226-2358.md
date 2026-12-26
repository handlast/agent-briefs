# Helium｜23:50资料转化：按显式不变量组织的12项（23:58发布）
所有者要求把错误按类别组织，不再只对单个用例打补丁，关键契约显式、普通内部计算不做无意义配置。此批为实际独验发现的8个第二轮反例、3个P3反例和1个P3输入前置，共12项旧编号；首轮14里的另6项仍在途，不重领。8项虽原历史反例8/8修好，但新的边界仍失败，必须修整类。遵守[强制自测合同](../HELIUM-SELF-CHECK.md)，高阶模型不启动。

## 三份原始资料
- Hypothesis 官方 Stateful tests：https://hypothesis.readthedocs.io/en/latest/stateful.html 。把动作串成真实状态序列，每步和独立简化预期状态对照并保留复现序列。借鉴方法，不强制引入依赖。
- D.R. Kuhn, R.N. Kacker, Y. Lei (2010), Practical Combinatorial Testing, NIST SP 800-142，DOI 10.6028/NIST.SP.800-142，https://csrc.nist.gov/pubs/sp/800/142/final 。组合覆盖降低穷举成本，但有限覆盖不是所有错误都通过，需独立预期结果。
- Playwright 官方 Visual Comparisons：https://playwright.dev/docs/test-snapshots 。实际截图基准需要同环境稳定输出，缺浏览器/合法参考时WAIT，不能自动更新基准或自行声明过去。

## 接单清单
|编号|类别|实际反例/缺口|明确契约与验收|
|---|---|---|---|
| [VW-582](../tasks/VW-582-three-shared-material-texture-ownership.md) | A 资源所有权 | 两套真实 Three registry 同一 Material，释放 registry A 后 B 的 refCount=1 仍 disposed=true。 | 所有权必须绑定真实对象且跨registry只允许唯一管辖或明确共享，外部dispose必须有合法所有权；同一对象多ID、同/跨registry、终末释放、失败和重复调用跑连续序列。保留已过的同registry旧反例。 |
| [VW-585](../tasks/VW-585-three-renderer-info-visual-lifecycle.md) | A 资源证据 | 普通假对象{info:{memory:{geometries:1,textures:2},render:{calls:3}}}被标为CAPTURED。 | 显式区分真实当前renderer采集与纯数据契约；离线合法数字最多STRUCTURE_VALID，不得冒充真实帧；无实际renderer保持WAIT_INPUT。真实身份/页/帧/设备/版本不可自报绕过；先旧负数回归。 |
| [VW-577](../tasks/VW-577-linear-layout-edit-constraint-session.md) | B 状态与输入 | propose({ghost:4}) 返回applied=true。 | 允许字段显式白名单；未知字段/错误类型/NaN拒绝且不污染state/history；用小独立参考模型连续生成锁定/提议/撤销/失败/恢复，保留旧锁定撤销修复。 |
| [VW-578](../tasks/VW-578-shape-projection-planar-decoration.md) | B 状态与输入 | 固定点索引99（只有3点）仍返回status:OK。 | 索引为有效整数且唯一、范围验证，固定集合与投影对象实际关联；测试未知/重复/非整数/别名与不共面冲突，明确不满足。仅虚拟装饰外观。 |
| [VW-580](../tasks/VW-580-shape-projection-locked-detail-alignment.md) | B 状态与输入 | fixedEnds=[99] 被接受且列为fixedPreserved。 | 两类索引指向实际存在点，固定/编辑冲突拒绝，有限2D点与维度明确；不改变原始数组，测试非法/重复索引、NaN及合法恢复。 |
| [VW-581](../tasks/VW-581-shape-projection-visible-residual-overlay.md) | B 状态与输入 | iterations=NaN,maxIterations=-1仍返回UNSATISFIED且budgetExhausted=false。 | 显式有效正整数预算/非负执行步、有限坐标和阈值，区分预算耗尽、未知、真满足；错误输入不能返回正常结论。 |
| [VW-174](../tasks/VW-174-building-constraint-grammar-schema-priority.md) | B 状态与输入 | 两个相同id:'a' 的 REQUIRED 约束 min/max 分别0..1与2..3，仍返回ok:true。 | ID非空唯一、枚举/边界显式；相同实际参数必需域冲突应判无解而非简单逐条检查。此前PREP_REVIEWED资料保留，仅修后续候选。 |
| [VW-177](../tasks/VW-177-building-opening-facade-edit-constraints.md) | B 状态与输入 | wall没有id、panel没有hostId仍接受，wallId未返回。 | 实际虚拟生成器宿主身份必须存在、类型合法且与面板匹配；负深度、NaN、重复ID、缺字段、错host、异ID重叠并集依次正反例。仅虚拟显示设计。 |
| [VW-281](../tasks/VW-281-paper-edgebreaker-attribute-id-sidecar.md) | C 编解码与身份 | invertPermutation([0,0]) 返[1,undefined]，无拒绝。 | 逆置换独立核定输入双射、缺失/重复/非整数/越界拒；实际图形属性位级往返（-0/NaN载荷有意义时不丢），保留原算法有限核。 |
| [VW-282](../tasks/VW-282-paper-edgebreaker-bounded-chunk-decode.md) | C 编解码与身份 | wrapChunk(payload,{chunkId:1})后将实际头部chunkId改为2，unwrapChunk返回2且认证摘要未拒。 | 明确整个块的身份/顺序和数据完整性合同，绑定必要头字段到可信预期或完整性检查；对篡改头、负/越界、截断、追加、正确往返做实际游戏展示数据反例，不涉及真实攻击或外部网络。 |
| [VW-293](../tasks/VW-293-paper-http-delta-base-identity-contract.md) | C 编解码与身份 | 显示资源epoch2已确认，commitVerifiedTarget({resourceId:'view',newEpoch:1,targetBytes:old,expectedTargetSha256:hash(old)})返回ok:true并降回1。 | 显式单调提交和同版本不可变；实际离线虚拟展示数据模型验证错基线、旧目标、重放、冲突版本、哈希、合法前进。无网络/实战，不把接收确认状态冒充正式客户端。 |
| [VW-412](../tasks/VW-412-paper-halide-actual-loop-footprint.md) | D 可复现输入 | VW412–418依赖/tmp/depth_nw01.json、facade_real.json、extrusion_in.json；附件缺原件和生成三份实际夹具的完整命令，验回卡住。 | 一次单独返回3份真实夹具或合法可重复生成的完整命令、版本/源码SHA/夹具SHA、格式与依赖；在空临时目录实际重建与校验，禁止使用mock。7项原报告环境待输入，不另造七个检查器。 |

## 共同交付
固定产品基线 c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388。每类先定义哪些是可接受数据/动作、谁消费、什么状态不变、拒绝后什么保持；至少3个独立反例含本轮旧失败，同时保留前次已通过反例，选择相互作用组合而非无限循环同一个实例。必要时同类用真实独立参考模型测试连续序列、错误后继续操作。若浏览器可用才交实际同环境A/B/A截图并保留源；无浏览器保持WAIT_INPUT。交各自独立patch与SHA/字节、正负例预期和执行输出、实际树和复跑命令。不得改生产main、推远端、擅自派代理、外联、启动高模或修改正式游戏；用户手动确认发送。P3剩余组另一路正在处理，勿重复。
