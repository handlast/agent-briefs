# Helium｜真实建筑预览交互补充批（2026-12-26 22:44 北京）
所有者明确追加任务，**只领本批8项**；既有编号不新建、不改变优先级或验收状态。前一批449/450/451/452/454/455/456及22:09八项已回稿，不重复领；453仍待前置，不做角色攻击或现实损伤模型。高阶模型不启动。

共同固定基线：handlast/vector-world `c24d267347167d932f0bc8b84139ff7ddfd53852`，tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。现成实际源 `web/tw-buildings/city/{district,grammar,bake,render,app,streetscape}.mjs` 和已入主线 VW425/R3；实际调用 planDistrict → generateBuilding → bakeSector，从 seed11 的真实建筑和至少另一不同建筑取材。凡需要三层青檐独立样板才能运行者仅在所有者确实提供该候选时使用；本批不依赖未入仓候选。八项可以分别跑，交各自独立新增的预览目录 `web/tw-buildings/research/vw-ID/` 或必要独立模块/测试，不改现有生产文件。旧补丁原件若可取则复用，拿不到不能假称复用。

| 编号 | 优先级 | 本轮实际交付，非新离线审核器 |
|---|---|---|
| [VW-458](../tasks/VW-458-paper-interactive-grammar-exact-instance-locator.md) | P2 | 真实生成器成员到可点击对象的只读选中预览：点选可见窗框/墙/屋顶绘制面，显示真实完整ID、源世界/版本，旋转换机位后还能定位同件；未知/旧revision不误选。交实际两楼点选截图与可运行入口。 |
| [VW-459](../tasks/VW-459-paper-interactive-grammar-semantic-multi-selector.md) | P2 | 真实成员列表上的语义选区与高亮：按真实角色、可证楼层/立面或材质筛选，至少三种，逐件高亮。现有生成器无对应标签时显示不可用，不从ID字符串猜。与458单件点选区分，独立完成。 |
| [VW-181](../tasks/VW-181-building-editor-gesture-constraint-feedback.md) | P2 | 在实际城市预览独立页面上做尺寸编辑交互：两种已支持的真实参数调整、输入合法范围及无效说明、预览取消和撤销；通过现有生成入口产生真实可见几何结果，不假装生产编辑器。冻结待提交值，失败不改上次画面。 |
| [VW-466](../tasks/VW-466-paper-layered-city-editable-layer-composition.md) | P3 | 从 planDistrict 真实地块做手工外观/布局编辑层；独立预览允许修改一个地块的合法非物理展示参数、撤销可复原，其他地块成员不变；保护地块不被覆盖。实际画面 A1→B→A2，而非仅生成JSON。 |
| [VW-272](../tasks/VW-272-paper-furniture-layout-locked-objects-proposals.md) | P2 | 使用仓内实际家具/房间源（如存在）做一个可见家具布局提议面板：锁定桌/柜后未锁家具可选两种方案，独立撤销恢复。缺实际房间则WAIT，不造示例房间冒充真实源。 |
| [VW-269](../tasks/VW-269-paper-furniture-layout-semantic-use-clearance.md) | P2 | 独立家具预览把真实家具的朝向和虚拟使用区域以可切换辅助线显示；旋转时同步，门附近显示冲突而不修改权限。仅游戏设计辅助，非现实规范，不声称可行走或碰撞通过。 |
| [VW-321](../tasks/VW-321-paper-vector-texture-layered-matte-material.md) | P3 | 独立实际城市材质预览：给真实选中墙面/装饰面显示两种原创同色系表面层叠方案，支持关闭回原版；真实开口/几何/源ID完全不变，同机位看清边缘，不用假阴影制造真洞。 |
| [VW-542](../tasks/VW-542-paper-example-graph-grammar-style-aware-decoration-rules.md) | P2 | 从真实窗台、门楣、檐口或栏杆的几何/语义端口中选择两类已存在有效端口，生成可切换装饰候选并在独立预览显示；不支持的端口明确拒绝，禁重复覆盖。是通用挂接，不为某一栋单写分支。 |

## 回执合同
每项独立纯文本patch、SHA256、字节数、精确基线/候选tree、真实输入/实际调用链、复跑命令及限域正负例；有浏览器则附实际A/B或可交互截图、原始渲染产物和入口。不以生成器自报、合成数据、假PNG清单冒充效果；缺Node/浏览器/样板就明确WAIT_INPUT，不另起一个工具凑数。若原方案不安全或不兼容则保留原始材料、最小范围说明，不允许绕过编译器或伪造权威。不得修改生产、实际游戏状态、碰撞、角色事件，不推产品main、不建远端分支/PR、不自行派代理。所有者手动确认发邮件，本批8项可一次汇总。
