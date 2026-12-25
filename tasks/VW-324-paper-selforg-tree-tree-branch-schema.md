# VW-324｜论文拆解：通用有向枝条与芽点的中性数据结构

状态：READY（Helium；论文研究第19批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Wojciech Palubicki, Kipp Horel, Steven Longay, Adam Runions, Brendan Lane, Radomír Měch, Przemyslaw Prusinkiewicz (2009), *Self-organizing tree models for image synthesis*, ACM TOG 28(3), Article 58，DOI [10.1145/1531326.1531364](https://doi.org/10.1145/1531326.1531364)，[作者项目及原文入口](https://algorithmicbotany.org/papers/selforg.sig2009.html)，[作者机构](https://wp.faculty.wmi.amu.edu.pl/Self.html)。借鉴枝芽竞争光和空间形成不同树冠的思路及可编辑生成，研究真实都市街景的通用向量构件表示。仅自制静态植物显示样本；不能从论文推断本引擎已达到性能或植物真实生理。原创离线原型和数据，不复制论文图文、受保护源码和资产。

原创静态生成数据契约：根、节点/芽、父子枝、局部方向、长度、半径、树冠叶簇、种子和稳定ID。实现真实图验证及三种人工样本：直立行道树、宽冠树、灌木，明确单位/坐标、根/连通、环、孤儿、重复ID、零长及非有限输入反例。不得将视觉枝图当物理权威。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256；实际输入、运行输出/原始数据、独立预期的正负例及可复跑命令。逐项对照原题的所有必需条件，缺输入标 WAIT_INPUT，缺实现标 PARTIAL 并留已有产物，禁止硬编码审计标签/无关循环计时/只以范围或数量判通过，不能把随附单测PASS当完整验收。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。每批4–10项，一次汇总清单及各独立纯文本补丁附件，按原人工确认发送，不打包ZIP。
