# 不闭门造车：三个 AI 游戏开发者的实际工作案例（17:27）

响应所有者新要求：增加游戏开发者一手复盘、代码、真实示例，而不仅论文。下面只读研究，不装外部技能、不执行外部代码、不切引擎、不复制其资源；没有独立运行这些项目的声明。

## #372 Vault 80 / Ciprian Popescu（2026-12-11）
[作者复盘](https://vault80.com/blog/building-games-with-ai/)，[作者开源三维技能](https://github.com/wolffe/three.js-skills/tree/b4ad4ad9a7e2f7958f3ef9ba8b3f39ebf0939ff6)，[材料组合](https://github.com/wolffe/three.js-skills/blob/b4ad4ad9a7e2f7958f3ef9ba8b3f39ebf0939ff6/skills/materials/material-composition/SKILL.md)、[漆面分层](https://github.com/wolffe/three.js-skills/blob/b4ad4ad9a7e2f7958f3ef9ba8b3f39ebf0939ff6/skills/materials/paint/SKILL.md)。实际阅读作者复盘及两个固定源码文档。三维场景 A Quiet Tide、Inkwell Town、O'Neill Cylinder 由程序代码生成；技术栈 r187 WebGPU/TSL 与我们的 r180 WebGL2 不同，不直接采用代码。
- 核心做法是持续维护单一交接说明，实际用户走进场景，带机位/问题反馈，模型小修、源码和截图复跑；可复用的几何与材料方法从项目上下文中提炼，后续游戏共享。作者自述非独立跑测。
- Inkwell Town 将不同道路等级、坡度和阶梯纳入聚落建设，并通过操作日志重新加载检查。建筑从程序原语组合；材质按现实表面语义分拆，具体光学与几何各有归属。
- 作者记录 A Quiet Tide 启动时间在简单材质、全节点材质、全面凹凸细节之间明显拉长（9.6/16/22s，自报），最终有限选择细节；启示是先核输出效果和真实热点，不把所有昂贵细节铺满。

## #373 Game Forge / npmiaman
[仓库](https://github.com/npmiaman/game-forge/tree/2b25427358dbfb6badd47f658ba71a6de748e548)、[Sunset District 游戏说明](https://github.com/npmiaman/game-forge/blob/2b25427358dbfb6badd47f658ba71a6de748e548/games/sunset-district/GAME.md)、[城市实际源码](https://github.com/npmiaman/game-forge/blob/2b25427358dbfb6badd47f658ba71a6de748e548/kit/three/city.ts)。不仅 README 展示，实际读了城市代码：建筑、路网、车体程序化，独立加载砖/水泥/漆面颜色、法线、粗糙度纹理，米制UV，玻璃使用窗格与发光纹理，统一光照/日夜。它的窗格多为表面纹理，与我们真实构件宿主目标不等价；不要移植整个建筑实现。开发者提供自动走入/驾车/远近预览和视觉改进清单，真实人手操控仍在其待验清单。自报性能不外推。
- 可以选择少数合法纹理作为本项目的**质感标杆**，并不要求以后所有材质依赖外部图片。核过 [Poly Haven 资产许可](https://polyhaven.com/license) 与 [ambientCG 许可](https://docs.ambientcg.com/license/)；均说明其资产 CC0。若使用须核查具体素材、渠道、尺寸、许可及字节；不批量抓站、不下载第三方项目的受限作品，示例图片不是默认授权。

## #374 reference-to-game / gokayfem
[仓库](https://github.com/gokayfem/reference-to-game/tree/6a00e491f578bbfcbdba45f0c7bddf4693016e61)、[Jellyworks 实例](https://github.com/gokayfem/reference-to-game/blob/6a00e491f578bbfcbdba45f0c7bddf4693016e61/examples/jellyworks/README.md)、[实际 style.json](https://github.com/gokayfem/reference-to-game/blob/6a00e491f578bbfcbdba45f0c7bddf4693016e61/examples/jellyworks/style.json)。实例把主要美术参照、次要材料/形态参考、光照和相机明确为独立职责。真实 style.json 标注从参考画面采到的像素颜色含光照，非材质物理反照率；还写明允许的玩法导致画面差异。提供参考图与实际画面对照、可玩源，但作者也注明它是工作案例而非技能受控实验、最新审核待完成，不把美观截图当成功玩法。这个做法契合我们 Opus 只做审美、Astra/Helium 实施通用规则。

## 优先转化为已有任务而非更多工具
1. **671/621 + 431/434**：一套可实际显示的公共材质集，基材与表面处理分离。先做木、漆墙、水泥/石、金属、玻璃；至少同材在两类不同真实构件、同件换两种材质、同 ID 平移/尺寸变更。几何/厚度不变，粗糙、光泽、色彩、纹理米制和方向可独立。对照组可以用已核许可材质纹理，以相同几何、相机、光照与面积匹配；只选择有限的纹理/通道/分辨率，报告真实预算。初轮目标是实图可见差异、不是更多描述文件或每栋特殊美术。
2. **641/642/643**：同一个街道和住宅的清晰小样板作统一视觉对照基准：近看玻璃/涂层/木纹，街面中景，远景整体；同机位图分别记录几何、光线、材质、构图，单次只改一组最明显因素，参考像素与albedo分开。符合要求后解除样板限制并真实多种子回归，玩家自由搭建保持无风格硬限制。
3. **425/679**：复用现有预览与真实编辑接口，基线/构建号、机位、素材清单、实际操作与截图；一个真实可体验的“选择种子→生成→局部修改→保存→重新加载”活动流，未连通的边界留WAIT。不是单纯工具计数。原眼睛与真实屏幕显示分开，保留已有接口，禁止重复造平台。
4. 以后每轮研究混入已经有可运行成果的独立开发者、实际源码/Devlog；别把项目宣传当性能实证。优先同引擎、同目标和自己可复跑的工作，不盲目把每篇资料拆几十件。

### 这轮结论
向量几何/自研引擎不迁移。程序化材质与合法参考材质可并行对照；用户審美意见作为真实评审输入，先跑出真实显示和基本体验，再封装有效成果。三源增量 (#372–374)，所有原任务ID/优先级不变；无新付费、无素材导入、无产品main变更。
