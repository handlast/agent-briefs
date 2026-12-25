# VW-433｜都市材质表面细节：真实建筑法线层效果及同机位独立验收

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。参考表面梯度统一不同局部高度/法线细节、组合多个坐标系及体积式投影的思想，只做独立原创研究，不复制原文、图像、示例源码或资源。 用户要求前端建筑表现优化；Opus负责独立美术创作，AGY负责上下游工具封装，本批只做可选数学/原型/真实诊断。先查现有[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)及当前shader。区别LSCM UV重排、旧独立深度法线与材质噪声，不修改真实几何/UV/碰撞/破坏/眼睛权威、不重新造现有bumpN。保持单一事实源，真实构件与全局LOD range/role/属性/源版本一致；着色衍生法线不等于真实几何法线，缺证据标WAIT_INPUT。

## 独立工作
选至少三种已入库真实都市建筑和一处可支持真实场景入口，从现有shader复用合规的独立显示候选，固定真实源/相机/灯光、对比现有基线与候选，并真实复建回退。只做隔离验证，不强制采用未验证层，不影响AGY工具封装或Opus美术实现。

## 验收与反例
真正浏览器同机位近远、昼夜或无法测则WAIT_INPUT，基线/候选差异必须来自实际法线层，真实位置/UV/材质ID/index/LOD不变。独立数学负例覆盖伪相同/全零帧、错源、假光照、反方向、越界，CPU/GPU/像素分开报告。不以合成彩图或论文收益称游戏有效。

## 交付
- 只新增 `tools/vw_surface_gradient_433/`、`tests/test_vw_surface_gradient_433.*`、`docs/research/VW-433-SURFACE-GRADIENT.md` 必要独立文件；不改原工具/生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线及候选tree、实际源路径/输入输出SHA及字节、独立可复现正反例、适用域/失败回退与实际CPU成本；硬件GPU/屏幕像素/真实实战无输入必须WAIT_INPUT，不把理论或合成示例称实测。
- 独立纯文本 `VW-433.patch` 附SHA256及字节、报告，4–10项合并一次人工确认回执，不打ZIP、不合并、不包含个人日志/配置。


## 2026-12-25 17:09 独立复验：REVISE
固定10a9fb36的候选SHA/bytes/tree一致，原1/1。固定z轴合成正弦B，A2仅重复第一个A前8项hash，不重新运行；全512 B改成10或第9点NaN仍PASS，单样本、bool通过。无真实源/相机/三维构件/材质/帧/pixel/定位，CPU list loop非GPU或公平着色。必须真实相同seed/源与机位三次独立A/B/A、完整像素/几何/ROI采集、控制normal-only并检查坏源/NaN/局部差异；缺输入WAIT。 不进入生产、不推，真实GPU与实战WAIT_INPUT，按本任务编号交独立文本补丁。
