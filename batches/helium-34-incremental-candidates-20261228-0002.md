# 34项可并行增量候选｜用于夜间5个同类工具封装池（2026-12-28 00:02 北京）
所有者明确要求先按最需要的方向积累几十份补丁，并增加正反例硬门槛。这里只安排现有原号的有限增量，不重做已通过功能、不另造编号，不把34份补丁当34套工具。本批由所有者指派Helium蜂群，先检查既有领取状态和原件，未具备真实输入或已领取时跳过/WAIT，不能重复领取。此前八项及14项冷启动不在本批范围内，605/619/620/538保留Dot真联合，不抢任务。

每组以当前已锁定真实原件/仓库版本和全组预期共同入口为起点；复用现有 GUIDE、VW425、R3及11套真实工具，单件不依赖其他未收到候选。所有任务按 [强化自测合同](../HELIUM-SELF-CHECK.md) 实际执行，单件至少5个独立正例、8个独立反例；高风险共有接口/事务/来源/验收器至少8正12反；每组真实联合至少6正8反（已具备真实原件时）。历史反例必须复现、至少一个可捕获故障、A/B/A与未选对象/真实源。按独立案例计数，禁止循环凑数、假资源、自己签字的证据。缺依赖/真实样本统一标WAIT_INPUT或PARTIAL，交可用核心和适用范围而非假通过。

## 领取任务表

### A｜语义选择和局部定制（6项）
- [VW-457](../tasks/VW-457-paper-interactive-grammar-hierarchy-real-source.md)：真实层次和来源：伪role/seed/范围重签仍过，读R3真正记录，缺parent如实未知。
- [VW-458](../tasks/VW-458-paper-interactive-grammar-exact-instance-locator.md)：真实成员定位：旧rule/scene revision与分隔符碰撞，严格当前源身份及可逆地址。
- [VW-459](../tasks/VW-459-paper-interactive-grammar-semantic-multi-selector.md)：仅此前未支持的楼层/立面/材质消费：已验role/LOD不重做，真实标签接口缺失则WAIT，勿仿造605。
- [VW-461](../tasks/VW-461-paper-interactive-grammar-local-overrides-persistent-derivation.md)：局部覆盖：白名单字段、独立值、重复和真实宽度变化后防错绑，保留已过部分。
- [VW-463](../tasks/VW-463-paper-interactive-grammar-shared-edit-message-contract.md)：仅虚构编辑的离线命令账本：同ID异payload、跨scope、旧rev、ghost和非法值拒，保留合法命令。
- [VW-464](../tasks/VW-464-paper-interactive-grammar-independent-editability-contract.md)：P0只准备实际编辑消费者对VW425的联合调用小增量：真实B/独立A2，拒复制重签，不重建验收器；若已有该原号在执行则跳过。

### B｜局部显示编辑和可见回退（8项）
- [VW-561](../tasks/VW-561-preview-command-atomic-group.md)：旧组undo覆盖较新组颜色，应用、取消、撤销须使用共享事务次序。
- [VW-562](../tasks/VW-562-preview-command-history-cursor.md)：既有历史内核只补真实当前编辑入口的redo/分支/旧引用交错，已验历史勿重写。
- [VW-563](../tasks/VW-563-preview-buffer-member-spans.md)：真实bakeSector拾取到属性/索引范围，错LOD偏移、多边形边界及变更前后旧身份失效；不自报范围。
- [VW-564](../tasks/VW-564-preview-buffer-color-subrange.md)：已有真实颜色相同第二次上传288B，改为无变更零上传/版本不动，真实受影响范围。
- [VW-565](../tasks/VW-565-preview-buffer-capacity-lifecycle.md)：已验几何释放范围不重做，只准备真实候选跨几何容量变化与局部颜色编辑的组合消费及保留旧读者。
- [VW-566](../tasks/VW-566-preview-variant-role-catalog.md)：真实调色方案未独立持有paletteColors/spec/instances；再改新副本不回写原楼，保留合法色。
- [VW-567](../tasks/VW-567-preview-variant-override-precedence.md)：真实dispose后还能setLocalOverride改buffer，终态拒绝及恢复重开，保留真实索引定位。
- [VW-568](../tasks/VW-568-preview-variant-instance-isolation.md)：同一模板两个实际实例外观/撤销隔离，当前共享对象只读，不重做STYLE-SOURCE-1。

