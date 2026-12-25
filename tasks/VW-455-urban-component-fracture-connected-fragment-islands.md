# VW-455｜都市真实构件与游戏可控破碎：游戏碎片连通与未受影响构件保护

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
从真实组件组成的游戏空间虚拟连接，研究局部切开后的独立连通岛，稳定的支持标签与断开事件、保持未受影响的其余组件。比较原独立支持缓存工具VW142已有能力，限纯离线游戏逻辑；非现实工程承重、非真实目标破坏。

## 验收与反例
真实单栋构件中抽取合法同源子图，合成可控局部切开后由独立图遍历验证岛分类、外部支持及静态保留，删除连接、重复边、孤立/连通分支与旧ID回退；任何现实工程参数均不引入。真实坍塌表现/跨区生命周期和实战仍WAIT。

## 交付
- 仅独立 `tools/vw_urban_components_455/`、`tests/test_vw_urban_components_455.*`、`docs/research/VW-455-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
