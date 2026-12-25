# VW-428｜都市材质表面细节：不同UV与法线贴图转换的一致性

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。参考表面梯度统一不同局部高度/法线细节、组合多个坐标系及体积式投影的思想，只做独立原创研究，不复制原文、图像、示例源码或资源。 用户要求前端建筑表现优化；Opus负责独立美术创作，AGY负责上下游工具封装，本批只做可选数学/原型/真实诊断。先查现有[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)及当前shader。区别LSCM UV重排、旧独立深度法线与材质噪声，不修改真实几何/UV/碰撞/破坏/眼睛权威、不重新造现有bumpN。保持单一事实源，真实构件与全局LOD range/role/属性/源版本一致；着色衍生法线不等于真实几何法线，缺证据标WAIT_INPUT。

## 独立工作
研究切向空间/对象空间法线样本如何转换为同一世界表面梯度，处理UV方向、非均匀缩放、镜像、实例旋转与法线手性。以现有city/bake的真实面basis和current instance normal变换为准，不能将不存在的切线默填世界轴。

## 验收与反例
独立解析正常UV、镜像UV、斜墙、屋顶、木纹转轴及退化UV，实际至少真实构件各类面；严格字段/范围，近极限法线z或退化返回未知/旧值；核任意合法刚体旋转结果协变，真正着色像素仍需实际GL。

## 交付
- 只新增 `tools/vw_surface_gradient_428/`、`tests/test_vw_surface_gradient_428.*`、`docs/research/VW-428-SURFACE-GRADIENT.md` 必要独立文件；不改原工具/生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线及候选tree、实际源路径/输入输出SHA及字节、独立可复现正反例、适用域/失败回退与实际CPU成本；硬件GPU/屏幕像素/真实实战无输入必须WAIT_INPUT，不把理论或合成示例称实测。
- 独立纯文本 `VW-428.patch` 附SHA256及字节、报告，4–10项合并一次人工确认回执，不打ZIP、不合并、不包含个人日志/配置。


## 2026-12-25 17:09 独立复验：REVISE
固定10a9fb36的候选SHA/bytes/tree一致，原1/1。4096固定XY简单旋转零错但同角度正逆自证、无候选真实basis。4506真实镜像UV及1324斜面无可验证输入，U翻转不调整局部斜率偏差0.6。需真实aUv/normal/position独立导出TBN、镜像手性/退化/不同基准帧明确转换及错误拒绝，禁止仅自建反算。 不进入生产、不推，真实GPU与实战WAIT_INPUT，按本任务编号交独立文本补丁。
