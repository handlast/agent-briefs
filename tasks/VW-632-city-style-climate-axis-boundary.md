# VW-632｜气候与光影独立于文化造型的实际能力表

状态：PREP_REVIEWED（有限离线，16:40）

当前city/day/dusk/night和twFinish真实入口有证，雨/风/雾/雪未证则仅PROPOSAL_ONLY。以同真实建筑seed、style不变，检查现有实际昼夜切换的材质和光源字段，几何/构件ID保持；未知气候不能静默替换都市风格或假称有真实天气。用原有VW150/160/609和现有render接口，不增加shader、天气模拟或新演示场景。报告哪些已经能独立调、哪些需要后续输入，P2人工。

## 真实基线
根实测Node24.24真实main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，Three r180真实bake：planDistrict(11,2)的nw_01 lot.seed=1378272168；count2与30前2地块完全相同；根11和17的30地块ID集合/顺序相同。保持同一地块和实际根入参11：原387件/4644三角/position sha前缀72c2a4664aa3，只改lot.seed仍逐字节相同；显式第二入参17则578件/6936三角/fc43c99b106f，显式传lot.seed则391件/4692三角/1d39951cb922。实际render:55及capture:153传入根 seed，说明lot.seed存在但未被真实生产链消费。generateBuilding实际返回id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不含seed。这是明确接口缺口，不能直接改默认语义。旧619/612按原号继续修真实版本；589局部随机分域已有限通过，不重写。

## 来源
#198 Arnaud Emilien, Adrien Bernhardt, Adrien Peytavie, Marie-Paule Cani, Eric Galin (2012), *Procedural Generation of Villages on Arbitrary Terrains*, The Visual Computer 28:809–818, DOI [10.1007/s00371-012-0699-7](https://doi.org/10.1007/s00371-012-0699-7)，[作者全文](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)。分离聚落位置/道路、地块、建筑生成；针对欧洲小聚落，地形和道路关联不直接代表其他风格。
#199 Esri [CityEngine 2025.1 CGA styles](https://doc.arcgis.com/en/cityengine/2025.1/help/help-rules-styles.htm)，官方实现参考：风格是一组规则属性，可继承且可保留用户修改；不迁移CGA或引入依赖。
#200 Shang-chia Chiou, Ramesh Krishnamurti (1995), *The Grammar of Taiwanese Traditional Vernacular Dwellings*, Environment and Planning B 22:689–720，DOI [10.1068/b220689](https://doi.org/10.1068/b220689)，[作者机构全文](https://www.andrew.cmu.edu/course/48-747/subFrames/readings/Chiou%26Krishnamurti.taiwaneseGrammar.pdf)。借鉴用真实类型、场地、空间组合与历史语境推导形态规则；不能外推其南方传统民居规则为傣、佤、拉祜等其他民族形态。旧#185 NumPy 2.0 [分域种子](https://numpy.org/doc/2.0/reference/random/parallel.html) 已读，更新页不重复编号。

## 共同约束与交付
精确产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏静态/建造工具，真实Three r180/data/geometry/R3/VW425优先复用；不改生产入口、权威实战、现实工程/武器、不推产品main、不建远端branch/PR、不自派代理或外联。可逆独立patch、精确tree/SHA256/bytes、命令、真实输入输出、至少3个独立适用反例及历史失败复跑、实际联合尽可能；按[自测合同](../HELIUM-SELF-CHECK.md)。UI/原生GPU/实战未验一律WAIT。未取得真实候选/依赖不模拟；不重复已有589/174/179/619/612等，不拿样板代工具。P1仅已获授权者按状态和依赖无重复领取；P2人工。回件须所有者确认。


## 2026-12-27 13:10 独立复验
REVISE：真实天气PROPOSAL_ONLY可保；audit复制同一geomSig仍报正，styleId='nonexistent'仍通过。根真实city.setPreset四次几何SHA同而uExposure不同，候选应真实切换读回并绑定有效style，不重造预设。。详[六项复验](../batches/seed-style-review-20261227-1310.md)，实际GPU/UI/实战WAIT，产品main不改。

