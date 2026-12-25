# VW-426｜都市材质表面细节：都市与实战材质法线现有调用链

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。参考表面梯度统一不同局部高度/法线细节、组合多个坐标系及体积式投影的思想，只做独立原创研究，不复制原文、图像、示例源码或资源。 用户要求前端建筑表现优化；Opus负责独立美术创作，AGY负责上下游工具封装，本批只做可选数学/原型/真实诊断。先查现有[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)及当前shader。区别LSCM UV重排、旧独立深度法线与材质噪声，不修改真实几何/UV/碰撞/破坏/眼睛权威、不重新造现有bumpN。保持单一事实源，真实构件与全局LOD range/role/属性/源版本一致；着色衍生法线不等于真实几何法线，缺证据标WAIT_INPUT。

## 独立工作
只读核对web/tw-buildings/finish/shaders.mjs、city/shaders.mjs 的 bumpN 与 web/tw_live_material_bridge.js twBumpN、材质role/LOD、aUv/aSem、实际world位置、光照调用。固定真实城市和可取得实际游戏数据，区分几何法线、材质扰动法线、眼睛读取的权威法线；识别已有分支与无效退化，不重复做已存在normal shader。

## 验收与反例
真实Three bake至少三类建筑材料，核对实际aSem role、全局face身份及UV/normal，明确显示和真实碰撞区别。对镜像、斜面、木纹转轴、发光、水/树、破墙展示切面等真实适用域，缺实际实战标WAIT_INPUT，不凭函数名猜测。

## 交付
- 只新增 `tools/vw_surface_gradient_426/`、`tests/test_vw_surface_gradient_426.*`、`docs/research/VW-426-SURFACE-GRADIENT.md` 必要独立文件；不改原工具/生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线及候选tree、实际源路径/输入输出SHA及字节、独立可复现正反例、适用域/失败回退与实际CPU成本；硬件GPU/屏幕像素/真实实战无输入必须WAIT_INPUT，不把理论或合成示例称实测。
- 独立纯文本 `VW-426.patch` 附SHA256及字节、报告，4–10项合并一次人工确认回执，不打ZIP、不合并、不包含个人日志/配置。


## 2026-12-25 17:09 独立复验：REVISE
固定10a9fb36的候选SHA/bytes/tree一致，原1/1。原1/1；漏扫实际city/finish shaders.mjs bumpN及调用，全部文件缺失或纯注释假源均ok。需真实源码、hash/语法/实际调用者、真实角色和属性，拒空或伪源，不能以token或文件存在作为调用验证。 不进入生产、不推，真实GPU与实战WAIT_INPUT，按本任务编号交独立文本补丁。
