# VW-070｜家具分类、尺寸与组合规则资料

**Helium / READY / 独立小任务。** 产品参考基线 `26f7b751668029a01f324ecc5d0d73f54c7f3c7b`。只交独立资料、数据、初版纯函数/测试，不改生产、不开远端分支、不 push、不自行再派代理。可变尺寸底层尚未发布；勿假设私有候选可拉取。统一交换约定：对象 stable asset_id/seed/type，部件 member_id、局部 center[x,y,z]（米，Y向上）、真实 size[x,y,z]、yaw（弧度）、shape（当前优先 upright_box）、material_role、solid/visual_only、连接关系/支撑意图；暂不支持的曲面、倾斜轴、轮子关节只作描述或明确降级，不能用假物理冒充。生成确定性、有界、无逐帧随机，保持移动/破坏/跨区稳定身份。每项独立命名空间，不能抢改别的任务文件。提交精确基线、SHA256、复跑命令、数据/补丁、PASS/FAIL/UNTESTED；邮件按编号。真实渲染、碰撞和 FPS 未接入则标 UNTESTED。

## 资料与参数表
搜集桌椅、办公椅、柜架、软体、柜台等真实形态的部件层级与尺寸范围，优先原始论文/官方技术资料（[OSHA 桌类](https://www.osha.gov/etools/computer-workstations/components/desks)、[OSHA 椅类](https://www.osha.gov/etools/computer-workstations/components/chairs)、[Lau 等家具构件和连接](https://www-ui.is.s.u-tokyo.ac.jp/~takeo/papers/manfred_siggraph2011_fabricate.pdf)）。列独立尺寸、支撑连接、材质语义、净空、可调节及外观变化；尺寸为游戏设计建议不作建筑或人体工学合规承诺。输出统一参数表/数据字典和独立样本，不复制模型，不实现他项生成器。

交付尽量少而可复现，不逐个艺术模型手工硬编码，不把统一坐标规范当成已支持全物理。邮件主题 [VW-070]。