## 2026-12-27 13:20 资料补充（非新任务）
依[三份一手规范与定向返工合同](../batches/research-20261227-1320-style-version-contract.md)，按本任务对应条目修改，保留13:10实测反例及真实依赖；如无候选或真源标WAIT，不新建独立工具。状态维持原判。


## 2026-12-27 13:50 根独验
VW-632 R2 REVISE：各步骤独立重新生成/烘焙已有进步，不再复制签名；但fake@1.0.0只需注入knownStyleRefs Set含自己仍allGeomIdentical/allStyleIdentical=true。仅读CITY_PRESETS字段、不调用实际city.setPreset、不绑定真实626；几何验证只position/normal/index，缺其他真实缓冲。沿用13:10实际createCity次序读回曝光与纹理及完整7缓冲，用真实可验风格源，未实现天气诚实PROPOSAL_ONLY。不能把风格标签/公式代实际消费。。实际633/634/635联合有界正例24三角、3→5m、A/B/A相同；详[五项复验](../batches/manual-style-five-review-20261227-1350.md)。不冒充生产/实际UI，待真实依赖后联合，不新编号。


## 2026-12-27 14:20 根独验
VW-632：R3另复制了整份StylePackRegistry到vw632StyleRef，实际传626的registry被拒；七项第七仍paletteColors不是triangle_member，仍仅读CITY_PRESETS并非实际city.setPreset；共同数据源不允许复制同类注册器，复用真实626 + 实际createCity readback，天气继续诚实WAIT。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 16:00 R3/R4 根独验
复用真626、实际 city.setPreset 成功，uExposure day1.02/dusk1.04/night1.08，preset真实；但实际createCity没有消费resolvedStyle，base vs compact 两风格首block七buffer完全相同；allStyleIdentical只比较回填的ref，且现在只验证第一个block的17652三角。真昼夜 readback可保，不能宣称真实风格独立切换/整城七缓冲或天气已实现。 见[五项返修独验](../batches/manual-style-r3-r4-review-20261227-1600.md)。原始补丁与真实回执已私存，不推产品main。

## 2026-12-27 16:40 联合返修根独验
PREP_REVIEWED（有限离线能力表）真实city.setPreset及4块54852三角七缓冲检查，通过并明确UNCONSUMED_BY_STOCK_CREATE_CITY；天气不支持。以后实接风格是独立既有任务，不能将此能力表冒充风格切换。 详[六项真复验](../batches/manual-style-eye-six-rework-20261227-1640.md)。不推产品main，不新编号。

## 12:44 所有者派发画面表现学习批（复用原号）
现有真实day/dusk预设上试验太阳、天空/地面填充、空气透视和曝光，不新天气系统，不重做有限能力表。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 12:50 三份一手材料与原公式实数对照
[研究补证](../batches/research-20261228-1250-lighting-reflection-tone-coherence.md)；继续12:44同一视觉批，不新增工作包或重写已验模块。实际渲染前不得宣称视觉质感通过，数学转写非GPU像素。

## 13:20–26 三封回执根独验
新候选零曝光和缺向量可过，现有createCity选择warm_oblique_dusk落night。原旧PREP_REVIEWED保留，新视觉接入待修。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 14:07 LOOKDEV-1 独立归档
两可选真实昼光预设、旧三档像素不变及A/B/A实际通过，保留原有限PREP_REVIEWED，不宣称风格/天气全接入。 [已验归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/LOOKDEV-1)，[根验收报告](../batches/lookdev-1-packaging-20261228-1407.md)。只虚构静态显示，保留原编号，不重复派发已验范围，不改产品main。

## 2026-12-28 15:06 根独验新回执
13/13原数值修复；实际旧createCity.setPreset('warm_oblique_dusk')仍曝光1.08而候选1.02，未消费；LOOKDEV-1已验真实路径保留，不重复封。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。