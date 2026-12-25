# VW-552：真实只读稀疏索引独立验收门禁

状态：READY，Helium 独立研究/离线原型。基线 handlast/vector-world 9b03fe4767bcee809bf2a7d79878bca23d84a215，tree 0738805e6b949020a3b9575502c6ccff714609ed。

## 论文与限界
Sylvain Lefebvre, Hugues Hoppe (2006), *Perfect Spatial Hashing*, ACM TOG 25(3):579–588, DOI 10.1145/1141911.1141926，[作者](https://hhoppe.com/proj/perfecthash/)。研究静态稀疏图形记录的紧凑只读直接查询，区别 VW529–536 的占用树共享及其他空间层级。只针对自制游戏静态建筑显示/离线眼睛数据，非物理、碰撞、瞄准或导航。原向量、渲染权威及生产路径不改；不把整数索引格子当建造网格；不得将论文耗时当本引擎实测。

## 独立任务
独立最小实现/参考字典复核静态键全集、所有负载、缺失点、版本和A/B/A；不得依赖其他未交任务或相信候选的自报PASS。

## 验收
从真实main独立三次生成，oracle对照逐键逐值；至少错源、漏记录、错槽、伪A2、恶意非成员、空表、预算非法7类反例；出完整来源与可复跑证据。

先定位真实源和消费者（AGY R3、web/tw-buildings、tools/vw_toolchain），从固定主线真实生成并记录源commit/tree、文件SHA、seed/building/版本、数据数量；如某来源不支持，标明WAIT_INPUT，不用自造数据冒充。每项原型独立，不依赖其他未回补丁。原始记录和几何保持一致，测试须独立oracle，不能仅测试候选自己。仅新增离线tools/tests/docs，交独立纯文本 .patch、SHA256、字节数、精确候选tree、逐条测试与复跑命令、局限，GPU/真实实战未测则WAIT_INPUT；不改生产、不推main、不发ZIP、不复制论文源码/图。不能满足目标标PARTIAL/REVISE，不伪造PASS。