### C｜街区种子与玩家局部编辑（7项）
- [VW-465](../tasks/VW-465-paper-layered-city-district-plan-source.md)：真实47地块/274街景，合法null cornerYaw及完整源、地块/街道身份，拒伪seed/道路hash。
- [VW-466](../tasks/VW-466-paper-layered-city-editable-layer-composition.md)：真实未编辑楼与自动底图、玩家覆盖独立；受保护邻地重叠被旧方案接受，不能允许任意绕过。
- [VW-467](../tasks/VW-467-paper-layered-city-rigid-region-move.md)：合法真实局部刚体变换及逆；旧yaw差53.858度，拒剪切/NaN/未知成员，保持实际边界/未选对象。
- [VW-468](../tasks/VW-468-paper-layered-city-topology-changing-merge.md)：真实可编辑静态街区拓扑局部拼接；只用已有合法地块/边与实际生成输入，分开覆盖冲突和撤销，缺证标WAIT。
- [VW-469](../tasks/VW-469-paper-layered-city-parcel-and-frontage.md)：实际虚构都市60栋沿街朝向使用引擎yaw和真实人行道入口关系，旧45/60拒、远路/相切/负宽误接受。
- [VW-470](../tasks/VW-470-paper-layered-city-anchored-region-assignment.md)：真实再生成30锚及局部编辑保留、跨world和重复ID拒，不能静默改锚/分割。
- [VW-471](../tasks/VW-471-paper-layered-city-dirty-region-budget.md)：真实重建局部范围与计算成本，旧漏边丢388/388/579、NaN绕过、预算超仍全遍历；固定输出与独立BFS真值。

### D｜图语法与可组合构件（7项）
- [VW-537](../tasks/VW-537-paper-example-graph-grammar-actual-example-graph.md)：真实965构件候选关系中无已证实共边；禁止AABB/ghost冒充真实面邻接，准备实际端口关系供538后续，538本身不重派。
- [VW-539](../tasks/VW-539-paper-example-graph-grammar-local-similarity-canonical.md)：有限本地匹配签名保留，补有向关系、空标签拒、真实源/端口的等价和不等价。
- [VW-540](../tasks/VW-540-paper-example-graph-grammar-cycle-aware-rule-induction.md)：真实闭环轮廓和独立几何检查，拒孤立节点+三角环冒充closed_contour；仅虚拟外观轮廓。
- [VW-541](../tasks/VW-541-paper-example-graph-grammar-angle-graph-coordinate-fit.md)：三同向段超大容差假闭合；实际有界容差、闭合与自交独立几何检查。
- [VW-542](../tasks/VW-542-paper-example-graph-grammar-style-aware-decoration-rules.md)：真宿主与端口适配；省略valid_hosts不得接受ghost，不重做652。
- [VW-543](../tasks/VW-543-paper-example-graph-grammar-bounded-rule-variation-and-user-locks.md)：相同值不得宣称变化；真实合法范围/随机种子、用户锁/无解，保持玩家自由。
- [VW-544](../tasks/VW-544-paper-example-graph-grammar-independent-graph-grammar-acceptance.md)：拒复制A1/七伪缓冲和ghost B，只复用425真实生成及独立真实几何验收，不新验收框架。

### E｜自由造型约束与饰件几何（6项）
- [VW-576](../tasks/VW-576-linear-layout-required-priority.md)：已有约束求解内核；玩家硬约束只限合法几何/玩法可读，审美软偏好可忽略；真生成器端口可用才联合。
- [VW-577](../tasks/VW-577-linear-layout-edit-constraint-session.md)：现锁定leftMargin撤销改回旧值，锁定/取消/非法值与同一事务组合检查；不重做636/657。
- [VW-578](../tasks/VW-578-shape-projection-planar-decoration.md)：旧固定四个非共面点报告maxResidual=0，真实不共面残差、无解与固定点不变；仅装饰显示。
- [VW-579](../tasks/VW-579-shape-projection-regular-ornament.md)：保留已有圆/矩形有限拟合，真实装饰轮廓的误差/源身份与失败恢复；不重做已归档curved trim。
- [VW-580](../tasks/VW-580-shape-projection-locked-detail-alignment.md)：真实接缝与固定端点；NaN产生非有限坐标旧反例，验证端点、回退和相邻件。
- [VW-581](../tasks/VW-581-shape-projection-visible-residual-overlay.md)：NaN误标WITHIN_TOLERANCE；真实合法残差图/输入验证及非有限/缺实际显示证据记录WAIT。

## 如何把34份候选变成有价值的工具
- A：目标一个真实源→语义选择→局部覆盖→事务/恢复工具；P0通用验收保留现有425。
- B：目标一个真实局部显示编辑/属性上传/资源恢复模块，与旧EDITOR-GESTURE及STYLE-SOURCE分清共享责任；C：目标一个种子街区编辑和局部范围合同；D：目标一个真实局部语法接口；E：目标一个自由造型局部约束/装饰可编辑模块。真实接口不通则精准报告，不能硬合。以上只是5个候选封装池，不是5套已经可用工具。
- 每组交单独补丁/清单/联合报告；精确原件基线、候选tree、patch SHA256/bytes及逆向；对原号实际未支持的功能用独立薄适配。旧基线不相同时明确依赖与复跑，不能伪称同基线联合。每项先实际调用并给最短例子；失败要保留真实可用部分，写REVISE/PARTIAL/WAIT_INPUT，禁止为额度写无用工具。
- 点发送由所有者手动操作，所有组可分别回传。夜间Dot收到才封装，先605，随后619/620/538与上述可用组，标准速度Astra按实际额度。未获批准不推生产main，不更改权威生产/物理/碰撞、现实世界结构或武器相关系统。凡展示输入均为虚构游戏用通用静态几何和编辑。没有屏幕/浏览器/原生GPU/生产证据就明示未验。
