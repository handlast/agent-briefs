# 1月1日 21:50｜林间工坊阴影边缘 R4（原号返修，已批准）

**状态：已派，待实际回件及独立验收。** 2 P0 / 1 P1。不要另建远端分支，不改产品 main；不新建全球 VW 编号。已有光影和材质任务保留原状态。

## 真正基线与复现

产品 `handlast/vector-world/main` commit `69bb2f3858416fada9c1abd674eff562de99257c`，tree `400067c09bc63720cd6ec0f1e33e95f6bfcc738f`。真实玩家从 `/playtest` 进入 `/previews/creative/`，不是旧独立 helper 或历史 Step-14。以真实 woodland_scene、city shaders、woodland_house_shadow、既有 groundMaterial 和 Three shadow map 为消费端；先锁定实际源/树，不能取得精确基线则明确 WAIT_INPUT。

软件 Chromium ANGLE SwiftShader WebGL2 同 seed11 / 同机位 / 黄昏；原版 A、屋影接收面深度校正 B、单独禁用材质森林静态树影 C、树影 512→1024 D、1024+12个双线性深度比较采样 E，共5种真实状态，五件源构件、237285渲染三角、5268动态房屋投影三角不变，0 GL/页面错误。A/B/A精确恢复；B单独关屋影与A关屋影精确相同。相对 A 黄昏 RGB 任一通道差>5的像素数依次 B 3804、C 31288、D 12410、E 12463。C 说明墙面大块锯齿暗影主要来自森林静态树影，不全是建物自遮挡；E 实图阴影边缘柔和且保真遮挡。**E 是诊断，不是产品定案**：静态 R32F 1MiB→4MiB，6→48次显式读取，性能/旧城市/真机未验。不得直接套 E、删真实树影、做固定小屋特例或把像素变化数当艺术质量。

## 原号实际派工（可并行前置，唯一合装顺序为 1→2→3）
| 原号/优先级 | 交付范围与最低门禁 |
| --- | --- |
| **H4 / VW-299/306，P0** | 树影与房屋影独立消融和真实接收，一致光空间，保留真正日照、屋檐、门窗洞与玻璃语义。**10正14反**：两路关闭/恢复、不同树冠和屋檐、移/拆/撤销、透明片；空场、无树、斜照、边界、非法法向、精度/偏移过大、接头脱影、旧真实消费者等。 |
| **H7/H8 / VW-299/609，P0** | 原采样器512/1024、比较结果双线性与有界半影的同机位矩阵；在真实日照保树影，木墙/瓦/门窗边缘柔化，不动材质底色、不以模糊遮盖形体。**10正14反**：昼暮夜，至少三种真实结构与机位、树影移开、禁太阳、细缝、近中远；防漏光/浮影/过度模糊/阴影消失，旧城市默认精确回归。 |
| **H5/H6 / VW-306/424/425/503，P1** | 实际性能及一致性预算：静态深度重烘 CPU p50/p95、真实绘制/程序/三角、唯一纹理字节，适用硬件计时器存在时实测 GPU；不得把 JS 提交计时称 GPU 实耗。相机运动不重复烘焙；树影与地面原生投影一致性需实拍。**8正12反**：低端回退、预设、窗口、保存复开、旧城入口、图边界、非法输入、资源释放及错误恢复等。 |

联合真实浏览器至少 **6正8反**，必须运行当前正式菜单入口、原有回归、A/B/A及正逆再正树可逆、同机位近中远及日暮画面、真实源构件/几何/账本不变，截图和实测开销逐项说明；真实硬件GPU和真人审美未验就标 WAIT_INPUT。仅以真实可见结果为后续接入依据，不接受仅新增 helper/假消费者或只报测试数。返件以小包独立 forward/reverse patch、准确 BASE/TREE/SHA256、验证报告和原始证据交付，单次邮件宜1–2份补丁附校验。

## 一手参考
- Microsoft [Common Techniques to Improve Shadow Depth Maps](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/common-techniques-to-improve-shadow-depth-maps)：偏移自遮挡、过量偏移脱影。
- Microsoft [Cascaded Shadow Maps](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/cascaded-shadow-maps)：接收平面深度校正与采样范围。
- NVIDIA GPU Gems, Bunnell/Pellacini [Shadow Map Antialiasing](https://developer.nvidia.com/gpugems/gpugems/part-ii-lighting-and-shadows/chapter-11-shadow-map-antialiasing)：深度比较结果滤波和质量/成本取舍。
