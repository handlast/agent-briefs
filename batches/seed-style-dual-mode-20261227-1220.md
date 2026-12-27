# 北京12:20｜单栋/街区种子与可扩展风格包

#198 Arnaud Emilien, Adrien Bernhardt, Adrien Peytavie, Marie-Paule Cani, Eric Galin (2012), *Procedural Generation of Villages on Arbitrary Terrains*, The Visual Computer 28:809–818, DOI [10.1007/s00371-012-0699-7](https://doi.org/10.1007/s00371-012-0699-7)，[作者全文](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)。分离聚落位置/道路、地块、建筑生成；针对欧洲小聚落，地形和道路关联不直接代表其他风格。
#199 Esri [CityEngine 2025.1 CGA styles](https://doc.arcgis.com/en/cityengine/2025.1/help/help-rules-styles.htm)，官方实现参考：风格是一组规则属性，可继承且可保留用户修改；不迁移CGA或引入依赖。
#200 Shang-chia Chiou, Ramesh Krishnamurti (1995), *The Grammar of Taiwanese Traditional Vernacular Dwellings*, Environment and Planning B 22:689–720，DOI [10.1068/b220689](https://doi.org/10.1068/b220689)，[作者机构全文](https://www.andrew.cmu.edu/course/48-747/subFrames/readings/Chiou%26Krishnamurti.taiwaneseGrammar.pdf)。借鉴用真实类型、场地、空间组合与历史语境推导形态规则；不能外推其南方传统民居规则为傣、佤、拉祜等其他民族形态。旧#185 NumPy 2.0 [分域种子](https://numpy.org/doc/2.0/reference/random/parallel.html) 已读，更新页不重复编号。

根实测Node24.24真实main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，Three r180真实bake：planDistrict(11,2)的nw_01 lot.seed=1378272168；count2与30前2地块完全相同；根11和17的30地块ID集合/顺序相同。保持同一地块和实际根入参11：原387件/4644三角/position sha前缀72c2a4664aa3，只改lot.seed仍逐字节相同；显式第二入参17则578件/6936三角/fc43c99b106f，显式传lot.seed则391件/4692三角/1d39951cb922。实际render:55及capture:153传入根 seed，说明lot.seed存在但未被真实生产链消费。generateBuilding实际返回id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不含seed。这是明确接口缺口，不能直接改默认语义。旧619/612按原号继续修真实版本；589局部随机分域已有限通过，不重写。

主人目标：A 程序种子生成单栋/整街，独立地域与视觉风格；B 玩家自由拖动/放置材质、尺寸以及开门窗。共享编译器/构件源/材质角色/版本身份，先把工具做好，不把美观规则设为硬性限制，不为每个文化重写引擎。文化资料仅作来源校核，风雨/森林/沙漠和气候与民族建筑语法分开。两篇学术论文与一份官方文档；旧NumPy不重计。 

| 编号 | 优先级 | 状态 | 任务 |
|---|---|---|---|
| VW-624 | P1 | READY | [街区根种子与楼体种子明确分域](../tasks/VW-624-city-seed-scope-routing.md) |
| VW-625 | P1 | WAIT_INPUT | [街区内独立重生成一栋楼而不扰邻楼](../tasks/VW-625-city-single-building-seed-override.md) |
| VW-626 | P1 | READY | [可版本化的建筑风格预设和继承解析](../tasks/VW-626-city-style-pack-resolver.md) |
| VW-627 | P1 | READY | [风格字段真实消费矩阵与退回边界](../tasks/VW-627-city-style-actual-capability-consumer.md) |
| VW-628 | P1 | WAIT_INPUT | [同一建筑风格预设驱动真实构件参数](../tasks/VW-628-city-style-to-geometry-parameter-bridge.md) |
| VW-629 | P2 | READY | [傣族、佤族、拉祜族建筑语法的资料合同](../tasks/VW-629-style-evidence-dai-wa-lahu.md) |
| VW-630 | P2 | READY | [俄罗斯族、日本街头和美国街头的类型与地域参考](../tasks/VW-630-style-evidence-russian-japan-us.md) |
| VW-631 | P2 | WAIT_INPUT | [街区种子与地形语境的分层接入](../tasks/VW-631-district-layout-style-context-bridge.md) |
| VW-632 | P2 | READY | [气候与光影独立于文化造型的实际能力表](../tasks/VW-632-city-style-climate-axis-boundary.md) |

九项新编号，5 P1（3 READY、2 WAIT），4 P2（3人工READY、1 WAIT）。625个登记唯一编号，P0=17/P1=98/P2=289/P3=221。先624/626/627准备真实可调用端口，不自动启动高模；旧6项R2、9项回件仍按原号复核，不重新派。主线未改。
