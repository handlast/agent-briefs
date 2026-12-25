# VW-451｜都市真实构件与游戏可控破碎：可进入都市室内构件组合与真实承托合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
只离线设计多层墙/门窗洞、楼板和楼梯、梁柱和栏杆、室内隔断、门框和家具的组成规则。在真实当前可用compile_shape和旧VW136/137/149/151限制下记录哪些确能编译、哪些未接入；维持R3稳定member ID，材质表现只读取构件。虚构游戏中装饰性与承托性标记是玩法参数，非工程结构规定。

## 验收与反例
一栋可进入的现代商办候选层和不同楼层草案，合法门洞/楼板开口与旧实际compile_shape二十格门框测试，不用整盒替代实体、避免半格偏差；空间连通/净空、重复楼层、假门、悬空家具与假连接反例，未实际运行游戏标WAIT。

## 交付
- 仅独立 `tools/vw_urban_components_451/`、`tests/test_vw_urban_components_451.*`、`docs/research/VW-451-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
