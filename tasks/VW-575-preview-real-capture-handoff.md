# VW-575｜真实同机位采集的启动与交接

状态：READY（所有者指派），P1。

## 范围
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。已有真实城市入口 `web/tw-buildings/city/index.html` importmap 指向 /vendor/three/build/three.module.min.js，并有实际 core module。前两批20份已静审，使用模拟Three而非真正库。青檐三层独立候选未入main，拿不到时不能冒用；本次优先当前真实城市预览。仅虚构游戏展示与非物理建造，原始生成数据只读，禁止改生产核心、实战、碰撞、真实世界结构或武器。

## 实际任务
沿当前城市 app 的真实预设/seed/机位/capture 等已支持选项，准备一个可供实际浏览器运行的采集入口或命令清单：固定视角/画面尺寸、选中前/后/撤销，采集实际截图和对应场景身份。若沙盒无浏览器，不做假PNG或只自报成功；以真实可识别运行命令和明确缺失为交付，供下一次高级模型少花token直接跑。

## 验收
实际入口、机位和状态代码路径可追溯；浏览器可用才采图，A2必须实际独立渲染。软件WebGL和硬件GPU分列，不伪造帧率。

## 交付
新增独立目录与必要文档/代码（可逆、无生产改动）；真实输入/运行命令、实际输出SHA/字节、独立patch与候选tree。明确能真实运行的部分与WAIT_INPUT。禁止代传凭据、自动邮件、push、远端分支/PR、自派代理、模拟器冒充真实结果；只由所有者人工确认回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：validateCaptureReceipt({pngPath:'nonexistent.png',rendererString:'WebGL fake'}) 返回READY_FOR_VISUAL_REVIEW。
验收边界：不存在的文件、伪renderer、纯标签、复制A1均WAIT_INPUT或拒绝。只接受实际可核文件、真实采集身份与A1/B/A2文件来源；无浏览器保持WAIT，不伪造截图，不再扩自报字段工具。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 01:50 共同封装（WAIT_INPUT，申请已可用）
仅真静态缓冲捕获请求，实际图/独立像素证据未得，伪PNG与错机位拒绝。 [第14套可用归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/PREVIEW-CONSUMER-SAVE-1)，详[结案](../batches/preview-consumer-save-1-packaging-20261228-0150.md)；已验部分不重领，旧固定源/GPU/生产WAIT。

## 2026-12-28 14:50｜浏览器环境阻塞处理
所有者允许先交真实可执行离线增量，实际屏幕留WAIT_INPUT；Dot已有独立软件WebGL2，接手实际截图。随件固定真实入口、依赖、seed、相机、尺寸、A/B/A命令、预期画面。原自测合同和真实消费者不变，禁止假截图或自报GPU。[三源和交接](../batches/research-20261228-1450-webgl2-capability-handoff.md)。


## 17:50｜外部开发者工作流及实证入口
真实GL2四阶段；未知materialVariant/camera/target未消费且同哈希，命名机位真改；新捕获入口须核实际值。 [三位开发者及真WebGL2复跑](../batches/research-20261228-1750-developer-feedback-and-real-consumer.md)。沿17:41六包，原任务状态与优先级保留，不重派、不新增工具或推main。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 18:40｜第一版真实试玩及用户反馈
[街角工坊真入口和用户反馈](../batches/creative-browser-1-real-playable-20261228-1839.md)。已通过的有限展示/编辑链保留，用户明确要求 Tiny Glade 式直接操作而非工程数字表单，原生Sol独立UI增量在途。原编号未完范围仍REVISE/WAIT；第一人称、花枝鼠与存档待独立合格修订。不重复领取及改产品main。


## 19:08｜三源：预览反馈、实际声音和真操作
[开发者一手源码及开发日志](../batches/research-20261228-1908-creative-preview-feedback.md)。沿本编号和19:00方案，真实提交、可见预览、动画及声音验证区分；Sol在途不重复，保持原状态/范围，不改main。


## 19:13｜第四版真操作验收和本轮玩家反馈
[反馈候选及下一步](../batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)。原有精确有限范围保留；用户要求自由旋转/可浏览的构件类型，现有独立原事务与工具接入，两个增量在途不重领，未完仍WAIT。产品main不动。


## 19:27｜五类可读构件与自由旋转真实合装
[真实结果和三源补证](../batches/research-20261228-1920-readable-building-tool-feedback.md)。已实现有限矩形地面放置、连续整数角度真实几何、独立转视角和五工具目录；软件浏览器合装20+10已过。真人理解、原生设备、组选择、高处连接与门窗等原缺口保留 WAIT/REVISE；只补对应未完边界，不领已交范围，不推产品 main。


## 2026-12-28 19:37｜有依赖的玩家体验准备包
仅在原真实接口依赖及无重复认领明确时执行；保留现有成果和WAIT范围。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。
