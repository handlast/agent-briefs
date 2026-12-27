# 北京14:20｜三篇视觉审美实证研究 + 原生成器90楼和街景真实取证

阶段：以上一次用户授权的 [ART-GRAMMAR-1 与 Helium 641–644](art-direction-prerequisites-20261227-1407.md) 为主；此组资料支持高质量可复用生成规则，不以固定美学分数约束玩家，不另写验证工具，也不重复编号。真实产品main c24d267347167d932f0bc8b84139ff7ddfd53852。

## 三个新论文（面向实际审美）
**#210 Reid Ewing、Susan Handy (2009), Measuring the Unmeasurable: Urban Design Qualities Related to Walkability.** Journal of Urban Design 14(1):65–84，DOI [10.1080/13574800802451155](https://doi.org/10.1080/13574800802451155)，[ETH教学机构全文](https://www.ia.arch.ethz.ch/wp-content/uploads/2011/10/HS11L2_Ewing_Handy-2009.pdf)。专家对48个美国商业街视频评价，研究把街道记忆点、空间围合、行人尺度、界面可看性与丰富程度分成可观测维度。表中涉及建筑轮廓、窗、街道家具与长视线等；并非漂亮程度的万能公式，而且是美国商业街、不是东京游戏玩家。应用：与642/643真实参数打通，先做场景同机位的描述性可见指标，而非模型硬阈值，更不能把建筑复杂度当单一质量分数。
**#211 Dilara Beder、Matthew Pelowski、Çağrı Imamoğlu (2024), Influence of Complexity and Gestalt Principles on Aesthetic Preferences for Building Façades: An Eye Tracking Study.** J. Eye Mov. Res. 17(2), DOI [10.16910/jemr.17.2.4](https://doi.org/10.16910/jemr.17.2.4)，[正文](https://www.mdpi.com/1995-8692/17/2/10)。79人评价24张黑白二维立面，研究中高复杂度评分较低；邻近组织相对相似性组织评分较高。只是二维受控立面，不能外推为游戏里细节越少越好。应用：让Astra在相同总构件量时试比较“均匀满铺”与“局部成组、留白、首层和冠部有区别”的两个通用构造规则，正面和斜角都看；允许角色和材料细节丰富，但视觉层级须明确，不强制所有玩家建筑符合规则。
**#212 Xulin Huang、Chenping Han、Mingkang Ma (2022), Visual preferences for outdoor space along commercial pedestrian streets under the influence of plant characteristics.** PLoS ONE 17(3):e0264482，DOI [10.1371/journal.pone.0264482](https://doi.org/10.1371/journal.pone.0264482)，[开放全文](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0264482)。中国岭南6城，210照片挑25张，空间类型（有无骑楼、招牌、座椅）会改变偏好的绿植高度、密度、层次和布置；不是单一植被密度越多越美。不能把具体统计阈值硬搬到东京或森林游戏。应用：同街路条件下，给Astra“立面底层活动空间与阶梯化绿植/景观”可组合规则，由Helium实现不同配置变化，而非重复装饰。

## 根实际描述性取证（Node24/真正原生成器，不是图像评分）
本次对当前main实际 planDistrict(seed,30) 三种11/17/23，共90个真实 lot，逐栋真实 generateBuilding(lot,seed)，按原型汇总，以下h为spec.totalH而非含塔冠的实际AABB，glass是role=glass 或 storefront的构件数量而非真实玻璃面积/透明度，sign是sign构件数量；recess为米制规格字段而非全立面真实深度。
| 类型 | 数量 | 高度m | 层数 | 宽m | 深m | 玻璃/店面件数 | sign件数 | 构件数 |
| --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| department | 9 | 19.766–32.905 | 5–8 | 11.188–21.717 | 8.218–16.346 | 30–92 | 5–13 | 195–578 |
| curtain_wall | 13 | 35.402–62.095 | 9–16 | 9.966–14.996 | 11.217–16.508 | 75–186 | 1–4 | 374–1081 |
| office | 25 | 22.526–49.103 | 6–13 | 6.721–21.441 | 8.169–15.94 | 37–121 | 1–6 | 196–743 |
| shopfront | 17 | 10.339–17.607 | 3–5 | 7.048–12.509 | 12.153–14.152 | 20–47 | 3–9 | 134–302 |
| mansion | 26 | 18.88–32.327 | 6–10 | 7.4–21.696 | 8.195–13.934 | 43–121 | 0 | 255–891 |

真 buildStreetscape 对seed 11/17/23,count10/30 六次：静态街道137件且对(part.id,poly,z,origin,yaw)哈希前缀均dc82c38e34cc；16棵树/64冠叶簇/20路灯/4信号/32柱的数量均一致，树的位置数组哈希a186c8f05119全同；树的旋转和缩放布置哈希79c5b039fc47、689783544f06、2b7577648edf随seed不同，车辆及售卖机数量有变化。故目前切“街区种子”不意味着随机道路或树位！这是一条真实数据局限，不是美学判决。也解释为何单栋seed能变化，但整体构图同质。当前643/631需保留此结论，引导后续可复用构图条件的优先级。
 
## 给Astra的研究边界
先按原安排独立给2–3个方向，后看此资料与之前影格规则和根真正重放的材质候选；让建筑正视、街道行人视角和鸟瞰各自好看而非只做远景。用有意义的建筑语义组织少量重复构件、颜色/灯光层次、真首层与周边空间；所设计的可控字段必须能在现有生成层消费，未知放在明确的提案里。若引擎缺道路/绿化布局接口，明确小范围可实现的变化，不拿固定景观拼贴假称新街区种子。不复制具体真实建筑/游戏资产，不将研究百分比/样本偏好变成强制美型规则；玩家自由建造优先。三源累计212、637登记，直接补642–644和既有ART-GRAMMAR-1，不造重复新号。见同轮[九项验收](art-prep-nine-review-20261227-1420.md)。
