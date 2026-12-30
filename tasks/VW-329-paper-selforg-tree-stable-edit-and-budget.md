# VW-329｜论文拆解：生成树的稳定身份、局部编辑与批量生成预算

状态：READY（Helium；论文研究第19批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Wojciech Palubicki, Kipp Horel, Steven Longay, Adam Runions, Brendan Lane, Radomír Měch, Przemyslaw Prusinkiewicz (2009), *Self-organizing tree models for image synthesis*, ACM TOG 28(3), Article 58，DOI [10.1145/1531326.1531364](https://doi.org/10.1145/1531326.1531364)，[作者项目及原文入口](https://algorithmicbotany.org/papers/selforg.sig2009.html)，[作者机构](https://wp.faculty.wmi.amu.edu.pl/Self.html)。借鉴枝芽竞争光和空间形成不同树冠的思路及可编辑生成，研究真实都市街景的通用向量构件表示。仅自制静态植物显示样本；不能从论文推断本引擎已达到性能或植物真实生理。原创离线原型和数据，不复制论文图文、受保护源码和资产。

原创固定种子静态枝条图的局部裁剪或弯曲编辑及撤销草稿；独立样本包含相邻枝和跨树实例，验证无关分支ID不变、无环/孤儿、重复编辑/撤销/重生成、有限资源。测1/20/30棵自制树的真实生成与缓存字节、时间分布、冷/热区、取消/失效；不能只计循环或声明预算。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256；实际输入、运行输出/原始数据、独立预期的正负例及可复跑命令。逐项对照原题的所有必需条件，缺输入标 WAIT_INPUT，缺实现标 PARTIAL 并留已有产物，禁止硬编码审计标签/无关循环计时/只以范围或数量判通过，不能把随附单测PASS当完整验收。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。每批4–10项，一次汇总清单及各独立纯文本补丁附件，按原人工确认发送，不打包ZIP。


## 2026-12-29 01:50 精准续验（P2、PARTIAL不变）
真实16树干/64冠簇均无显式ID，格栅锚点正确；补稳定ID、缓存键/容量/局部不漂移、真实成本。详[三源与数据](../batches/research-20261229-0150-vegetation-life-and-shape.md). 禁止改布局或新造植被引擎，P2手动且未领才做、缺原件WAIT_INPUT。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-02 / TG-06 / TG-13，稳定资源身份和局部过滤/更新。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。
