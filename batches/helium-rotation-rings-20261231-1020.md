# RINGS｜P0 直接双环旋转，不弹微调界面
当前极简UI仍需进入微调界面；目标是球形横纵两条可拖动环线，直接旋转构件。保留现有线条、尺寸拖柄和简洁底栏。目标选中或固定预览锚后，两条围绕真实构件的细线构成类似球形轮廓：横环代表世界竖轴的水平转向，纵环代表构件局部纵面倾斜。抓住任何可见环段拖动，实时显示真实几何，松手确认；轻点环线不再自动打开面板，独立次级“精确角度”入口仍保留，键盘/触屏可达。仅两现有轴，不冒称完整三轴翻滚。放置前只更新草稿，已放件单次提交/单步撤销；不复制参照游戏资产或UI。

**真实依据**：公开重建第14步 ee9bf7321eac1730f894f1dbf511ef675c70a6ff；现有源行为核验仅作参考，实施以前述公开重建基线为准。app.mjs beginSelectedGesture/moveSelectedGesture/endSelectedGesture 已有真实直接手势，但以横向dx或竖向-dy作角度，无环线投影；endSelectedGesture 未跨3px阈值则显示精确面板。预览 beginDirectRotation/moveDirectRotation/stopDirectRotation 亦相同，而且轻点开启面板。index.html 现用22px SVG弧图标和44px热区，selected-leaders 与对象手柄已有避让。不能重复发明旋转账本、不能把更换图标视为实现。
实际 manualTiltFrame 提供真实局部轴/八角/中心及支承；已有 tiltExistingPart 保持最低世界Y而非固定中心Y，prepareTiltPlacement 保持最低边中心支承锚。真实9种 yaw×tilt 几何 probe：旋转增量0.25rad时已放件中心Y变化 -0.001907至+0.268906m，预览锚最大误差3.33e-16m；因此捕获时冻结交互参考中心，不可用每帧重算的几何中心反馈拖拽造成跳动，更不能改变原低点支承几何契约。原 manual_tilt + direct_move_handles 共26/26通过（Node24 vendored Three；不是环线实际实现或真实鼠标验收）。

一手参考：
- Three.js [TransformControls](https://threejs.org/docs/pages/TransformControls) 轴约束/本地和世界空间、旋转捕获释放与步进；项目应复用实际坐标及现有事务，借交互思想而非直接替换控制器。
- Unity [Positioning GameObjects](https://docs.unity3d.com/cn/2018.3/Manual/PositioningGameObjects.html) 线框球旋转工具、中心与枢轴差别，取两条必要环而非完整编辑器。
- [W3C Pointer Events Level 3](https://www.w3.org/TR/pointerevents3/) 原有参考；真实 pointer 捕获、取消、lostcapture 的一致生命周期。 

## 原H13/H14、UI-02/04/06/07、VW-635/680/613、FPSP07/10 返修切片（不新VW号）
| 任务 | 级别 | 独立实现/检验 | 最少正/反 |
|---|---|---|---|
| RINGS-01 | P0 | 依据真实 manualTiltFrame 八角/中心、yaw世界Y／tilt实际local z两轴投影两环。半径随构件尺寸及屏幕可用范围有界；近远、斜角、透视、非零yaw/tilt真实端点；近裁面、不合法源、过小/过大和不可见处不要假环。 | 12/20 |
| RINGS-02 | P0 | 原有暗底细线+亮色区分横纵，环线本身可拾取，悬停增亮、不用大按钮。交叉节点按屏幕距离与确定性策略选择，避免抢宽高厚拖柄；手机44CSS热区、边缘安全区、第一人称中心/工具栏可用，遮挡时缩减可见弧不跳屏。 | 10/16 |
| RINGS-03 | P0 | 抓住真实环段求角增量，使用当前投影/射线与冻结旋转平面上的向量，signed atan2 连续解包跨±180；近乎侧视的稳定屏幕切向备选或明确不可用。不能继续1px=1°随意横/竖拖而无关真实环。真实逆转、圆周四象限、急转急停及最后pointerup。 | 12/20 |
| RINGS-04 | P0 | 放置前沿 beginDirectRotation/restorePlacementAnchor真实消费者，固定锚、更新实际虚影/最终part；取消/非合法支撑/过期不写账本，松手仅保留草稿角而非直接落地。已有ctrl建议保持合法；不能复制成独立旋转数据。 | 12/20 |
| RINGS-05 | P0 | 已放件沿 board.previewControlledEdit/rotatePreview/closeRotation，同一版本/head；实时真实bake，松手一次提交、单次撤销，取消/恢复角度/异常/过期零写。保持最低世界Y（倾斜）和真几何尺寸、材质ID/六缓冲一致。 | 12/20 |
| RINGS-06 | P1 | 真鼠标/触屏/首人称输入仲裁，捕获后不因画面中心移动而跳；短点环不自动开面板，精确角度仍显式可选。保WASD、右键观察、双键释放、Esc、窗口失焦、切视角、移动/拆除、键焦点、触屏切ID真实交互；不要求纯键盘模拟拖动完成所有3D。 | 10/16 |
| RINGS-07 | P1 | 与尺寸及移动拖柄真实联动，手持期间原尺寸提示不串轴；选换对象时安全收起，真实小鼠两视角、多构件和大面积墙仍可读。所有旧工具入口不新增重复的浮栏；空视图、地板、门窗、窄墙、倾斜柱负控。 | 8/12 |
| RINGS-08 | P1 | 真联合可玩：打开HTML后不进精确面板，选择/预览墙或柱的横环旋30°、纵环倾20°、反向跨0°与180°，拖动尺寸，建造/再选/旋转/撤销；在桌面及模拟触屏各实际操作，记录手柄位置、实际角、rev/head、画面和六缓冲。 | 10/14 |
联合至少10正14反、保原613 Node与适用157/224浏览器测试；真浏览器鼠标连贯轨迹而非单纯触发click或CSS图，WebGL2同机位近中远、实际旋转及方向可读，硬件/真人手感另验。精确BASE/TREE/SHA、独立A1/B/A2正逆再正。三渲二继续独立优先；先Helium独立计算/交互前置和消融，之后同一Sol/Astra实际入口合装。不要另开branch，不动产品main。状态：已进入待领队列，未实施；原验收状态不变。
