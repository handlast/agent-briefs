# VW-439｜微表面材质反射：都市材质角色的可控粗糙度与反射参数

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Eric Heitz (2014), *Understanding the Masking-Shadowing Function in Microfacet-Based BRDFs*, JCGT 3(2):48–107，[出版原文](https://jcgt.org/published/0003/02/03/)。借鉴微表面可见面积约束与Smith遮蔽的推导，区别几何真实支撑、场景光照/阴影和上一批表面梯度凹凸法线合成。只做独立原创研究，不复用原文、原图、示例代码或外部素材。当前已有 rough/spec/metal 与经验幂函数高光/环境反射，Neon负责独立都市美术、AGY独立主攻工具链；本批不抢它们的生产实现。固定当前main与[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)，实际 city/finish shaders 与 tw_live_material_bridge；单一事实源、真实成员身份、全局LOD范围及全部属性，不以显示衍生法线反写几何或眼睛。

## 独立工作
针对现代东京建筑，按实际语义角色提出保守材质参数范围草稿：混凝土/石材、浅色外墙漆、金属窗框、玻璃、潮湿沥青；窗玻璃透射与镜面反射分开，真实窗洞仍是几何；区分线性反射参数与非物理艺术调整。仅参考表，不替Neon画建筑或实现生产着色。

## 验收与反例
从实际城市三种楼体至少30个构件读取 role 和真实当前材质分支 (不硬猜数值)，按合法参数区间和适用域给候选表；金属错误身份、潮湿和干燥反转、未知材质、重标seed/name、全材质相同参数反例；说明审美提案无需硬称物理测量。

## 交付
- 只新增独立必要文件 `tools/vw_microfacet_439/`、`tests/test_vw_microfacet_439.*`、`docs/research/VW-439-MICROFACET.md`，不改原工具或生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线与候选tree、实际源路径/身份/输入输出SHA及字节、独立正反例、适用域与失败回退、CPU测量；原生GPU/实际像素与实战均按独立真实证据，否则WAIT_INPUT，不用合成性能冒充。
- 独立纯文本 `VW-439.patch` 附SHA256、字节及报告，4–10项合并一次所有者人工确认回执，不打ZIP，不合并、不交私人日志和配置。


## 2026-12-25 17:11 独立复验：REVISE
固定10a9fb36，原1/1与精确SHA/bytes/tree匹配。原1/1；真三都市1802件16实际角色，字面4候选仅concrete+glass=263/1802配，brick/brushed_metal无实际role→sem适配。实际city混凝土 .86/.04、玻璃 .09/.24/.06、金属 .36/.34/.62，与候选参数定义不同且实际为经验pow非GGX。候选参数美术草稿非校准；需真实角色/材质槽/合法参数映射、拒不认识的角色和bool/None，玻璃透射不混同反射，保持实际源属性并分别标现行/候选。 仅按该编号补实证、不改生产或推送，真实GPU与实战WAIT_INPUT，交原始独立文本patch。

## 12:44 所有者派发画面表现学习批（复用原号）
从真实角色和已有粗糙度/高光/skyEnv出发做真实近景比较，保留源属性，未知角色不得硬套。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 12:50 三份一手材料与原公式实数对照
[研究补证](../batches/research-20261228-1250-lighting-reflection-tone-coherence.md)；继续12:44同一视觉批，不新增工作包或重写已验模块。实际渲染前不得宣称视觉质感通过，数学转写非GPU像素。

## 13:20–26 三封回执根独验
非法方向2及dot2输出3.08e10级RGB，未实际读取角色shader；留粗糙度思路，不封新离线工具，候选REVISE。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 14:07 LOOKDEV-1 独立归档
新共享解析环境反射实际近景有色阶提升，原rough/spec/metal不变；并非GGX、真实透射或邻楼镜像，原角色映射范围仍待验。 [已验归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/LOOKDEV-1)，[根验收报告](../batches/lookdev-1-packaging-20261228-1407.md)。只虚构静态显示，保留原编号，不重复派发已验范围，不改产品main。

## 2026-12-28 14:20 镜面三源真实窗数（不重复领取）
真3seed每城2189–2323玻璃/店窗，222–245外面平面键，单局部探针或单实际平面验证；当前 MIRROR-1 已由 Astra 接入 LOOKDEV-1，先看真实近景 A/B/A、保留旧材质与资源释放。 [研究及实测计数](../batches/research-20261228-1420-real-reflection-cost.md)。原范围与优先级保持；实际原生GPU/生产WAIT。

## 14:30 MIRROR-1 有限静态真像素已验；需通用选择前置
[归档与实拍](../batches/mirror-1-packaging-street-probe-20261228-1430.md)。现成真实玻璃平面反射、根30/30、冷启动/开关实像素，且三低机位真实反射；但 app 机位名称 gate 和五根视线不足，四个原机位 no-pane。Helium 继续此原号，不重新造镜面工具：用通用真实可见语义与几何、距离、预算选平面，拒硬编码相机名/楼ID/楼型，先限制一平面，验证三个seed跨楼型/机位真实截图A/B/A、无可见窗/遮挡/远距/无支持/释放等代表反例。GPU/生产WAIT。已有镜面半成品不改生产，真实回执按旧合同。

## 2026-12-28 14:50｜浏览器环境阻塞处理
所有者允许先交真实可执行离线增量，实际屏幕留WAIT_INPUT；Dot已有独立软件WebGL2，接手实际截图。随件固定真实入口、依赖、seed、相机、尺寸、A/B/A命令、预期画面。原自测合同和真实消费者不变，禁止假截图或自报GPU。[三源和交接](../batches/research-20261228-1450-webgl2-capability-handoff.md)。

## 2026-12-28 15:06 根独验新回执
14:19数值rev2已补非法角域，未进真实角色shader。15:00通用镜面增量实际56/56、五原机位真实开关恢复；但新反例小玻璃→实墙→大玻璃错误选墙后大平面，REVISE此遮挡路径。逐沿已验内核最小修复，不重写候选；现有单面预算及真实屏幕保留。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。
15:09追加三个seed共11真实A/B/A全部恢复、正逆精确；新遮挡反例不降门，待修。


## 17:16｜五件独立回执复核
对端缺80d98df基线；公开LOOKDEV-1/MIRROR-1正向patch可在ART精确还原，完整SHA/步骤见报告，原遮挡反例保持REVISE。 [精确复跑报告](../batches/helium-five-visual-prep-independent-review-20261228-1716.md)。不重复派发、新开编号或改产品main。
