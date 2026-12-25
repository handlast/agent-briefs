# VW-441｜微表面材质反射：真实都市微表面显示同机位独立 A/B/A

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Eric Heitz (2014), *Understanding the Masking-Shadowing Function in Microfacet-Based BRDFs*, JCGT 3(2):48–107，[出版原文](https://jcgt.org/published/0003/02/03/)。借鉴微表面可见面积约束与Smith遮蔽的推导，区别几何真实支撑、场景光照/阴影和上一批表面梯度凹凸法线合成。只做独立原创研究，不复用原文、原图、示例代码或外部素材。当前已有 rough/spec/metal 与经验幂函数高光/环境反射，Neon负责独立都市美术、AGY独立主攻工具链；本批不抢它们的生产实现。固定当前main与[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)，实际 city/finish shaders 与 tw_live_material_bridge；单一事实源、真实成员身份、全局LOD范围及全部属性，不以显示衍生法线反写几何或眼睛。

## 独立工作
制定并尽量复跑当前实际都市入口已有场景昼夜近远不同角度，A1/A2重跑既有路径、B独立隔离显示候选，不改生产。不依赖其他本批候选，可用独立参考或明示WAIT；材料反射可看出真实材质、掠角不炸白，不能以替换几何或新HTML假楼蒙混。

## 验收与反例
真实源严格带 seed、lot、全局索引、role、完整属性和逐件/帧hash，三次真实新跑且A2回退；对固定相机遮罩按实际读回像素评估高光峰/空间差及明暗，不只全图平均；伪造源/帧、掉三角/换语义、平面错反射、假GPU/未渲染重复记录明确拒。无硬件/浏览器证据WAIT，配方性能与原生区分。

## 交付
- 只新增独立必要文件 `tools/vw_microfacet_441/`、`tests/test_vw_microfacet_441.*`、`docs/research/VW-441-MICROFACET.md`，不改原工具或生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线与候选tree、实际源路径/身份/输入输出SHA及字节、独立正反例、适用域与失败回退、CPU测量；原生GPU/实际像素与实战均按独立真实证据，否则WAIT_INPUT，不用合成性能冒充。
- 独立纯文本 `VW-441.patch` 附SHA256、字节及报告，4–10项合并一次所有者人工确认回执，不打ZIP，不合并、不交私人日志和配置。


## 2026-12-25 17:11 独立复验：REVISE
固定10a9fb36，原1/1与精确SHA/bytes/tree匹配。原1/1；同一A数组前8项重hash冒充A2，无独立实际三次运行/真实source、camera、frame、完整pixel/局部误差；尾部改123 hash不变，单样本/bool过。需真实同源实际入口、同机位独立A1/B/A2全帧与材质身份/几何/回退，非法像素/掉面/错帧/假源严格拒，GPU未有输入保持WAIT。 仅按该编号补实证、不改生产或推送，真实GPU与实战WAIT_INPUT，交原始独立文本patch。


## 2026-12-25 17:31 最新返工独立复核：REVISE
原固定基线10a9fb36；候选原件、字节、SHA与tree匹配。2/2。假自签4像素、负/NaN像素、NaN A2、mask可漏炸白/truthy、假tri_count、同圆整SHA改值、不同camera均过。须实际独立真实A1/B/A2、源/帧/camera与全部几何绑定、原始像素全bytehash、有效严格mask/ROI与回退、错误来源拒；无实际渲染WAIT。 独立Mesa EGL/GLES3.2 llvmpipe真实编译实际隔离片段，128×128完整RGBA32F真实baked metal三角115像素；A1/A2重新draw+readPixels字节同、B不同、mask同，B未tone map线性radiance峰2.73972不代表整场炸白，候选441正确拒绝设定1.5。可留该实际软件验证证据，不等原生GPU/WebGL/真实城市。 仅按上述具体失败条件继续返工，不重写已验证核心，不新增生产实现；GPU/实战WAIT_INPUT。提交独立纯文本patch与真实复现报告。
