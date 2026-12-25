# VW-453｜都市真实构件与游戏可控破碎：抽象游戏技能形状与构件局部变化合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
给虚构技能统一抽象几何参数：局部点域、线/带状切割域、二维面及体积范围、方向/持续/材质权重是游戏数值；用独立合成参数匹配真实R3构件坐标，不按技能名字硬编码。已有真实技能消费者只能只读审查，新规则不触碰正式技能或现实武器。以游戏局部破碎输出候选而非真实危险攻击模拟。

## 验收与反例
固定同源真实构件，分别验证四种抽象域只改变重叠区域，效果域外不动、同seed确定且可复现；域边界正/反例、相同名字不同参数、不同名字相同参数、跨scene/错ID或非法尺寸拒。只离线视觉/逻辑草案。

## 交付
- 仅独立 `tools/vw_urban_components_453/`、`tests/test_vw_urban_components_453.*`、`docs/research/VW-453-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
