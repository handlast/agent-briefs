# VW-568｜共享模板的独立实例外观选择

状态：READY（仅所有者指派后领取），优先级 P2；独立预览实现，不等其他候选。

## 来源
OpenUSD 官方教程 Authoring Variants，24.08 版本：https://openusd.org/24.08/tut_authoring_variants.html 。借鉴备选方案、局部覆盖强弱顺序、编辑层与合成导出分离；不引入USD依赖或照搬其完整优先级规则。

## 工作
从真实街景重复模板或两个同类真实窗框实例中选择重复资源，允许每个实例单独选择展示配色但共享不受影响的只读基础几何。使用现有 buildInstancedPropGeometry 或实际可用生成接口，仅展示副本，不能把回退全复制说成资源共享成功。

## 验收
两个真实实例A/B配色不同且同帧可见；改变A不得串到B，资源计数、共享底模哈希、释放行为及无支持实例诚实WAIT。分别统计实际CPU/GPU提交信息，不声称实测显存。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-568/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-28 00:50 B组增量独立复验（REVISE）
真实三seed 修改共享geometry.normal.array[0] 0.25 后verifyBaseIntact仍true。保留原本字典隔离，必须保护实际全属性/index及两真实实例资源消费/生命周期；与565/582共同。 8/8 原测保留；本失败实证详[本轮架构论文与B组联合反例](../batches/research-20261228-0050-shared-module-contracts-and-appearance.md)。先积累共同封装，等待所有者指派，不重复派、新编号或推main；真实运行/GPU仍按未测声明。


## 2026-12-28 02:50 封装准备补证（非新派发）
REVISE不变。先复用已验DISPLAY所有权/ENGINE范围，区别共享只读底模与合法独立外观；旧normal反例及position/normal/uv/color/aSem/index逐项完整性和实际资源释放需真实复跑。无共享实例则不假称通过。 详[三源与共同调用计划](../batches/research-20261228-0250-identity-path-and-edit-contract.md).


## 07:00 INSTANCE-APPEARANCE-1 已领取
真实5h30%周33%，唯一云Astra High Standard。568实际原8正12反过，但真实bakeSector normal/aUv/aCol/aSem四属性各独改均仍显示intact；只限静态真实显示实例/资源隔离与诚实共享、成本，底层统一已验接口，安全共享未证即WAIT。基于VARIANT-ROLE树5eeaca23，不另领，待独验。原优先级与生产main保持。


## 07:10 INSTANCE-APPEARANCE-1结案
第23套 INSTANCE-APPEARANCE-1 根独验。568限定静态PARTIAL，51项及额外seed59/61实际两视图48顶点改色；另一方七数组不动、实际normal篡改拒读/编辑，释放重借恢复，真实dispose事件各一次。旧四属性误报实证。独立快照14独立缓冲、跨实例共享0B，seed11 all双份1263168B仅发布副本；安全共享及收益仍WAIT，屏幕/GPU/生产/旧425 WAIT。不重复领、不变优先级或产品main。
[报告](../batches/instance-appearance-1-packaging-20261228-0710.md)
