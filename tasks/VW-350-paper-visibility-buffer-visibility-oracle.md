# VW-350｜论文拆解：独立可见性采样真值

状态：REVISE（17:50）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 方法来源及边界
Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)，[原文](https://jcgt.org/published/0002/02/04/paper.pdf)。借鉴先记录可见图元身份、再从几何恢复属性的思想。本任务针对 Vector World 眼睛的证据效率，不移植其完整延迟渲染器；仅做原创、受限离线或隔离诊断，不复制论文源码/图、不改变生产、碰撞/技能/引擎权威。与已归档遮挡和深度法线工具互补，并不等于新的运行时眼睛。

## 独立工作
实现受限静态不透明三角形的离线可见性参考，使用独立射线求交与屏幕深度光栅比较；约定相机、像素中心、深度范围、夹裁、绕序、深度相等及背景语义。读取固定真实展示几何（优先现有深度法线工具实际源样本）、并声明完整场景覆盖缺口；遮罩/透明/未支持几何必须标未知而非宣称不可见。

## 反例与验收
独立对照至少3000射线/像素；含相互遮挡、共边、裁剪面、不同相机、非均匀变换、深度并列、细长三角形、非有限/退化、相机内外。列全部不一致及分母，若前后端同源实现不能充当独立真值。真实 GPU 未有则标未验证。

## 交付
- 仅新增独立的 `tools/vw_visibility_350/`、配套 `tests/test_vw_visibility_350.*`、`docs/research/VW-350-VISIBILITY.md` 中必要文件。不依赖本批未回执任务，不改生产，不自行派代理、不推产品或手稿仓。
- 固定精确基线及候选 tree；实际调用链与原输入来源/字节/SHA、受限合同、可直接复跑命令、独立参考与反例原始结果、性能实测环境和范围分开列。不要用由候选自身生成的期望值当独立验收，不用假数据填源缺口。
- 单独发送纯文本 `VW-350.patch`，报告 SHA256、字节数、测试通过/失败、PREP候选范围或PARTIAL/WAIT_INPUT原因；与其他任务4–10项批量回执，所有者手动确认发送。不用ZIP、不包含私人配置/日志。


## 2026-12-27 13:40 根独验
VW-350 REVISE：真实首三角5x5双离线参考25像素0差、最大depth浮差4.44e-16；不同真实几何共享同tri_id=0仍exact_match=true。先拒重复/不稳定身份，比较应说明深度误差阈值而非同ID就视为正确。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

## 2026-12-27 15:50 EYE-STATIC-1 及属性域证据
保持 REVISE：真实两栋首三角均word=1，但来源构件不同；先绑定确切地块/来源/修订再比较，拒绝跨楼或跨seed复用，真屏幕缺口不冒充。 详[独验与三源](../batches/eye-static-1-review-20261227-1550.md)。

## 2026-12-27 16:10 R2 根独验
真实两楼word1跨lot拒，但伪源、负word/-depth自比仍exact_match=true；不同来源同tri_id在同一输入保留后只返回字符串，仍歧义。保持 REVISE；真实来源、离散标签合法域、唯一返回身份为共用合同，勿再做只比caller字符串的门禁。详[两项真复验](../batches/eye-350-351-r2-review-20261227-1610.md)。

## 2026-12-27 16:40 联合返修根独验
REVISE：负word/depth、fake哨兵及跨源重复bare tri_id已拒；真实两楼同word1跨lot也拒。仍接受invented-world/lot/rev/bundle与64字符格式化假hash，同源自比exact_match=true。应直接消费既有R3/EYE-STATIC-1验证记录，而不是扩充伪词黑名单。 详[六项真复验](../batches/manual-style-eye-six-rework-20261227-1640.md)。不推产品main，不新编号。

## 2026-12-27 17:50 根独验
REVISE：registry读取world/lot/revision/source_bundle及buffer.file；真实R3 record.json为world_id/building_id/scene_revision/source_bundle_sha256及buffer.path，两真实nw_01/ne_01均EMPTY_SOURCE_FIELD:world。另以自签7文件内容'not real geometry'及形式合法hash，伪record仍注册。复用可信R3/EYE-STATIC-1采集与源校验，不能只读自报manifest。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。不推产品main、不新编号。

## 20:24 有限静态封装完成（PARTIAL）
真实EYE-SOURCE-2同次425采集、静态建筑来源/属性消费者已独立20/20，拒伪登记、真跨源/错版本，私有包树9c7c2e0a048daffd1ebaefecdbbf5acd5a097634。原求交、可见性及实战未采用，原完整任务未验收；不要重复静态已完成范围或将回件称为生产接入。[独验](../batches/eye-source-2-packaging-20261227-2024.md)。

## 20:50 已回件独立复核
R5真六记录接受且旧文本拒，但测试构造 invented-world/invented-building 的一三角形合成位置及七缓冲重签仍被注册。EYE-SOURCE-2可信本次采集静态范围已经封装，不重复引入旧外部注册；本原R5不采用，整体仍有限PARTIAL。
[真实复核及三源](../batches/research-20261227-2050-repeat-edit-and-ownership-review.md)。按原号定向处理，不重复领取初版；仅虚构游戏静态显示/编辑。