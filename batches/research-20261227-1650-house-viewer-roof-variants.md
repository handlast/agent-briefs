# 16:50｜真实住宅HTML复验与屋顶变化三源研究

## 第225–227来源（与#38/144及#222–224去重）
1. Therese Biedl, Martin Held, Stefan Huber, Dominik Kaaser, Peter Palfrader (2015), *Weighted Straight Skeletons In the Plane*, Computational Geometry 48(2):120–133, DOI [10.1016/j.comgeo.2014.08.006](https://doi.org/10.1016/j.comgeo.2014.08.006)，[作者机构](https://pure.fh-salzburg.ac.at/en/publications/weighted-straight-skeletons-in-the-plane/)；[同行评议同文重印摘要](https://www.sciencedirect.com/science/article/pii/S092577211500005X)不另计。加权情况并非所有输入都保持平面无环；先限定已证凸形、有效参数与退化处理，勿泛化至任意凹形。
2. Martin Held, Peter Palfrader (2017), *Straight skeletons with additive and multiplicative weights and their application to the algorithmic generation of roofs and terrains*, Computer-Aided Design 92:33–41, DOI [10.1016/j.cad.2017.07.003](https://doi.org/10.1016/j.cad.2017.07.003)，[期刊](https://www.sciencedirect.com/science/article/pii/S0010448517301240)。§1.2/2/3: 边内缩速度、启动时刻能独立控制坡面斜率和起始高度；取通用参数思想，暂不重写完整算法。仅现有显示几何。
3. Telmo Adão, Luís Pádua, Pedro Marques, Joaquim João Sousa, Emanuel Peres, Luís Magalhães (2019), *Procedural Modeling of Buildings Composed of Arbitrarily-Shaped Floor-Plans: Background, Progress, Contributions and Challenges of a Methodology Oriented to Cultural Heritage*, Computers 8(2):38, DOI [10.3390/computers8020038](https://doi.org/10.3390/computers8020038)，[全文](https://www.mdpi.com/2073-431x/8/2/38)，§3、4.6 区分配置语义与生成几何，并允许相邻部件声明共享覆盖。借鉴可选合并及先确定建筑/入口语义，不复制美术样式，不宣称真实历史建筑或论文性能适用于本引擎。

## 原始住宅报告与独验
- 公开候选 `review/art-grammar-1` commit `60b086bf24ee2de539083231789032951184d3bb` / tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，根本地同树，产品main仍 `c24d267347167d932f0bc8b84139ff7ddfd53852`。
- HTML原附件925996B、SHA256 `f1ec47f17f807a00d5bb2f2d9229f6e9236f3e8fc5d2c92d4a5e0b789cd0d336`，报告8800B SHA256 `fe649fb2e71a298c81fb9f1060f442cbed7dae5b57b5414e639f868af71477da`。原件仅私交所有者。脚本语法通过；外部资源引用0，13/13实际模块正文按ESM转封装的确定变化核对一致、Three r180 core/module和OrbitControls正文一致（core/module直接导出映射亦一致）。
- 独立Node24 VM执行原HTML嵌入模块，不执行界面，另走真实候选模块；每个实际house完整生成记录JSON一致，position/normal/aCol/aUv/aSem/index六缓冲逐字节相同，逐 `memberAt` 三角来源字符串全相同。8栋887构件、10612三角，种子11=3栋、17=3栋、23=2栋。展台将楼体平移/按面向转正、另加一块中性地面、重建展台AO/光场；非原街区同机位像素，不计入8栋几何。原生GPU/真实浏览器图 WAIT；发送方Chromium超时，根环境没有有效Chromium二进制，不能声称像素或手机实测通过。
- 8栋同 `gable/westSlope/eastSlope` 三件，坡高 `w/6`、横跨半宽、局部坡度1:3即约18.4°、局部屋脊轴Z（世界frontYaw实际0、π/2、π等）。每栋住宅首层仍有2–6个storefront role，8/8有doorTransom/doorStile、canopy/wood/lamp；角地 sw_05 两主立面两个灯、其它一主立面一个灯。8/8主立面上部每层首开间5根固定木格；配色与楼层完全耦合（4栋2层墙0xd6c6b7，4栋3层墙0xebd9b8，3个其它paletteColors相同）。不是手工拼楼；自由建造/室内通行未证。

## 工程分工
- 新VW-649 P1/READY：已支持双坡构件的坡高和脊向真正消费。先固定同一真实house两组合法参数改真实屋顶几何且非屋顶不变，再考虑已封ROOF-EDIT-1（473/474/477）四坡；缺真实原件/坡面棱柱表示则WAIT，不重写算法。
- 新VW-650 P1/READY：房屋/商业共用立面语义接口，区分主要住宅入口、次立面、普通窗与店面，实际消费通用入口构件布局。缺真可通行开口只报告显示态，不画门冒充开口，复用已有工具。
- 645补住宅墙/楼层独立调性，642真数据与HTML绑定但像素PARTIAL；478/479/480补实际屋面类型域、跨轴编辑与覆盖边界，不重派旧算法。其它645–648等待回件。
- 新任务两项P1，总643=17/114/291/221，227来源。398已有待封装候选=73/243/82不变（新任务未回）。不推产品main或公开附件，真实输入与至少3独立负例、精确回退。
