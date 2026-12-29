# VW-680｜第一人称普通建造漫游与界面输入仲裁
状态：READY；优先级：P0（2026-12-29 20:27 所有者明确试玩阻塞，立即处理WASD最低切片）。用户 18:04 明确第一人称主控，18:10授权发布任务。
复用现有 Three 画布/相机和建造预览，独立挂载控制模块，WASD普通漫游、鼠标看方向、Esc释放、失焦清状态、面板编辑不触发移动；鼠标锁不可用时明确拖看替代。可选切换角色观察视角，不改其它玩法。无需B的模型即可验收，测试实际页面事件、相机变化、界面抢占、边界及重复挂载卸载。
固定产品main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，先核最新；手建从[合装真实工具链](https://github.com/handlast/vector-world/tree/6d02fe09e13c43eb79245e3866443f9b7091c061/archives/verified-tools/CONSOLIDATED-MAIN-CHAINS-1)的 forward.patch 精确得到 tree 926cd4e7fc78a058d4e16bbdd77a4cca14620be9；景观从公开 ART 60b086bf24ee2de539083231789032951184d3bb / 9c7ac29492ce8518ccd5242b0c2521561c07c578 及 LOOKDEV/MIRROR 独立归档（实际确认后选择；不盲叠）。仅虚构生活/自由建造演示、独立候选，不改生产、main或其它玩法，不另造游戏引擎。不得复制未获许可资源。分包独立、同一共享接口不并发修改；先认领并确认实际基线，已在途/完成跳过。
硬验收：每个代码包至少8个独立正例、12个有针对性的反例，联合至少6正8反；原回归与适用历史反例真实复跑，禁止只测试新helper、自报哈希、自比同对象或手工伪A2。使用正常页面入口、真实输入事件、实际构件源/ID/版本与渲染缓冲、独立A1→B→回退/重新执行A2，未选对象不变。输入边界、重复事件/旧revision、cancel、退出指针锁、失焦、重载、非法材质/尺寸/源、资源释放、未知键至少覆盖适用项。无WebGL2仅交可复跑代码及命令并标WAIT_INPUT，不能拿模拟像素冒充；Dot另跑真实Chromium WebGL2（软件与原生GPU分开）。最终至少一个普通用户实际能启动的HTML入口或明确本地HTTP启动命令，控制说明、原始截图/操作日志（有则提交）、精确正逆patch/tree/SHA256/bytes、未通过及原因；用户验收前不推main。
[工作包 A](../batches/helium-first-person-creative-demo-20261228-1810.md)


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 18:40｜第一版真实试玩及用户反馈
[街角工坊真入口和用户反馈](../batches/creative-browser-1-real-playable-20261228-1839.md)。已通过的有限展示/编辑链保留，用户明确要求 Tiny Glade 式直接操作而非工程数字表单，原生Sol独立UI增量在途。原编号未完范围仍REVISE/WAIT；第一人称、花枝鼠与存档待独立合格修订。不重复领取及改产品main。


## 18:48｜第二版实际用户反馈改动
[CREATIVE-DIRECT-1真实入口](../batches/creative-direct-1-ui-feedback-20261228-1848.md)。仅已实际支持的场景拖拽、选中、颜色/三轴尺寸与撤销有效；未完范围仍REVISE/WAIT，保原有验收/优先级、不重领及改main。


## 19:08｜三源：预览反馈、实际声音和真操作
[开发者一手源码及开发日志](../batches/research-20261228-1908-creative-preview-feedback.md)。沿本编号和19:00方案，真实提交、可见预览、动画及声音验证区分；Sol在途不重复，保持原状态/范围，不改main。


## 19:13｜第四版真操作验收和本轮玩家反馈
[反馈候选及下一步](../batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)。原有精确有限范围保留；用户要求自由旋转/可浏览的构件类型，现有独立原事务与工具接入，两个增量在途不重领，未完仍WAIT。产品main不动。


## 19:27｜五类可读构件与自由旋转真实合装
[真实结果和三源补证](../batches/research-20261228-1920-readable-building-tool-feedback.md)。已实现有限矩形地面放置、连续整数角度真实几何、独立转视角和五工具目录；软件浏览器合装20+10已过。真人理解、原生设备、组选择、高处连接与门窗等原缺口保留 WAIT/REVISE；只补对应未完边界，不领已交范围，不推产品 main。


## 2026-12-29 20:27｜P0 WASD即用镜头
[真实接口、官方宣传与最低验收](../batches/creative-wasd-p0-20261229-2027.md)。先实现自由创作视角平移，真实当前da34候选，其他第一人称/角色/指针锁仍待后续，不重复认领。此切片独立worker在途；其余材质返工由Helium原任务继续。用户明确WASD第一优先，不开昂贵模型或修改产品main。


## 20:36｜WASD最低切片：LIMITED_PLAYABLE_PASS
20:36 WASD最低切片实际通过，[独立验收](https://github.com/handlast/vector-world/blob/028e60d9968f8aba8793e9da044fa66e6b607db9/reviewed-receipts/CREATIVE-WASD-1-20261229-2036/INDEPENDENT.md)：da34bdeb→dd5cc6f6→原树→再正，327/327，真实W/A/S/D、斜向、停止Esc、菜单/输入不抢，触屏画墙中W不移动相机、删/撤六缓冲精确；已给用户HTML。不是完整FPS或第一人称角色，真实硬件手感WAIT。
整个VW-680继续P0但不重复派已验WASD；完整FPS、鼠模型、锁鼠/用户真机验证另依现有任务。