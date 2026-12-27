# 2026-12-27 14:50｜美术语法后续验证：色彩关系、街区变化与生活细节

产品基线 `c24d267347167d932f0bc8b84139ff7ddfd53852`，三篇此前未登记的一手研究，编号 213–215。仅为设计证据和 Helium 后续 A/B 比较约束，**不是美术评分公式**。14:42 已启动 ART-GRAMMAR-1，等可核实候选才执行对应场景采集；Opus 只做审美，工程和测试不占用它。复用 VW-641–643，不另造工具、不另派重复编号。

## 三篇
- **#213 Schloss & Palmer (2011), Aesthetic response to color combinations: preference, harmony, and similarity**, Attention, Perception, & Psychophysics 73:551–571. [期刊全文](https://link.springer.com/article/10.3758/s13414-010-0027-0)，DOI 10.3758/s13414-010-0027-0。48 名参与者评价 32 色组成的 992 个前景/背景配对，整体偏好、和谐与对前景单色的偏好不是同一变量。相近色相的组合整体更协调，明度差等关系也影响偏好。迁移假设：冻结主材与骨架色调，独立选择少量招牌/入口点缀；不要把高色相对比强加所有表面。二维色块不是城市游戏，不能据此认定特定色系一定更好。
- **#214 Lindal & Hartig (2013), Architectural variation, building height, and the restorative quality of urban residential streetscapes**, Journal of Environmental Psychology 33:26–36. DOI 10.1016/j.jenvp.2012.09.003，[作者全文](https://ams3.digitaloceanspaces.com/envalys-homepage/publications/articles/lindal_2013.pdf#page=1)。263 名参与者评价 145 个计算机生成住宅街景，对屋顶轮廓、饰面装饰、楼层数作系统变化；在所选刺激中总体建筑变化与预计恢复性正相关、楼高负相关。迁移假设：住宅街允许少量冠部/高度变化并保持可识别节奏；此结论是对住宅场景的心理判断，不意味着都市办公楼应变矮或把熵最大化。
- **#215 Salazar Miranda, Fan, Duarte & Ratti (2021), Desirable streets: Using deviations in pedestrian trajectories to measure the value of the built environment**, Computers, Environment and Urban Systems 86:101563. DOI 10.1016/j.compenvurbsys.2020.101563，[MIT 作者全文](https://senseable.mit.edu/papers/pdf/20210130_Salazar-etal_DesirableStreets_CEUS.pdf#page=2)。研究 28,363 个波士顿街道段，以实际步行路线偏离最短路径作倾向指标；绿地、街道家具、步道等与倾向相关，立面相对协调/围合也有关。研究设计为观察性，不是东京实测、不是游戏内偏好实验。和 #214 的不同观察并不矛盾：单栋细节变化与整条街的协调是不同尺度。

## 当前真实代码取证（源码计算，非画面）
- `web/tw-buildings/city/palette.mjs` blob 57e7f1b6201a138795c04d344ab9ca950e5b674d，118–152 行：office/curtain_wall/mansion/shopfront 各 3 套，department 2 套，共 **14 套**原始色板，另 6 个街头招牌色。105–114 行：不同语义 role 的饱和度、key pull 与增益不同；sign 的 pull=0，而墙材通常非零。因而直接给同一建筑换墙色不意味着招牌同步协调。
- `web/tw-buildings/finish/palette.mjs` blob 223a86398f24cde7964c10bef7667a9164da1176：实际十六进制色转 linear 采用每通道 `(c/255)^2.2`。我按该公式和源码 lum 权重 (0.2126,0.7152,0.0722) 对 14 套原始 hex 计算（未应用实际 key/role/光照/tone map；数值不是像素亮度）：

| 原型 | 套数 | wall Y范围 | glass Y范围 | sign Y范围 |
|---|---:|---:|---:|---:|
| office | 3 | .448–.614 | .051–.066 | .433–.542 |
| curtain_wall | 3 | .028–.031 | .068–.078 | .507–.631 |
| mansion | 3 | .504–.637 | .063–.065 | .544–.667 |
| shopfront | 3 | .530–.585 | .066–.069 | .297–.514 |
| department | 2 | .571–.635 | .064–.066 | .337–.475 |

6/14 固有标牌色 Y 大于墙色，11/14 玻璃色 Y 低于墙色；幕墙三套是明显不同的暗底亮点关系。不能指定全局“招牌必须比墙暗”或一律将所有 glass/metal 变黑，也不能用此表证明夜间招牌面积、光照或美术质量已经改善。
- `grammar.mjs` blob a8f231227b1c4b67efc72ab22436382ed85f3807，65–72 每 lot 由 seed/id/archetype 独立选该类 palette；181–185 以原 palette.sign 加两个随机街头点缀色，461/599/620/676/733 行由真构件消费。73–220 给真实分类型楼层、开间、退深、冠部等参数；楼层数/净高和真实可通行洞口是不同问题。
- `streetscape.mjs` blob d45c6615390a07bffcd01ed2f79fed45273c8385，固定路和行人道、灯、树、售货机等来自真实模型。上一轮已验证 137 静态件、16 棵树的位置跨 3 seed/两个 count 不变；不能把种子变化报告成街道空间变化。

## 同编号后续 Helium 工作（输入门禁：Astra 真实候选可用）
1. **VW-641**：在同一地块、同机位、同昼夜参数下比较旧/新真实渲染。分开主材、结构层、玻璃、招牌的像素面积/可见明暗层次（有实际标签才做分区）与人工视觉选择；不能把色板数值当实际渲染。仅材料变化时验证权威几何及身份相同；几何变化时要求真实源证据。旧图或合成颜色卡不能当真屏幕图。
2. **VW-642**：沿用 3 seed×5 类真实代表，另在同街区查看相邻楼体，比较真实楼层/屋顶轮廓、开间节奏、入口层和重复构件。对同色不同构件、同构件不同角色、未知楼型作反例；在已有真实 geometry 上验证不丢原必要构件。展示变化而不是要求所有楼随机或高度一致；住宅与办公分别判断，禁止机械地优化熵或硬编码一栋。
3. **VW-643**：只从真实候选城市取街道/路边树/家具/灯/楼体界面；对同 seed A/B/A 实际取景记录近人眼和街区远景。区分可调色/道具、固定地点及新可调几何；不能因换种子树规模/朝向变化谎称道路或位置变化。若实际候选没有某设施、出入口、林地，不造假；用 WAIT_INPUT 标出，不额外开地形或路网项目。

三组是实际视觉验收后续，而不是新的工具优化。未有 Astra 真实候选和回退前不重复派执行，不改产品 main。若需要 Opus 最终审美审查，仅给少量匿名同机位真图及简短视觉问题；所有数据溯源、资源和测试由工程模型承担。
