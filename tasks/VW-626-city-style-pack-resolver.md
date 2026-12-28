# VW-626｜可版本化的建筑风格预设和继承解析

状态：PREP_REVIEWED（有限离线，16:40）

复用VW159/160中性字段及179软偏好；独立可调用型式注册/解析器接受styleId/version/baseStyle、明确支持字段和真实规则来源、有效尺寸范围、材料role及用户明确覆盖值，未知/未实现字段标PROPOSAL_ONLY；两测试风格仅中性示例，不先造文化造型。不同seed不改变选择的styleId，默认无样式覆盖实际现有生成不变。拒继承环/未知父/冲突硬域/非法材质，不把默认美观变成强制设计。与174全局约束不同，仅style namespace和可验证覆盖优先次序。

## 真实基线
根实测Node24.24真实main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，Three r180真实bake：planDistrict(11,2)的nw_01 lot.seed=1378272168；count2与30前2地块完全相同；根11和17的30地块ID集合/顺序相同。保持同一地块和实际根入参11：原387件/4644三角/position sha前缀72c2a4664aa3，只改lot.seed仍逐字节相同；显式第二入参17则578件/6936三角/fc43c99b106f，显式传lot.seed则391件/4692三角/1d39951cb922。实际render:55及capture:153传入根 seed，说明lot.seed存在但未被真实生产链消费。generateBuilding实际返回id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不含seed。这是明确接口缺口，不能直接改默认语义。旧619/612按原号继续修真实版本；589局部随机分域已有限通过，不重写。

## 来源
#198 Arnaud Emilien, Adrien Bernhardt, Adrien Peytavie, Marie-Paule Cani, Eric Galin (2012), *Procedural Generation of Villages on Arbitrary Terrains*, The Visual Computer 28:809–818, DOI [10.1007/s00371-012-0699-7](https://doi.org/10.1007/s00371-012-0699-7)，[作者全文](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)。分离聚落位置/道路、地块、建筑生成；针对欧洲小聚落，地形和道路关联不直接代表其他风格。
#199 Esri [CityEngine 2025.1 CGA styles](https://doc.arcgis.com/en/cityengine/2025.1/help/help-rules-styles.htm)，官方实现参考：风格是一组规则属性，可继承且可保留用户修改；不迁移CGA或引入依赖。
#200 Shang-chia Chiou, Ramesh Krishnamurti (1995), *The Grammar of Taiwanese Traditional Vernacular Dwellings*, Environment and Planning B 22:689–720，DOI [10.1068/b220689](https://doi.org/10.1068/b220689)，[作者机构全文](https://www.andrew.cmu.edu/course/48-747/subFrames/readings/Chiou%26Krishnamurti.taiwaneseGrammar.pdf)。借鉴用真实类型、场地、空间组合与历史语境推导形态规则；不能外推其南方传统民居规则为傣、佤、拉祜等其他民族形态。旧#185 NumPy 2.0 [分域种子](https://numpy.org/doc/2.0/reference/random/parallel.html) 已读，更新页不重复编号。

## 共同约束与交付
精确产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏静态/建造工具，真实Three r180/data/geometry/R3/VW425优先复用；不改生产入口、权威实战、现实工程/武器、不推产品main、不建远端branch/PR、不自派代理或外联。可逆独立patch、精确tree/SHA256/bytes、命令、真实输入输出、至少3个独立适用反例及历史失败复跑、实际联合尽可能；按[自测合同](../HELIUM-SELF-CHECK.md)。UI/原生GPU/实战未验一律WAIT。未取得真实候选/依赖不模拟；不重复已有589/174/179/619/612等，不拿样板代工具。P1仅已获授权者按状态和依赖无重复领取；P2人工。回件须所有者确认。


## 2026-12-27 13:10 独立复验
REVISE：activeFields错误接受floorRange[-1,900]、baseLitProb NaN、wallRole未知；注册同styleId新version静默改变现存子继承。修数组/有限/角色及版本锁定；不否定继承内核。。详[六项复验](../batches/seed-style-review-20261227-1310.md)，实际GPU/UI/实战WAIT，产品main不改。

## 2026-12-27 13:20 资料补充（非新任务）
依[三份一手规范与定向返工合同](../batches/research-20261227-1320-style-version-contract.md)，按本任务对应条目修改，保留13:10实测反例及真实依赖；如无候选或真源标WAIT，不新建独立工具。状态维持原判。


## 2026-12-27 13:50 根独验
VW-626 R2 REVISE：原版本注册和父引用锁定、非法NaN字段等原测试过；公开getChain返回内部对象，直接改父fields.baseLitProb 0.45→0.99使现有子风格跟变；floorRange接受[2.25,5.75]，不是整数楼层。真正隔离注册内容、返回深冻结/副本与最终继承域有效性。版本约束不等于实际风格生成，628仍WAIT。。实际633/634/635联合有界正例24三角、3→5m、A/B/A相同；详[五项复验](../batches/manual-style-five-review-20261227-1350.md)。不冒充生产/实际UI，待真实依赖后联合，不新编号。


## 2026-12-27 14:20 根独验
VW-626：getChain修改父字段实际拒、整数楼层修；R3缩减R2的11支持字段为5且删除materialRoles/hardDomains/PROPOSAL_ONLY/default passthrough。实际resolve(null)抛错，neutral_compact userOverrides floorRange=[30,40]通过越过原父/子限制2..8；保留R2功能只修根因，真实未消费字段忠实标提案。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 16:00 R3/R4 根独验
已恢复11字段、null默认、旧用户override[30,40]拒越[2,8]，但父fields.floorRange=[4,10]、子仅hardDomains.floorRange=[2,3]无覆盖仍返回field[4,10]/domain[2,3]。处理子域收紧后对最终有效字段做验证；拒或明确有规则的覆盖，不静默重签。 见[五项返修独验](../batches/manual-style-r3-r4-review-20261227-1600.md)。原始补丁与真实回执已私存，不推产品main。

## 2026-12-27 16:40 联合返修根独验
PREP_REVIEWED（有限离线）真实11字段、null默认、旧子硬域冲突与非法覆盖均拒；明确合法覆盖[2,3]通过、返回冻结。仅预设解析，不宣称实际生成器消费。 详[六项真复验](../batches/manual-style-eye-six-rework-20261227-1640.md)。不推产品main，不新编号。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。
