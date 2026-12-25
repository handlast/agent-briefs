# VW-450｜都市真实构件与游戏可控破碎：不同轮廓尺寸与旋转的通用都市构件草稿

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
在独立离线构件层参考R3、既有TW grammar，补通用可变尺寸矩形/斜面/凸多边形单元与组合：柱间、幕墙玻璃+窗框、窗台、檐口、雨棚、楼顶围栏、立面转角与多种真实连接。避免用固定标准盒堆斜边；数据可被同一生成器和编译器理解。明确当前编译器不支持真实几何的范围；不另造生产几何系统。

## 验收与反例
至少三类都市楼体尺寸/旋转/轮廓，真实源构件与独立生成的候选组；闭合体/表面连续、合法净空、合法材质、ID唯一、重复/交叠/零尺寸/缺面和旋转锯齿反例，逐项原始几何与数据源，不把单一材质贴图当新组件。

## 交付
- 仅独立 `tools/vw_urban_components_450/`、`tests/test_vw_urban_components_450.*`、`docs/research/VW-450-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
