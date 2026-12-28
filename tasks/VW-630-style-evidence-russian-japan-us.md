# VW-630｜俄罗斯族、日本街头和美国街头的类型与地域参考

状态：PARTIAL（北京13:10根独验，原正例有限）

资料而非固定国家模板：俄罗斯族与俄罗斯城市建筑区别，日本与美国街头限定可查时期/地域/商业或住宅实例；各类至少两个可靠独立来源，提取空间节奏、窗墙、屋顶/退台、材料、地块与街道组织的明确来源。日本都市旧131/Opus参考优先复用，不重做现有东京型式；新数据缺失标WAIT。不复制素材、不做样板，最终同626数据合同。

## 真实基线
根实测Node24.24真实main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，Three r180真实bake：planDistrict(11,2)的nw_01 lot.seed=1378272168；count2与30前2地块完全相同；根11和17的30地块ID集合/顺序相同。保持同一地块和实际根入参11：原387件/4644三角/position sha前缀72c2a4664aa3，只改lot.seed仍逐字节相同；显式第二入参17则578件/6936三角/fc43c99b106f，显式传lot.seed则391件/4692三角/1d39951cb922。实际render:55及capture:153传入根 seed，说明lot.seed存在但未被真实生产链消费。generateBuilding实际返回id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不含seed。这是明确接口缺口，不能直接改默认语义。旧619/612按原号继续修真实版本；589局部随机分域已有限通过，不重写。

## 来源
#198 Arnaud Emilien, Adrien Bernhardt, Adrien Peytavie, Marie-Paule Cani, Eric Galin (2012), *Procedural Generation of Villages on Arbitrary Terrains*, The Visual Computer 28:809–818, DOI [10.1007/s00371-012-0699-7](https://doi.org/10.1007/s00371-012-0699-7)，[作者全文](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)。分离聚落位置/道路、地块、建筑生成；针对欧洲小聚落，地形和道路关联不直接代表其他风格。
#199 Esri [CityEngine 2025.1 CGA styles](https://doc.arcgis.com/en/cityengine/2025.1/help/help-rules-styles.htm)，官方实现参考：风格是一组规则属性，可继承且可保留用户修改；不迁移CGA或引入依赖。
#200 Shang-chia Chiou, Ramesh Krishnamurti (1995), *The Grammar of Taiwanese Traditional Vernacular Dwellings*, Environment and Planning B 22:689–720，DOI [10.1068/b220689](https://doi.org/10.1068/b220689)，[作者机构全文](https://www.andrew.cmu.edu/course/48-747/subFrames/readings/Chiou%26Krishnamurti.taiwaneseGrammar.pdf)。借鉴用真实类型、场地、空间组合与历史语境推导形态规则；不能外推其南方传统民居规则为傣、佤、拉祜等其他民族形态。旧#185 NumPy 2.0 [分域种子](https://numpy.org/doc/2.0/reference/random/parallel.html) 已读，更新页不重复编号。

## 共同约束与交付
精确产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏静态/建造工具，真实Three r180/data/geometry/R3/VW425优先复用；不改生产入口、权威实战、现实工程/武器、不推产品main、不建远端branch/PR、不自派代理或外联。可逆独立patch、精确tree/SHA256/bytes、命令、真实输入输出、至少3个独立适用反例及历史失败复跑、实际联合尽可能；按[自测合同](../HELIUM-SELF-CHECK.md)。UI/原生GPU/实战未验一律WAIT。未取得真实候选/依赖不模拟；不重复已有589/174/179/619/612等，不拿样板代工具。P1仅已获授权者按状态和依赖无重复领取；P2人工。回件须所有者确认。


## 2026-12-27 13:10 独立复验
PARTIAL：俄罗斯国家乡村/都市与中国俄罗斯族区别，京都5.4m标准实际属于计划城镇类型，不是统一京都宽。实际NPS个案可保，不能外推美国。sources:[{},{}]仍valid；核独立可信来源和具体案例范围，文化包仅提案。。详[六项复验](../batches/seed-style-review-20261227-1310.md)，实际GPU/UI/实战WAIT，产品main不改。

## 10:45 所有者收敛：本批只做日本（增量研究首轮可领，既有PARTIAL不变）
日本京都町家、白川乡等案例共至少6项独立原始机构资料，城市/乡村至少各2；核木构、瓦/茅草、开口、街巷/院落；拒将京都特定尺度外推日本全部住宅，修空sources假通过。俄罗斯/美国现阶段只留历史资料，不再扩调研。P2本次所有者明确派发，已领取不重复。
## 共用交付合同
仅虚构游戏普通建筑、静态显示/自由搭建研究。参考[10:41首轮一手资料与12材料族](../batches/research-20261228-1041-vernacular-material-composition.md)，按实际引用增量，区分已观察事实/推断/设计提案/未核实。每个案例包含地点、时期、用途、来源链接、页码/图号或网页段落、权限、材料、形态、角色、组合邻接、尺寸来源与可复用点；未知数值不得编造。仅自写可机读JSON/CSV和简短报告，引用原链接，不复制受限图纸、照片、整套建筑模型。已有编号、历史证据优先复用；不重建引擎/验收器，不提前做建筑样板，不改生产main/真实其他玩法，不推远端、不自派外部联络。无真实能力或资料标WAIT_INPUT。数据层最少5个有效正例及8个有区分力反例（重复来源、空来源、错地点、无实测却填尺寸、类型编码进seed、未知材料冒充支持、把一文化标签等同所有民居、手动组合被风格拒绝）；不以人工声明冒充真实测试。没有代码不报告git am或运行时PASS；只提交真实数据、验证命令/证据与明确范围，若交补丁按HELIUM-SELF-CHECK原合同和SHA/逆向检查。

## 2026-12-28 11:03 独立复核：PARTIAL
6条，其中京都实际资料可保（官方租赁项目单屋74.56m²核对，原用途是推断不是确定）；JP-04为设计指南非独立实测个案，JP-05/06同一遗产村群，不能直接当两个独立田野个案；补乡村有明确地点的独立案例。俄美继续留档不做。 [核查报告](../batches/helium-vernacular-seed-intake-20261228-1103.md)
