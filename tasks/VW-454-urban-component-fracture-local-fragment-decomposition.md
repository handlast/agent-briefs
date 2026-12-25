# VW-454｜都市真实构件与游戏可控破碎：自由多边形游戏碎片的局部分解原型

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
原创离线研究可控凸多边形/体素组合对虚构局部破碎域施加有界噪声与形状参数，从真实闭合向量构件生成连续非规则碎片、保持未作用区域的原几何与ID，断面为合法闭合新面。借鉴论文局部与可控分解思想而不复制实现；已有VW140/152几何合同须复用或明确差距，不做现实破坏预测。

## 验收与反例
在真实R3墙体等闭合构件的小型游戏副本做可重复局部片形测试：体积守恒与非重叠、洞口保留、远处不动，禁止把全物体均匀删格当局部自由碎片；相同参数seed相同，变seed合理不同，零作用/重复作用/边界/退化回退，记录CPU资源且不宣称实战。

## 交付
- 仅独立 `tools/vw_urban_components_454/`、`tests/test_vw_urban_components_454.*`、`docs/research/VW-454-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
