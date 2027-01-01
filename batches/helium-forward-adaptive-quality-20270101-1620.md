# 可选自动画质（FLOWQ-01–08）

已批准派工（2027-01-01 17:30 北京）；此为前瞻技术任务，待真实领取、回件和独验，不代表已实现。产品 main 不动。共享入口依照公开 REBUILD_PLAYER.md 复建并单一 owner 联调。

## 技术任务
**共同要求**：依公开 [REBUILD_PLAYER.md](../REBUILD_PLAYER.md) 精确重建真实玩家源码或获准最新实际源；沿原 VW-613/680 相机与建造交互、VW-503 局部重建与性能、VW-638/569 统一事务、VIEW/CONTROL 舒适控制；不新增正式VW号或分支。不重做原画质档和几何 LOD，原“清晰/流畅”继续可用、初始默认清晰不变；自动档玩家主动选。只用现有 renderer drawingBuffer 路径，不以分辨率下降假充材质、物理或操作改善。在真实入口实测，不编造有效性能，不改main、不发布私件。目标：真实持续建造应保持清晰UI和稳定手感，适当调整渲染像素负载，静止时恢复高分辨率。失败或无法验证则固定已知旧档。
- **FLOWQ-01 P0（12正/20反）**：真实 renderer 绘制缓冲/设备CSS/DPR/硬限制预算合同，唯一实际参数口，合法有限像素、viewport、面积与scale，0/隐藏/极端分辨率/NaN/无GPU等不崩、不修改投影和几何，保clear/smooth真实旧结果；同CSS点拾取不变。
- **FLOWQ-02 P0（12正/20反）**：实际 draw 帧时间采样与质量事件，仅有效前台连续渲染；GPU计时扩展若存在才取真实 query（非阻塞，丢弃disjoint/无效，限制在途、释放资源），CPU提交/RAF间隔分开。事件驱动静止不当成卡顿，标签隐藏/回前台重置，不伪造GPU时间，不开持续高频空转测量。
- **FLOWQ-03 P1（12正/18反）**：自动档带滞回和冷却的有限质量台阶，连续慢帧才下调、持续稳定才恢复，单一突发/滑动瞬停/后台时间不触发。固定分辨率上限、下限与步长，避免频繁buffer重分配；真实重分配数量/帧长输出。手动档完全退出控制器，同机位可逆。
- **FLOWQ-04 P1（10正/16反）**：保证拖绘、鼠标移动、滚轮、WASD、双环旋转/倾斜与触屏在改变buffer时不重置手势或建造草稿；优先借现有changeRenderQuality分离resize，不调用真实窗口size取消手势。非活动/适当边界重分配，显示与提交同源；对准真实鼠标交互正反例，原账本/撤销无隐写。
- **FLOWQ-05 P1（10正/16反）**：清晰UI独立于3D渲染分辨率，浮动线条、虚影/网格及实际选中坐标不跳变；近中远材料与手绘轮廓同色，低档不得变硬描线或闪烁；静止复高清后的A1/A2同机位精确，允许低档像素差却不改着色语义。
- **FLOWQ-06 P1（10正/16反）**：菜单仅追加“自动（可选）”，保原清晰/流畅及键鼠原快捷键的确定性，便于玩家看选择、回退；设置读写仅本地偏好，不改原建筑数据/网络，不收集原始操作轨迹；失效/未知值回默认。
- **FLOWQ-07 P1（10正/16反）**：实际 browser 差分跟踪真实绘制像素、draw calls、三角、CPU提交及可得GPU时间；同seed/机位/输入轨迹，至少轻/重两场景、不同DPR与前后台、长绘制/旋转及真实移动；若只有CPU瓶颈或无收益不强行下调，不以降分辨率百分比声称FPS上升。真实资源生命周期与无外联。
- **FLOWQ-08 P2（10正/14反）**：真实玩家入口联合验收：连续长拖、相机移动、模拟手机触屏、成功提交与撤销后静止恢复清晰；自动/固定A/B/A，录真实画面、帧间隔/p50/p95、真实buffer和计时来源、GL/page异常、原几何/存档/碰撞/摄像头与旧回归。联合≥8正12反；精确BASE/TREE/SHA及正逆再正，真机GPU/真人手感未测明确WAIT，若不能维持真实交互则回退不合。

## 公开一手技术参考
- Three.js WebGLRenderer：https://threejs.org/docs/pages/WebGLRenderer —— drawingBufferSize/独立像素比与真实renderer口。
- MDN EXT_disjoint_timer_query：https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query —— WebGL GPU计时是可选功能，异步查询与disjoint限制，不是JS performance.now提交耗时。
- MDN requestAnimationFrame：https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame —— 帧时间戳和后台暂停行为，不用隐页面或无实际绘制的时间估计负载。
