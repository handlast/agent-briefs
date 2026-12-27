# VW-652｜真实立面格栅与遮阳构件的有界语义挂接消费者

P1 / REVISE（17:50 已交 HOUSE-ART-2 封装修订，勿重复领）

实际110栋house格栅每槽同样五根，固定主立面首开间。读取原候选的真实face/开间region/窗框成员（不得以伪标签或ghost host代替），复用542已证挂接逻辑和原木格生成，提供通用受限密度/间距/位置可选参数与不装的合法变体；同一族风格可复用，不用每栋if特例。可给主、次立面不同默认优先级，角地连续关系明确且不机械重复；同一seed固定其余参数，只让选定合法宿主新选择实际改变位置/数量/六缓冲且其它成员不变。真实窗/门不因装饰被伪装成通行口，装饰不能越入声明禁区；未知/错face或旧身份、零/NaN间距、同位重复、超宿主边界、未选构件被扰动至少3反例。与650入口、649屋面、645调色独立；已有屋面配件592未解锁不要造假锚点。#229为实践思路，非照搬网格模板或生成LOD贴图替真实构件。

## 同一真实基线与行为边界
[review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit `60b086bf24ee2de539083231789032951184d3bb` tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`；产品main c24d267不动。真实生成入口 `planDistrict(seed,30,'terrace')→generateBuilding(lot,seed)→bakeSector(parts,{keyColors:paletteColors,owner})`。只虚构游戏静态/编辑消费候选，保留默认stock与旧terrace，必须复用真源、实际成员/六缓冲/三角来源及至少3独立适用负例、正例、A/B/A和回退，未证GPU/UI/通行明确WAIT；不造新通用验收平台、不逐栋手修、不推远端、不自派代理、不外联。独立纯文本patch/精确tree/SHA/bytes/复跑命令、[自测合同](../HELIUM-SELF-CHECK.md)，按所有者指派确认回件。详[三源研究与1200栋实际扩大样本](../batches/research-20261227-1720-constrained-facade-variation.md)。

## 2026-12-27 17:50 根独验
实际count3 spacing .6合法；count9 spacing .12接受8处相邻重叠（实际hash8d15bc711fd6）。源槽、合法密度/间距、拒重叠、重复/恢复稳定。保留可编辑正例。REVISE。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。HOUSE-ART-2已接手对应范围，勿重复领取。不推产品main、不新编号。

## 2026-12-27 18:06 HOUSE-ART-2 根独验
PREP_REVIEWED：实际窗宿主包络、合法格栅重排/删减、拒绝重叠，保留非编辑角色。 23/23真实城市测试，额外38栋145464三角；精确回退。已私有封装，勿重复领取原范围；候选未公开。详[统一复验](../batches/house-art-2-packaging-20261227-1806.md)。
