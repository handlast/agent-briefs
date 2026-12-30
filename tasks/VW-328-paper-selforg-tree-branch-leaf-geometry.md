# VW-328｜论文拆解：枝条扫掠和叶簇的可复用显示几何

状态：READY（Helium；论文研究第19批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Wojciech Palubicki, Kipp Horel, Steven Longay, Adam Runions, Brendan Lane, Radomír Měch, Przemyslaw Prusinkiewicz (2009), *Self-organizing tree models for image synthesis*, ACM TOG 28(3), Article 58，DOI [10.1145/1531326.1531364](https://doi.org/10.1145/1531326.1531364)，[作者项目及原文入口](https://algorithmicbotany.org/papers/selforg.sig2009.html)，[作者机构](https://wp.faculty.wmi.amu.edu.pl/Self.html)。借鉴枝芽竞争光和空间形成不同树冠的思路及可编辑生成，研究真实都市街景的通用向量构件表示。仅自制静态植物显示样本；不能从论文推断本引擎已达到性能或植物真实生理。原创离线原型和数据，不复制论文图文、受保护源码和资产。

以独立自制枝条图生成变径树干/枝条、连接过渡与实例叶簇的静态显示网格。验证不同转角、短枝、锐分叉、重合/零半径、叶朝向、近远简化、身份对应；输出可复跑原始顶点/索引/实例数据、边界错误、三角与字节数。不得把独立渲染样板称为实际游戏整合，维持真几何与碰撞分离。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256；实际输入、运行输出/原始数据、独立预期的正负例及可复跑命令。逐项对照原题的所有必需条件，缺输入标 WAIT_INPUT，缺实现标 PARTIAL 并留已有产物，禁止硬编码审计标签/无关循环计时/只以范围或数量判通过，不能把随附单测PASS当完整验收。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。每批4–10项，一次汇总清单及各独立纯文本补丁附件，按原人工确认发送，不打包ZIP。


## 2026-12-29 01:50 精准续验（P2、PARTIAL不变）
实际创作候选16株、64个同形冠簇、每株3个木盒枝干。只复用已有网格，先修历史空隙与退化，再接真实树源、比轮廓/根锚/预算/固定默认；详[三源与数据](../batches/research-20261229-0150-vegetation-life-and-shape.md). 无原件WAIT_INPUT、P2手动领取，不重领。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-06 / TG-12 / TG-13，真实植被地表和渲染成本。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。
