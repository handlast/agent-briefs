# VW-649｜真实种子住宅屋顶坡度与朝向可编辑消费者

P1 / READY（仅已获所有者指派、勿重复领）。

实际8栋house同一双坡、局部脊向Z，峰高w/6。复用现有显示向量棱柱生成真实双坡，抽出明确有限的坡度/屋脊轴参数（默认保持旧terrace及stock输出），允许独立选择有效坡度/局部脊向（须随frontYaw正确变换），屋顶材质与墙高独立控制；不拿换种子、整屋缩放或转动街道代替屋面参数。至少以实际seed11的nw_06固定其余参数，比较坡度与脊向实际屋面投影边界、成员/标签、六缓冲和逐三角memberAt；两栋及不同seed、A/B/A。#225–226用于参数思想。现有ROOF-EDIT-1（473/474/477）的四坡内核和478/480真实坡面合同可复用才讨论四坡，缺原件/受限棱柱表达则WAIT；L/U合并保留475/479，不另造算法。负例至少负/NaN坡度、非法轴、不合法footprint、编辑扰动未选楼。输出实际顶点变化及旧输出保持，非实战与现实建筑工程。

## 共同执行边界
仅虚构游戏建造与静态预览。精确独立基线 [review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit `60b086bf24ee2de539083231789032951184d3bb` tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`；产品main c24d267不动。实际 `planDistrict(seed,30,'terrace')→generateBuilding(lot,seed)→bakeSector(parts,{keyColors:paletteColors,owner})`，不手造一栋房子、不静默替换stock、既有玩家编辑优先。独立正例、至少3个适用反例、联合真实几何、A/B/A及精确反向patch，身份/材质/源与有效域；无GPU/屏幕像素/UI输入不假证。只本地工作，不推远端、不自派模型、不外联；[自测合同](../HELIUM-SELF-CHECK.md)，独立纯文本patch + 精确tree/SHA/bytes/复跑命令由所有者确认回执。详[实际住宅与三研究](../batches/research-20261227-1650-house-viewer-roof-variants.md)。
