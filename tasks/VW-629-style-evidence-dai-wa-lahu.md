# VW-629｜傣族、佤族、拉祜族建筑语法的资料合同

状态：PARTIAL（北京13:10根独验，原正例有限）

只做三类分别有出处的文化参考记录：具体地域/时代/建筑类型、来源页码或图号、平面/体量/立面/材料/与地形关系；每类至少两个独立可信机构/原始研究或如实WAIT。区分实测和推断，给统一字段及差异、不套同一民族符号。没有真实尺度不编造数值，不下载/复制受保护资产，不做样板。不自动领取P2；输出style pack可消费字段与不支持项，待626/627再工程化。

## 真实基线
根实测Node24.24真实main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，Three r180真实bake：planDistrict(11,2)的nw_01 lot.seed=1378272168；count2与30前2地块完全相同；根11和17的30地块ID集合/顺序相同。保持同一地块和实际根入参11：原387件/4644三角/position sha前缀72c2a4664aa3，只改lot.seed仍逐字节相同；显式第二入参17则578件/6936三角/fc43c99b106f，显式传lot.seed则391件/4692三角/1d39951cb922。实际render:55及capture:153传入根 seed，说明lot.seed存在但未被真实生产链消费。generateBuilding实际返回id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不含seed。这是明确接口缺口，不能直接改默认语义。旧619/612按原号继续修真实版本；589局部随机分域已有限通过，不重写。

## 来源
#198 Arnaud Emilien, Adrien Bernhardt, Adrien Peytavie, Marie-Paule Cani, Eric Galin (2012), *Procedural Generation of Villages on Arbitrary Terrains*, The Visual Computer 28:809–818, DOI [10.1007/s00371-012-0699-7](https://doi.org/10.1007/s00371-012-0699-7)，[作者全文](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)。分离聚落位置/道路、地块、建筑生成；针对欧洲小聚落，地形和道路关联不直接代表其他风格。
#199 Esri [CityEngine 2025.1 CGA styles](https://doc.arcgis.com/en/cityengine/2025.1/help/help-rules-styles.htm)，官方实现参考：风格是一组规则属性，可继承且可保留用户修改；不迁移CGA或引入依赖。
#200 Shang-chia Chiou, Ramesh Krishnamurti (1995), *The Grammar of Taiwanese Traditional Vernacular Dwellings*, Environment and Planning B 22:689–720，DOI [10.1068/b220689](https://doi.org/10.1068/b220689)，[作者机构全文](https://www.andrew.cmu.edu/course/48-747/subFrames/readings/Chiou%26Krishnamurti.taiwaneseGrammar.pdf)。借鉴用真实类型、场地、空间组合与历史语境推导形态规则；不能外推其南方传统民居规则为傣、佤、拉祜等其他民族形态。旧#185 NumPy 2.0 [分域种子](https://numpy.org/doc/2.0/reference/random/parallel.html) 已读，更新页不重复编号。

## 共同约束与交付
精确产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏静态/建造工具，真实Three r180/data/geometry/R3/VW425优先复用；不改生产入口、权威实战、现实工程/武器、不推产品main、不建远端branch/PR、不自派代理或外联。可逆独立patch、精确tree/SHA256/bytes、命令、真实输入输出、至少3个独立适用反例及历史失败复跑、实际联合尽可能；按[自测合同](../HELIUM-SELF-CHECK.md)。UI/原生GPU/实战未验一律WAIT。未取得真实候选/依赖不模拟；不重复已有589/174/179/619/612等，不拿样板代工具。P1仅已获授权者按状态和依赖无重复领取；P2人工。回件须所有者确认。


## 2026-12-27 13:10 独立复验
PARTIAL：傣族ELITH是文献综述，非现场实测；翁丁个案有来源但不可普遍化；2025佤族研究假数据不是独立实证；拉祜WAIT。虚构source IDs+NaN测量仍valid；证据字段应明确出处/页码/证据等级。保留实际可核定性，不下发硬尺寸。。详[六项复验](../batches/seed-style-review-20261227-1310.md)，实际GPU/UI/实战WAIT，产品main不改。

## 10:45 所有者定向补充：云南民族村寨（增量研究首轮可领，既有PARTIAL不变）
按10:41真实德宏田野、沧源采访、拉祜地方调查，补每类至少2个独立原始案例，总至少6；必须标当地不同材料/平面/屋顶/居住空间，不统一套一座民族模型；重测历史伪source ID及NaN测量反例，仅修证据记录层，不重写旧验收或其他原件。P2本次所有者明确派发，若已有人接手只增量。
## 共用交付合同
仅虚构游戏普通建筑、静态显示/自由搭建研究。参考[10:41首轮一手资料与12材料族](../batches/research-20261228-1041-vernacular-material-composition.md)，按实际引用增量，区分已观察事实/推断/设计提案/未核实。每个案例包含地点、时期、用途、来源链接、页码/图号或网页段落、权限、材料、形态、角色、组合邻接、尺寸来源与可复用点；未知数值不得编造。仅自写可机读JSON/CSV和简短报告，引用原链接，不复制受限图纸、照片、整套建筑模型。已有编号、历史证据优先复用；不重建引擎/验收器，不提前做建筑样板，不改生产main/真实其他玩法，不推远端、不自派外部联络。无真实能力或资料标WAIT_INPUT。数据层最少5个有效正例及8个有区分力反例（重复来源、空来源、错地点、无实测却填尺寸、类型编码进seed、未知材料冒充支持、把一文化标签等同所有民居、手动组合被风格拒绝）；不以人工声明冒充真实测试。没有代码不报告git am或运行时PASS；只提交真实数据、验证命令/证据与明确范围，若交补丁按HELIUM-SELF-CHECK原合同和SHA/逆向检查。

## 2026-12-28 11:03 独立复核：PARTIAL
6条中5标observed_fact、1 unverified；YN-LAHU-02与YN-WA-02相同URL且原文仅列举拉祜族（提交方已标WAIT），不算第2独立田野。YN-DAI-02链接为ResearchGate需原出版核实。保留可核地区变体，补拉祜第2份独立官方/原始案例，不复制旧验收。 [核查报告](../batches/helium-vernacular-seed-intake-20261228-1103.md)
