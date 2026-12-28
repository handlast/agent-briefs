# VW-673｜单一、种子化的可组合地形高程源
状态：REVISE；优先级 P1。只准备公共静态地形源，Helium可先核实际旧模块，不阻塞双Demo，不另开高级模型。
实际需求：用户希望街区间有自然起伏，不是所有道路相互垂直。基于真实city当前平地局限和旧631/465/223/226；设计版本化世界地形记录、独立terrainProfile、共享全局坐标的高度查询，至少现有平面和有起伏丘陵两个配置，同seed确定性恢复，边界共享采样，材料/风格/房屋种子独立。复用既有地表/向量接口及可合装模块；如真实底座不可消费，只做最小候选和准确接口缺口，不另建整套引擎/道路或生产地图。不按国家绑定地形，不实施现实路工或承重。实际读现有city/地面源，使用共享高度函数供地面预览静态简单夹具复验，不升真实游戏能力。
验收：3seed两地形、相邻区边界采样一致、非零高差、旧平地参数一致、同一输入A/B/A，非法坐标/非有限高程、错误源、错单位、边界重复、seed跨域污染等至少5正8反，不伪造GPU/实战。精确基线/正反patch tree及SHA，仅授权执行者无重复领取，缺消费者WAIT，不推生产。 [三源及现状](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
两份候选原14+20/20，真实不同seed丘陵有变化；B独立相邻chunk边界同seed同坐标精确一致可保。A提供Gaussian特征，B提供flat/hills/valley周期函数；同seed11同(0,0) A=0.7924749124、B=-2.114，接口units/schema/profile冲突，不能并存为事实。A flat伪source baseY NaN直接返回NaN，seam对同一函数两次调用是自比；B seed11与4294967307样本逐项相同（|0 32位截断），与长seed目标不一致。先复用一套版本化源接口，独立两侧分区样本、完整seed保留、不冒充非平地显示；在真实消费者前只可用受限采样内核/研究备选。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：REVISE
16/16原测；旧seed11/4294967307的(0,0)高程现2.324686423/7.447329769，NaN拒。源码仍readUInt32BE(0)→mulberry32，实际seed37868/45357具有逐字节相同features和(0,0)=8.796825819；跨world11/17 flat seam返回ok，伪hills features=[]返回0；0011被规范为11且不支持用户文字种子。不要另写第三套工具，先一份权威配方、完整seed规范接口及真实共享消费者，使用独立chunk记录，不凭两个JS对象判来源。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 2026-12-28 12:18 独验：REVISE
新64位实际比旧好：11/4294967307及旧碰撞37868/45357四seed在(0,0)都不同。不同baseY0和5却同sourceId，两个flat跨world、同一对象、伪造NaN单点均被seam判ok；输入配方文字种子不兼容660。需要统一真实source/配方版本，包括高度参数和区块身份，不再造第三种高度。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
与660共一个源，baseY/边界/版本完整，区块独立取证，不再写第三种算法。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
A真实两源伪y999等值仍接缝通过；B已证同sourceId可改高程，不重复领第三套。真实重采/唯一源，Astra在途。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 13:30 GROUND-STREET-1 有限PARTIAL（已入仓）
原真实直段接入共享地表并通过13测试、独立文字seed17点/484三角；[根验收](../batches/ground-street-1-packaging-20261228-1330.md)。不重复领取已验切片；完整世界风格/街区路网/路边地块和UI、GPU待验，原优先级不变。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。
