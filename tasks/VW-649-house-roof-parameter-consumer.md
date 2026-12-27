# VW-649｜真实种子住宅屋顶坡度与朝向可编辑消费者

P1 / REVISE（17:50 已交 HOUSE-ART-2 封装修订，勿重复领）

实际8栋house同一双坡、局部脊向Z，峰高w/6。复用现有显示向量棱柱生成真实双坡，抽出明确有限的坡度/屋脊轴参数（默认保持旧terrace及stock输出），允许独立选择有效坡度/局部脊向（须随frontYaw正确变换），屋顶材质与墙高独立控制；不拿换种子、整屋缩放或转动街道代替屋面参数。至少以实际seed11的nw_06固定其余参数，比较坡度与脊向实际屋面投影边界、成员/标签、六缓冲和逐三角memberAt；两栋及不同seed、A/B/A。#225–226用于参数思想。现有ROOF-EDIT-1（473/474/477）的四坡内核和478/480真实坡面合同可复用才讨论四坡，缺原件/受限棱柱表达则WAIT；L/U合并保留475/479，不另造算法。负例至少负/NaN坡度、非法轴、不合法footprint、编辑扰动未选楼。输出实际顶点变化及旧输出保持，非实战与现实建筑工程。

## 共同执行边界
仅虚构游戏建造与静态预览。精确独立基线 [review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit `60b086bf24ee2de539083231789032951184d3bb` tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`；产品main c24d267不动。实际 `planDistrict(seed,30,'terrace')→generateBuilding(lot,seed)→bakeSector(parts,{keyColors:paletteColors,owner})`，不手造一栋房子、不静默替换stock、既有玩家编辑优先。独立正例、至少3个适用反例、联合真实几何、A/B/A及精确反向patch，身份/材质/源与有效域；无GPU/屏幕像素/UI输入不假证。只本地工作，不推远端、不自派模型、不外联；[自测合同](../HELIUM-SELF-CHECK.md)，独立纯文本patch + 精确tree/SHA/bytes/复跑命令由所有者确认回执。详[实际住宅与三研究](../batches/research-20261227-1650-house-viewer-roof-variants.md)。

## 2026-12-27 17:50 根独验
真实屋顶改position；nw_06连续x=.6重复yaw 0→π/2→π，回z/1:3仍π/2，原503ec3aff2cb与2816980e67ea→dae6e6ac92c9→1554bf9415b3不等；spec.gableRise 1.511875与实际3.260651脱节，occluders仍旧。相对原真实source spec派生、配套一致、重复与撤销回真。REVISE。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。HOUSE-ART-2已接手对应范围，勿重复领取。不推产品main、不新编号。

## 2026-12-27 18:06 HOUSE-ART-2 根独验
PREP_REVIEWED：原地块再生双坡方向、坡度与材质，遮挡盒同步，重复无累积，默认可精确回退。四坡及曲面仍未实现。 23/23真实城市测试，额外38栋145464三角；精确回退。已私有封装，勿重复领取原范围；候选未公开。详[统一复验](../batches/house-art-2-packaging-20261227-1806.md)。
