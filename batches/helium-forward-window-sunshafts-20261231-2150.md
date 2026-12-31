# SUNSHAFT-01–08｜屋内窗孔投下柔和日光束与尘埃（前瞻）
目标：在第一人称真正建成有窗的小屋后，暖阳从真正的窗洞进入，照亮空气中的少量尘埃和地面，转动房屋/关窗后按太阳与遮挡实际变化，像手绘动画场景而非整个世界雾化。默认克制治愈，不强加光污染。与SUNFLECK树叶斑驳、BOUNCE材质间接光、WEATHER雨雾、L02实几何及旧真实阴影明确不同：从现有真实门窗孔位和日光求有限空间光束；不重新造天空/太阳/全局GI或给墙新增假发光，不新增玩家常驻开关。
实际创作候选源，公共确定Step14 ee9bf7321eac1730f894f1dbf511ef675c70a6ff（见 [REBUILD_PLAYER.md](../REBUILD_PLAYER.md)）。真实 city shader finishCol 的现有远景雾距26m后才指数增长，cel附加远雾16–90m；实际 light.mjs day/dusk/night fogDen .0022/.0034/.0052，按实际着色器表达式CPU计算2/5/15/26m原远雾项均为0（非GPU测试）；当前真实 creative app/consumer 无 opening 入口，实际旧研究VW657两份真实墙洞测试15/15，但未接现有玩家真实开洞。前瞻假设SHAPE/ABC与阴影真实前置做完，实作须从真实宿主/面源/光照取证，缺真动态遮挡或窗孔为WAIT；不能用样板射线冒充玩家入口。
参考（原则而非移植）：
- [Mitchell, GPU Gems 3 Ch13](https://developer.nvidia.com/gpugems/gpugems3/part-ii-light-and-shadows/chapter-13-volumetric-light-scattering-post-process)：对光路方向和遮挡求散射，屏幕方法可有漏光/视角假象，本项目避免单纯屏幕太阳拖尾。
- [Epic Unreal 5.9 Volumetric Fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine)：局部浓度和光照、深度遮挡、体素分辨率成本分开；局部介质不需整个世界起雾。
- [Godot 4.4 Volumetric fog and fog volumes](https://docs.godotengine.org/en/4.4/tutorials/3d/volumetric_fog.html)：局部体积、阴影与动态拖影、密度带状伪影的边界。现有WebGL2优先低成本有限几何/采样，不引入这些引擎。
复用原 VW177/653/657/658、299/306/609、431/434、503/504、569/612、H5/HOUSEP15 等，原任务保持实际状态，仅新增切片：

|切片|优先|真实目标/验收|最低正/反|
|---|---|---|---|
|SUNSHAFT-01|P0|实际洞口 ID、边界、多层真实墙面与合法出入射阳光方向；拒空壳玻璃、封闭假洞、过期宿主/非真太阳，真门关则无漏光；输出世界局部有限光束包络，不改碰撞或原实体。|12/20|
|SUNSHAFT-02|P0|真实光路有限可见性（窗棂、屋檐、第二堵墙、楼板、移动门），在实际深度/遮挡路径截断；AABB仅粗筛，45°空角及跨楼层需实证；不支持复杂玻璃/多洞口交叉就WAIT。|12/20|
|SUNSHAFT-03|P1|真实 shader 小范围散射，沿太阳方向有软边、低强度，采样世界坐标保持视角稳定，时间变化不跳；自然透明环境优先不加per-window完整材质。|10/14|
|SUNSHAFT-04|P1|少量确定性尘埃只在真实光束的有限体积出现，稳定seed、限密度、非粒子喷泉；移窗/遮挡/太阳关闭即时改变、低配禁尘埃。|10/14|
|SUNSHAFT-05|P1|实际玩家同一Board提交/撤销/存档恢复只更新局部包络，预览不写源；遮挡版本真实变更、旧资源立即释放，不加第二几何账本。|12/18|
|SUNSHAFT-06|P1|真正小屋/木窗/砖窗框同机位室内、室外、第一人称正背/暖暮对照；不把世界远雾当光束，不抬材质全部反照率，人物与玻璃排序及实际场深洁净。|10/14|
|SUNSHAFT-07|P1|有限预算（最多4相近活跃光束，具体通过真实性能调整），真实裁剪远距、屏幕占比和低配回退、off无残留；实测 draw calls/三角/纹理/帧耗时，禁止将CPU估算当真机fps。|12/18|
|SUNSHAFT-08|P2|联合玩家真实造墙→开窗→内走→关窗/改朝向→撤销/保存，旧日系材质、连绘/第一人称/遮挡/雾回归；实际A1/B/A2像素与源、同机位晴暮/近中远；native GPU、真人、真机另列WAIT。|12/18|

联合≥12正18反，真实旧回归保留；共用实际 shader/renderer 一个owner，独立01/02先实证，03–07分开做，08真实联测。每项明确真实正逆patch BASE/TREE/SHA及证据；绝不为了画面充数而光束穿墙。前置假设不等于完成，不公开私图/原件，不新branch，不动main。
