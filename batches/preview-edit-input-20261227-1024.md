# 2026-12-27 10:24｜真实玩家建造交互 P1/P2 补给（VW593–604）

本波12个独立任务，7 P1、5 P2。当前真实city/app.mjs 只有OrbitControls、dblclick点选ID和dirty渲染循环；render.mjs的pickMember只给id。研究输入 #186 Three r180 [Raycaster](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/core/Raycaster.js)、#187 [TransformControls](https://raw.githubusercontent.com/mrdoob/three.js/r180/examples/jsm/controls/TransformControls.js)、#188 W3C [Pointer Events Level 3](https://www.w3.org/TR/2026/REC-pointerevents3-20260630/)。每号解决不同工具接口，先以真实相机/成员/生成器为底座而不是建筑样板；只作可复用独立候选。

| 优先级 | 任务 |
|---|---|
| P1 | [VW-593 真实画布坐标与相机射线统一入口](../tasks/VW-593-preview-pointer-viewport-ray.md) |
| P1 | [VW-594 真实点选返回当前LOD成员与编辑上下文](../tasks/VW-594-preview-pick-member-context.md) |
| P1 | [VW-595 玩家沿构件轴拉伸的真实米制增量](../tasks/VW-595-preview-axis-drag-metric.md) |
| P1 | [VW-596 玩家在约束平面上移动构件的坐标计算](../tasks/VW-596-preview-plane-drag-metric.md) |
| P1 | [VW-597 真实拖动指针捕获、取消和唯一提交](../tasks/VW-597-preview-pointer-transaction-events.md) |
| P1 | [VW-598 OrbitControls与建筑编辑拖动互斥](../tasks/VW-598-preview-orbit-edit-arbitration.md) |
| P1 | [VW-599 高频拖动合并与最终实际输入一致](../tasks/VW-599-preview-pointer-coalescing-commit.md) |
| P2 | [VW-600 屏幕像素吸附阈值与滞回选择](../tasks/VW-600-preview-snap-screen-distance.md) |
| P2 | [VW-601 编辑手柄和建筑表面竞争时的点选优先级](../tasks/VW-601-preview-gizmo-hit-priority.md) |
| P2 | [VW-602 精确长度输入与合法参数单位适配](../tasks/VW-602-preview-dimension-numeric-input.md) |
| P2 | [VW-603 在真实所选构件上自动聚焦且保留相机姿态](../tasks/VW-603-preview-camera-member-focus.md) |
| P2 | [VW-604 真实主视角框选与清晰的可见性边界](../tasks/VW-604-preview-screen-region-selection.md) |

P1 593–599 可由已获所有者授权的执行端在未重复认领时领取；P2 600–604由所有者手动指派。各任务独立用实际基线能推进的范围，不凭空依赖未完成模块，组合后再做真联合验收。与上一波不合格返工分开：见 [定向回修](helium-rework-20261227-1024.md)。586已交真实联合候选，587预留独立验；不要重复安排联合封装。无改主线/外部自动发送。
