# VW-438｜微表面材质反射：高光能量与反射一致性独立验证

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Eric Heitz (2014), *Understanding the Masking-Shadowing Function in Microfacet-Based BRDFs*, JCGT 3(2):48–107，[出版原文](https://jcgt.org/published/0003/02/03/)。借鉴微表面可见面积约束与Smith遮蔽的推导，区别几何真实支撑、场景光照/阴影和上一批表面梯度凹凸法线合成。只做独立原创研究，不复用原文、原图、示例代码或外部素材。当前已有 rough/spec/metal 与经验幂函数高光/环境反射，Neon负责独立都市美术、AGY独立主攻工具链；本批不抢它们的生产实现。固定当前main与[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)，实际 city/finish shaders 与 tw_live_material_bridge；单一事实源、真实成员身份、全局LOD范围及全部属性，不以显示衍生法线反写几何或眼睛。

## 独立工作
创建离线反射积分与互易性门禁，区分只验证G1投影的弱白炉测试与包含G2的完整单次散射能量上界；对比现有经验高光与候选的非负能量、掠角稳定性。缺失多次散射可能暗化，不强迫完整单散射等于1。

## 验收与反例
独立角度积分参考、不共用候选核心、双分辨率收敛，至少7个粗糙度及5个视角、真实五类可用材质参数取样；检验非法参数、粗糙度极限、错误全亮、对称破坏、局部过能量；记录失败，不把BRDF积分当屏幕亮度或GPU时延。

## 交付
- 只新增独立必要文件 `tools/vw_microfacet_438/`、`tests/test_vw_microfacet_438.*`、`docs/research/VW-438-MICROFACET.md`，不改原工具或生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线与候选tree、实际源路径/身份/输入输出SHA及字节、独立正反例、适用域与失败回退、CPU测量；原生GPU/实际像素与实战均按独立真实证据，否则WAIT_INPUT，不用合成性能冒充。
- 独立纯文本 `VW-438.patch` 附SHA256、字节及报告，4–10项合并一次所有者人工确认回执，不打ZIP，不合并、不交私人日志和配置。
