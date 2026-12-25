# VW-449｜都市真实构件与游戏可控破碎：现代都市可组合构件库存与实际缺口

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
从真实 city/district、grammar、bake、已发布R3单栋七缓冲、现有向量编译器 `engine/vector_structure_shapes.py` 读取实际范围与角色；列现有墙、窗框、玻璃、柱梁、屋檐、楼梯、栏杆、楼板、门、家具/街景关联。区分独立装饰、真实可进入几何和渲染假室内，明确未提供或仅显示的构件。以数据清单为后续扩建，而非另做一间演示小屋。

## 验收与反例
三种现代都市楼体真实seed/lot及实际R3记录、全部role/ID/全局LOD/尺寸/形状、未支持种类清单，至少三类未覆盖建筑形式具体证据。重复ID、假几何、显示贴图误当真实构件、楼层身份混用明确拒。

## 交付
- 仅独立 `tools/vw_urban_components_449/`、`tests/test_vw_urban_components_449.*`、`docs/research/VW-449-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
