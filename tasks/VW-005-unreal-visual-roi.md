# VW-005｜从虚幻借低成本视觉做法

目标：在 Vector World 自研引擎中实测哪种视觉增量最划算，不移植 Unreal、不引入 UE 资产或渲染依赖。先读取 `handlast/vector-world` 当前 `origin/main`，记录 SHA/tree，核查 `/playtest` 的实际渲染与已有功能，不重复重写已有 AO、材质和特效。与引擎眼睛修复独立；只在本地做实验，不推送、不发 PR、不修改远端分支。

## 先筛三项，只打磨一个原型

1. **表面细节**：参考 [Epic 的 Decal Materials](https://dev.epicgames.com/documentation/unreal-engine/decal-materials-in-unreal-engine)。优先复用我们的材质层，用合批的贴面脏污、裂纹或擦痕增加近景尺度感；只给需要的表面，限制画面覆盖和叠加，不默认实现完整 DBuffer。裂纹须跟随破块或消失，不能悬空，也不能形成碰撞。
2. **近景接触感**：参考 [Epic 的环境光遮蔽说明](https://dev.epicgames.com/documentation/unreal-engine/ambient-occlusion?application_version=4.27)。先对比已有 AO 与利用向量块邻接/现有深度的局部接触阴影，不额外全城开高代价光照。看墙脚、柜台、落地碎块是不是更贴地；检查运动时发黑、漏光和闪烁。
3. **大招特效预算**：参考 [Epic 的 Niagara 性能预算](https://dev.epicgames.com/documentation/unreal-engine/performance-budgeting-using-effect-types-in-niagara-for-unreal-engine)。优先保住命中、预兆和破碎轮廓，再按屏幕占比、重要性和距离减少碎屑、烟尘和远处透明叠加；不能静默吞掉关键反馈。保留原有冷却、伤害、碰撞和破坏逻辑。

先用实际代码和基线画面判断三项是不是确有缺口。对每项列玩家能看见的收益、可能的性能成本与接入难度，**只实现最值得的一个**。我倾向优先试低覆盖、合批的贴面细节；已有方案够好就用证据换题。首轮不复刻 Lumen、Nanite、Niagara 本体，也不靠泛光变亮冒充质感。

## 验收和交付

- 在相同画布/分辨率、相机轨迹、曝光、地图状态和输入下做 A/B；包含一段昼间街景、一段室内或门槛，至少一个破坏瞬间。交近景同机位两图和一段运动对照；指出玩家能看见哪里改善、哪里退步。禁止用后处理对照掩盖场景不同。以真实浏览器画面为准，不等待引擎眼睛新功能。
- 最少做 5 轮交错 A/B 并交原始计时：CPU 帧时间 p95/p99/max、draw calls、样本量；有可用 GPU 计时就单列 GPU 帧时间，记硬件、浏览器和分辨率。无真实 GPU 标 UNTESTED；SwiftShader 不作为真机帧率。以 60 FPS 的 16.7 ms 总预算衡量，请报告过线帧数；没有清楚收益或引入更差的长帧，不建议默认启用。
- 原型不得改判定、道具、碰撞或视觉语义；保留关/开可对照开关和复跑命令。交一份三选一结论、截图/片段、原始数据、基线 SHA 及最小本地补丁。邮件标题 `[VW-005] 虚幻视觉性价比实验`，发到派发人指定的 Dot 邮箱。不能推送。
