# Helium 定向任务｜外部 AI 游戏开发者源码拆解与向量世界迁移前置（2026-12-28 17:41）

所有者明确要求停止闭门研究，学习实际 AI 游戏开发者的源码、工作流与真实作品。Dot 已完成初轮[三案例直接阅读](ai-game-developer-workflows-20261228-1727.md)。此次不是重新找资料、写孤立检测器或移植外部引擎；目标是给现有引擎提出可实施、可检查、可见的增量。沿原任务号，优先已具备真实输入的 P1 前置；旧已验范围不降级，已有认领/在途只补对应缺口，不重复发首版。Helium 接单，不启动高阶模型。

## 六个工作包（共12个原号，可按依赖并行取证）
 
### A：Vault80 的材料组成与面域绑定 — VW-671 / 621
- 读 [material-composition](https://github.com/wolffe/three.js-skills/blob/b4ad4ad9a7e2f7958f3ef9ba8b3f39ebf0939ff6/skills/materials/material-composition/SKILL.md)、[paint](https://github.com/wolffe/three.js-skills/blob/b4ad4ad9a7e2f7958f3ef9ba8b3f39ebf0939ff6/skills/materials/paint/SKILL.md)，对照我们 city/palette、bake、shaders。拆分材质样式/物料、功能角色、真实面域、局部纹理坐标及构件厚度；保持全局几何不变。
- 产出：针对真实 5 类材料（木、石砖、漆/水泥、金属、玻璃）每类至少两种现有合法构件用途的能力矩阵；至少做一个**实际渲染消费者**的最小复用增量候选，若接口能力不足先提供精准待修接口及真实失败记录，不把描述对象当实现。先修[17:16墙漆五缓冲未变反例](helium-five-visual-prep-independent-review-20261228-1716.md)。
- 不同面保持不同可见着色参数，无重合面，无原厚度或几何变更，不改道路paint。

### B：纹理坐标与通用形态 — VW-187 / 393 / 430
- 参考 Vault80 程序几何库与 Game Forge [city.ts](https://github.com/npmiaman/game-forge/blob/2b25427358dbfb6badd47f658ba71a6de748e548/kit/three/city.ts)，拆真正米制纹理、组件局部坐标、跨墙共享世界锚与非规则面上的三轴投影区别。
- 对照[17:20真实木件坐标反例](research-20261228-1720-material-coordinate-and-wood-response.md)：同件改变位置6.25cm而 aSem/aCol不变，纹理相位改变；输出选择条件、真实输入/预期、最小修复路径。支持定向木/拉丝、近各向同性墙石两类，材质不随模型尺度无理由拉伸，不靠楼名特殊处理。
- 交能由现有bake或显示入口调用的有限增量（若无法表达注明具体阻塞），正反例含平移、旋转、不同厚度、相邻连续面、斜面、非法参数。

### C：Game Forge 的质感标杆 — VW-431 / 434
- 读[游戏说明](https://github.com/npmiaman/game-forge/blob/2b25427358dbfb6badd47f658ba71a6de748e548/games/sunset-district/GAME.md)、[city.ts](https://github.com/npmiaman/game-forge/blob/2b25427358dbfb6badd47f658ba71a6de748e548/kit/three/city.ts)及实际资源调用。区别纯程序建筑与材质PBR颜色/法线/粗糙度通道，不能照搬窗格纹理冒充真实窗洞。
- 选木、水泥、砖石、涂层、金属共5种公开参考材质候选，每种记录原始资源地址、许可证、通道类型、米制尺度、颜色/线性域、目标预算。来源可以是[Poly Haven 官方资产许可](https://polyhaven.com/license)、[ambientCG 官方资产许可](https://docs.ambientcg.com/license/)，优先小型许可清楚的参照，不自行批量抓取或购买。
- 对照我方真正shader而非单独数学函数；固定真实几何/机位/灯光确定低成本程序材质如何接近参照，必要时列出一组最值得接入的测试切片。此包为研究/可行性前置，不导入未经批准的外部资产，不迁移WebGPU。

### D：Reference-to-game 的视觉身份与参考制图 — VW-641 / 642
- 读[Jellyworks实际案例](https://github.com/gokayfem/reference-to-game/blob/6a00e491f578bbfcbdba45f0c7bddf4693016e61/examples/jellyworks/README.md)、[style.json](https://github.com/gokayfem/reference-to-game/blob/6a00e491f578bbfcbdba45f0c7bddf4693016e61/examples/jellyworks/style.json)。把美术参照、形态、物料、灯光、相机、玩法规则分别作为来源，不把带光照的参考像素认为物理反照率。
- 对我们实际ART/LOOKDEV的街面小切片，准备一份紧凑的可供用户评审的美术约束/对比清单：原色、构件比例与层次、近看质感、公共空间和招牌（非伪入口）。必须保留真实构件语义，明确什么来自原稿、什么是建议。
- 不调用 Opus，先让已有三种外部案例成为可参考的评判标杆。

### E：程序聚落和街景层次 — VW-643 / 679（679只读前置）
- 读 [Vault80 作者复盘（Inkwell Town、O'Neill Cylinder）](https://vault80.com/blog/building-games-with-ai/)，定位其程序化地形/建筑/道路/植被和源码与实际作品的差别。Game Forge 城市只作显示组合参考，不替换向量建筑。
- 给出跨三种真实街道类型的构件库调用图、真实地表/路网依赖及视野预算，分别判断哪些能立即复用已有 GROUND-STREET-1、哪些仍等待真实地表消费。679在依赖未满足前不得承诺完整联机/玩法或放宽验收；不得以描述或重复独立验证器代替实际入口。
- 产出下一次真正可供用户体验的最小街段与玩家编辑操作清单，保留默认与回退入口。

### F：开发者工作流与真实验收 — VW-425（原工具只读复用）
- 比较 Vault80 的单一交接文件+机位反馈+逐次真实回归、Game Forge 的实际运行和截图、reference-to-game 的美术/玩法独立验收。只提出当前项目可落实的简短规则：候选SHA、源/机位/种子、真实画面、最大偏差及用户评价、实际调用链、回滚与未测。
- 用现有真实预览/眼睛静态取证与已有 A/B/A 入口，给 A–E 的交接固定命令和预期证据；不编写又一套QA平台、不修改425原已验工具、不拿单测代替可见画面。

## 交付及优先次序
A、B、C 同时先行：材质质感问题当前最急；D、E、F 在原范围上整理前置。每包独立证据，明确外部仓库固定commit、文件/行、机制、可直接借鉴的原则、与当前真实接口的差距及最小迁移范围；不整体拷贝外部实现和示例资源，不新建工具/编号、不推产品main或新远端分支/PR。
实际代码候选遵守[自测门槛](../HELIUM-SELF-CHECK.md)：至少5个真正成功的正例、至少3个高区分力反例和适用旧反例，记录精确基线/tree/SHA256/字节、命令及回退；组合依赖至少做一组联合，不能将仅字节相同的未消费描述当成功。纯研究只有证据不报告虚构测试。浏览器不可用时实际入口及CPU先验收，URL/种子/机位/尺寸给Dot复拍，原生GPU和正式玩法继续WAIT。按现有人工发送回执，不自派外部代理。

完成后 Dot 统一挑选可真正进入小街段/材质对照的成果：**先真实显示，用户评审，后批量封装复用**。本任务批不创建新编号、不合主线、无额外付费或高模启动。
