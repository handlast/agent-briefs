# VW-429｜都市材质表面细节：基础材质与细节法线的同空间叠加

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。参考表面梯度统一不同局部高度/法线细节、组合多个坐标系及体积式投影的思想，只做独立原创研究，不复制原文、图像、示例源码或资源。 用户要求前端建筑表现优化；Opus负责独立美术创作，AGY负责上下游工具封装，本批只做可选数学/原型/真实诊断。先查现有[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)及当前shader。区别LSCM UV重排、旧独立深度法线与材质噪声，不修改真实几何/UV/碰撞/破坏/眼睛权威、不重新造现有bumpN。保持单一事实源，真实构件与全局LOD range/role/属性/源版本一致；着色衍生法线不等于真实几何法线，缺证据标WAIT_INPUT。

## 独立工作
原创有限材质层组合：底层凹凸、中尺度砖纹/木纹及细微噪声以同一世界表面梯度叠加；明确强度、覆盖/权重差异和单位。同一贡献顺序独立，分析何时参数化叠加可用及何时必须分开。防止直接平均单位法线造成过暗或压花。

## 验收与反例
解析两独立平面梯度、零贡献、可交换叠加、极值有限性及多坐标纹理；真实现有role选择少量真实构件面作CPU参考，保留原几何/UV身份。拒缺层/伪来源、错误单位及非法权重；报告角度范围，不以数值一致断言审美。

## 交付
- 只新增 `tools/vw_surface_gradient_429/`、`tests/test_vw_surface_gradient_429.*`、`docs/research/VW-429-SURFACE-GRADIENT.md` 必要独立文件；不改原工具/生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线及候选tree、实际源路径/输入输出SHA及字节、独立可复现正反例、适用域/失败回退与实际CPU成本；硬件GPU/屏幕像素/真实实战无输入必须WAIT_INPUT，不把理论或合成示例称实测。
- 独立纯文本 `VW-429.patch` 附SHA256及字节、报告，4–10项合并一次人工确认回执，不打ZIP、不合并、不包含个人日志/配置。
