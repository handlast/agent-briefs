# VW-624｜街区根种子与楼体种子明确分域

状态：PARTIAL（北京13:10根独验，原正例有限）

当前district.mjs:144派生lot.seed，但render.mjs:55/capture:153仍传根seed；真实nw_01仅变lot.seed完全不变。仅独立调用层支持legacy-root（默认不变）与显式per-lot mode；稳定结构化根/lot key或用户明确指定的楼体seed，与589局部随机函数区分，不重新实现PRNG。独立真实seed11/17及count2/30，默认七缓冲逐字节不变；拒负、NaN、重复/未知lot、模式冲突。明示算法版本与同名楼体不同源，不能让hash代替身份。

## 真实基线
根实测Node24.24真实main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，Three r180真实bake：planDistrict(11,2)的nw_01 lot.seed=1378272168；count2与30前2地块完全相同；根11和17的30地块ID集合/顺序相同。保持同一地块和实际根入参11：原387件/4644三角/position sha前缀72c2a4664aa3，只改lot.seed仍逐字节相同；显式第二入参17则578件/6936三角/fc43c99b106f，显式传lot.seed则391件/4692三角/1d39951cb922。实际render:55及capture:153传入根 seed，说明lot.seed存在但未被真实生产链消费。generateBuilding实际返回id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不含seed。这是明确接口缺口，不能直接改默认语义。旧619/612按原号继续修真实版本；589局部随机分域已有限通过，不重写。

## 来源
#198 Arnaud Emilien, Adrien Bernhardt, Adrien Peytavie, Marie-Paule Cani, Eric Galin (2012), *Procedural Generation of Villages on Arbitrary Terrains*, The Visual Computer 28:809–818, DOI [10.1007/s00371-012-0699-7](https://doi.org/10.1007/s00371-012-0699-7)，[作者全文](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)。分离聚落位置/道路、地块、建筑生成；针对欧洲小聚落，地形和道路关联不直接代表其他风格。
#199 Esri [CityEngine 2025.1 CGA styles](https://doc.arcgis.com/en/cityengine/2025.1/help/help-rules-styles.htm)，官方实现参考：风格是一组规则属性，可继承且可保留用户修改；不迁移CGA或引入依赖。
#200 Shang-chia Chiou, Ramesh Krishnamurti (1995), *The Grammar of Taiwanese Traditional Vernacular Dwellings*, Environment and Planning B 22:689–720，DOI [10.1068/b220689](https://doi.org/10.1068/b220689)，[作者机构全文](https://www.andrew.cmu.edu/course/48-747/subFrames/readings/Chiou%26Krishnamurti.taiwaneseGrammar.pdf)。借鉴用真实类型、场地、空间组合与历史语境推导形态规则；不能外推其南方传统民居规则为傣、佤、拉祜等其他民族形态。旧#185 NumPy 2.0 [分域种子](https://numpy.org/doc/2.0/reference/random/parallel.html) 已读，更新页不重复编号。

## 共同约束与交付
精确产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏静态/建造工具，真实Three r180/data/geometry/R3/VW425优先复用；不改生产入口、权威实战、现实工程/武器、不推产品main、不建远端branch/PR、不自派代理或外联。可逆独立patch、精确tree/SHA256/bytes、命令、真实输入输出、至少3个独立适用反例及历史失败复跑、实际联合尽可能；按[自测合同](../HELIUM-SELF-CHECK.md)。UI/原生GPU/实战未验一律WAIT。未取得真实候选/依赖不模拟；不重复已有589/174/179/619/612等，不拿样板代工具。P1仅已获授权者按状态和依赖无重复领取；P2人工。回件须所有者确认。


## 2026-12-27 13:10 独立复验
PARTIAL：真实per-lot→单楼override相邻楼6已算缓冲不动，legacy→override未选ne_01也换种；同lot改宽pos变但identityKey相同，缺真实triangle_member，传入lots需当前真实源绑定。625保留WAIT。。详[六项复验](../batches/seed-style-review-20261227-1310.md)，实际GPU/UI/实战WAIT，产品main不改。

## 2026-12-27 13:20 资料补充（非新任务）
依[三份一手规范与定向返工合同](../batches/research-20261227-1320-style-version-contract.md)，按本任务对应条目修改，保留13:10实测反例及真实依赖；如无候选或真源标WAIT，不新建独立工具。状态维持原判。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 18:40｜第一版真实试玩及用户反馈
[街角工坊真入口和用户反馈](../batches/creative-browser-1-real-playable-20261228-1839.md)。已通过的有限展示/编辑链保留，用户明确要求 Tiny Glade 式直接操作而非工程数字表单，原生Sol独立UI增量在途。原编号未完范围仍REVISE/WAIT；第一人称、花枝鼠与存档待独立合格修订。不重复领取及改产品main。
