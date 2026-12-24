# VW-100｜真实眼睛能力探针（VW-088 前置）

**Helium / READY_PREP，VW-088 前置。** 基线已发布 `06a9a45f579472ef8a79b9c87bc1443aea623ffc`，眼睛独立模块已合 main。先核对远端。只做本编号，不自行派 agent、不 push、不建远端分支。当前 main 不含未获准发布的三层异形运行时；禁止用未知候选或合成画面冒充实战。交付精确基线、独立补丁及 SHA256、复跑命令、原始结果和 PASS/FAIL/UNTESTED，邮件按编号回执。涉及依赖缺失时明确阻断，不修改主线。

从实际 /playtest 选角、真实 WS、真实 draw 取证，测试已发布 captureShapeFrame/readShapeFrame。现有 probe_typed_shape_eye.py 要求 box 存在，若 main 没有异形渲染批次须如实报告 unavailable，继续验证 scalar 真实输出、空区域、过期捕获、分页字节、相机/draw、renderer 未提交与零记录不是世界空。独立脚本应自动识别实际可用 kind，并提供真实正文证据，不靠截图；存在新 batch 才验证匹配的 owner/member、长宽高、yaw、顶底高度。分别运行正常与 shellIndex=1，不能把两批帧拼成同帧。输出可机器读取的 capability manifest，列每项 PASS/FAIL/UNAVAILABLE；不修改引擎渲染。
