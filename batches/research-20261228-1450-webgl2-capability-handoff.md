# 14:50 三源｜Helium 缺 WebGL2 时继续真实代码，Dot 接手实际出图
所有者14:49指出对端经常缺WebGL2；14:50转述对端愿意先做439/299代码，已明确可先推进。只针对虚构普通建筑显示，沿已有571/575及LOOKDEV、MIRROR实拍路径；不新增编号、工具或生产入口。
## 三份一手资料（#354–356，官方开发文档非论文）
- #354 [Chromium SwiftShader](https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/swiftshader.md)：软件WebGL可用于无硬件GPU环境；新版本在某些系统不自动回退，需明确选择。先尝试默认；只对隔离、已审查的本地自有页面，在环境和安全策略许可时才显式启用软件渲染，不能对任意外站放宽安全。不能把SwiftShader计时当硬件GPU。
- #355 [Playwright Browsers](https://playwright.dev/docs/browsers)：浏览器二进制与Playwright版本相关，CPU有而浏览器/运行依赖无时，先报告；无需重写WebGL1。可用已有匹配的Chromium/headless shell；只有对端环境允许依赖安装时才用官方安装流程；不破解权限、不绕限制、不自动改系统设置。
- #356 [Khronos WebGL2 specification](https://registry.khronos.org/webgl/specs/latest/2.0/)：实际上下文、GLSL ES 3.00编译、程序链接、draw、readPixels、getError分别提供不同证据；仅有browser/renderer标签不是实际运行。不是性能结论。
## Dot 当次独立真实探测
Chromium 158.0.8127.0 + Playwright，隔离自有HTML，阻断所有联网；16×16画布真实 getContext('webgl2'), GLSL300ES顶点与片元着色器、link、全屏三角、(8,8) readPixels(RGBA UNSIGNED_BYTE)。默认及显式软件模式两次独立启动均 context=true, vertex=true, fragment=true, link=true，实际像素 [64,128,191,255]，glError=0；实际renderer ANGLE Google Vulkan 1.3 SwiftShader Device (Subzero)，WebGL2/OpenGL ES3.0。不是硬件GPU、不是对端设备诊断。此前LOOKDEV-1真街景与MIRROR-1已在同类软件WebGL2运行，6组预设往返、单真实平面镜像及街道截图归档。无需再写新的渲染器或仅测自报字段的工具，也不用只为截图启动高阶模型。
## 执行交接（对端若无浏览器）
- 439：在已验LOOKDEV+MIRROR真实代码路径完成通用可见玻璃选择，运行真实Three r180和源几何的正反例，保留单平面预算/资源回退；299：复用真实现有深度图来源，提交实际遮挡源与绘制级可调用候选，不用数组接口或建筑特例。原验收合同及历史反例仍生效。
- 可用本地原产品HTML/本地vendor assets、真实seed和镜头，不访问外网；先查浏览器和真实WebGL2。如果仅缺浏览器/运行依赖，实际可运行的CPU代码和测试继续；将软件/硬件屏幕明确标为WAIT_INPUT，给出基线commit及tree、候选tree、SHA256、独立补丁、依赖与启动命令、实际原预览URL参数、A/B/A步骤、固定尺寸和镜头、预计差异区域/资源预算。无真实组件消费者的候选仍REVISE，不能以环境缺失为借口假接口。
- Dot收到后用自身已验证的软件WebGL2，在静审、隔离并重放精确补丁之后独立实际出图，保留图像原件/renderer/真实引用和切换回退；仅屏幕证据通过才将该部分升级。原生GPU性能和正式产品仍WAIT。若当前候选互相冲突，独立各验、联合再验，不打包假绿。其余所有视觉任务沿同一个交接流程。现有邮件回执需所有者确认，缺回执不启动重复任务。
