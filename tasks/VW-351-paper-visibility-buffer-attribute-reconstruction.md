# VW-351｜论文拆解：按可见三角形恢复位置法线材质

状态：REVISE（17:50）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 方法来源及边界
Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)，[原文](https://jcgt.org/published/0002/02/04/paper.pdf)。借鉴先记录可见图元身份、再从几何恢复属性的思想。本任务针对 Vector World 眼睛的证据效率，不移植其完整延迟渲染器；仅做原创、受限离线或隔离诊断，不复制论文源码/图、不改变生产、碰撞/技能/引擎权威。与已归档遮挡和深度法线工具互补，并不等于新的运行时眼睛。

## 独立工作
原创有限透视/正交参考：从真实几何快照与合法 sample id 取得每顶点坐标、属性，恢复透视正确的插值，分别输出世界位置、几何法线、可获得的着色法线、UV、材质身份；禁止从法线猜材质或光照。独立约束变换、绕序、镜像和裁剪；区分缺少顶点属性与真正零值。

## 反例与验收
独立解析三角形与实际静态几何样本；至少1000点；相机投影/射线参考对比世界误差、角误差、UV误差、材料ID一致性。负例包括过期或外部索引、退化三角、非法w/NaN、反射矩阵、边界并列。未取到真实某种属性明确 PARTIAL，不能伪造颜色。

## 交付
- 仅新增独立的 `tools/vw_visibility_351/`、配套 `tests/test_vw_visibility_351.*`、`docs/research/VW-351-VISIBILITY.md` 中必要文件。不依赖本批未回执任务，不改生产，不自行派代理、不推产品或手稿仓。
- 固定精确基线及候选 tree；实际调用链与原输入来源/字节/SHA、受限合同、可直接复跑命令、独立参考与反例原始结果、性能实测环境和范围分开列。不要用由候选自身生成的期望值当独立验收，不用假数据填源缺口。
- 单独发送纯文本 `VW-351.patch`，报告 SHA256、字节数、测试通过/失败、PREP候选范围或PARTIAL/WAIT_INPUT原因；与其他任务4–10项批量回执，所有者手动确认发送。不用ZIP、不包含私人配置/日志。


## 2026-12-27 13:40 根独验
VW-351 REVISE：真实首个三角 snapshot.tri_id=999 存在map[0]，reconstruct_attributes(...,0)仍返回tri_id=0；必须绑定真实索引和版本。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

## 2026-12-27 15:50 EYE-STATIC-1 及属性域证据
保持 REVISE：原 tri_id 与 map键错配需拒；真实两栋三阶段共53244三角首/第二/第三法线一致、0退化/反向，因此仅当前平面样本可代表，后续非同法线面角必须区分域，不插值离散标签。 详[独验与三源](../batches/eye-static-1-review-20261227-1550.md)。

## 2026-12-27 16:10 R2 根独验
真实两楼居中坐标重建最大误差3.55e-15m/1.78e-15m，错key拒、法线分域有用；bool False被当0、bary=(-1,1,1)外推、NaN position令输出法线/位置NaN仍接受。保持REVISE，严格输入域和输出有限，并绑定现有真实EYE-STATIC-1源。详[两项真复验](../batches/eye-350-351-r2-review-20261227-1610.md)。

## 2026-12-27 16:40 联合返修根独验
REVISE：bool key、负bary、NaN等原例已拒；真实两楼首面中心3.55e-15/1.78e-15m。caller可同时伪造SourceBinding与entry源、填格式合法假hash，仍输出虚构位置；与350共同复用真实来源结构，已证透视/法线数学保留。 详[六项真复验](../batches/manual-style-eye-six-rework-20261227-1640.md)。不推产品main，不新编号。

## 2026-12-27 17:50 根独验
REVISE：旧bool/NaN/bary拒，数学内核保留；共享350 registry拒实际R3 schema且接受伪记录，非可信绑定。按真实公共数据合同修，不重造测试夹具。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。不推产品main、不新编号。

## 20:24 有限静态封装完成（PARTIAL）
真实EYE-SOURCE-2同次425采集、静态建筑来源/属性消费者已独立20/20，拒伪登记、真跨源/错版本，私有包树9c7c2e0a048daffd1ebaefecdbbf5acd5a097634。原求交、可见性及实战未采用，原完整任务未验收；不要重复静态已完成范围或将回件称为生产接入。[独验](../batches/eye-source-2-packaging-20261227-2024.md)。

## 20:50 已回件独立复核
R5实际共用注册器能接六真实R3，仍接受自签合成几何当来源；此R5不用于可信来源。现有EYE-SOURCE-2静态入口已验不重复，原PARTIAL。
[真实复核及三源](../batches/research-20261227-2050-repeat-edit-and-ownership-review.md)。按原号定向处理，不重复领取初版；仅虚构游戏静态显示/编辑。