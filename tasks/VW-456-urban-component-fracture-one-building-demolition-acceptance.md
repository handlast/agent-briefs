# VW-456｜都市真实构件与游戏可控破碎：一栋真实都市构件破碎后的独立复验门槛

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源和范围
Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM Transactions on Graphics 32(4), DOI [10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者公开论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。借鉴游戏中可控、局部的几何碎裂和凸体分解/连通性思想；不照抄论文实现，专为虚构向量世界游戏显示和模拟，不涉及真实建筑结构破坏或武器设计、真实工程力学。当前真实单栋工具链R3已入main，已有VW136–143与149–156旧原型/待接入合同，须先读并复用；这一批是把新都市真实构件与统一可变形游戏破坏参数连接的前置研究，不重复旧任务、不绕过未合入的限制，不改生产、不改world_game.py。

## 独立工作
只读制定真实完整建筑候选的分阶段验收：原构件→可见显示/碰撞/眼睛的同源记录→局部虚构变化结果→碎片与原面更新、重新加载返回。合用已入主线R3工具链和既有VW138/140/141/143/156检查思路，先离线明确实际接入缺口；不修改生产、不助推未过的真实实战接入。

## 验收与反例
至少三种构件与四种游戏抽象域的有限对照；真实独立A1、候选B与真正重新运行A2，源hash/ID/完整几何/材质、受作用与未作用、体积/面/碰撞候选一致、跨帧/跨区错误及假A2反例。实战玩家穿行/破碎、原生GPU目前无实际输入标WAIT，不把原型图称正式玩法。

## 交付
- 仅独立 `tools/vw_urban_components_456/`、`tests/test_vw_urban_components_456.*`、`docs/research/VW-456-URBAN-COMPONENTS.md` 必要文件；各编号可独立运行，不依赖未回候选，不自行派agent，不推产品。
- 精确base/tree、真实源路径/身份/输入输出SHA与字节、独立可复现正反例、范围和失败回退，实际CPU测量；禁止伪造GPU/实战/截图，未测WAIT_INPUT。
- 按编号独立纯文本patch，4–10项合并一次所有者人工确认发送。不打ZIP、不提交未授权私人数据。


## 独立复验返工（12月25日 20:04 回执）
状态：REVISE。两种独立原件均已复验。扩展版确实独立重新采集 A1(seed11 387件/4644三角)、B(seed17 578件/6936三角)、A2(seed11)，A1/A2七缓冲逐字节一致。但复用A1冒A2、改role/geometry/index/world/revision、B错源/空/只改摘要、全伪空A均PASS；磁盘伪record改role/world并重签非法index仍PASS。小版只比较总量，异ID/负体积/重复ID/无ID等8类也假PASS。必须调用真实R3完整输入及合法索引校验、绑定真实源/世代/成员和七缓冲、验证非空及独立采集，逐成员属性/几何独立正确性和实际有区分的B；明确只读离线模型验证，非生产／原生GPU／游戏实测。

## 2026-12-27 10:12 独立返工复验：REVISE（保留静态内容真值）
固定c24d267，原件SHA/字节、独立tree 07d718d98c0cf86820dcd7b4e4cdffce5cc36333和正反应用吻合，6/6原测；原全伪合成记录已拒，真实生成内容检查可保留。根只真实采A1(seed11)和B(seed17)，深复制A1为A2，将run_nonce/capture_id/capture_timestamp_ns三个标签都换掉（timestamp用'not-even-a-timestamp'），默认verify_aba仍返回valid=true、r3_independently_verified=true，errors=[]。参考采集按(seed,world,revision)缓存，第三阶段并未独立执行；内容正确不证明A2真实再生成。明确只读静态等价结果与三次真正独立的采集流程分离，复用已有425/R3实际入口，须由验收端实际独立执行并保存三阶段结果，不以nonce/ID/time等自报名充当独立证据；缺真实输入WAIT_INPUT。禁止重复发框架或把离线当实战。
