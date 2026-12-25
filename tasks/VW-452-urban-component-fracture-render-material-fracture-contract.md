# VW-452｜都市真实构件与游戏可控破碎：真实构件材质与游戏碎片显示数据合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
结合Neon独立都市材质候选及main既有材质桥，建立闭合、不同形状组件到虚构碎片的完整属性传递契约。保持原本外表面连续色韵/UV/role，新增的断面明确使用游戏约定的内部表面材质字段；渲染与眼睛只读真正同源碎片身份，不能凭贴图伪造破洞。

## 验收与反例
使用真实R3单栋至少窗/混凝土/金属三类可取件、实际原normal/UV/aCol/aSem/index/ID；分别对原面、游戏切面、变换/复位独立验证；重复面、漏色、丢ID、切面错误套玻璃纹、LOD出现旧图形均拒。缺真实浏览器画面诚实WAIT。

## 交付
- 仅独立 `tools/vw_urban_components_452/`、`tests/test_vw_urban_components_452.*`、`docs/research/VW-452-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。
