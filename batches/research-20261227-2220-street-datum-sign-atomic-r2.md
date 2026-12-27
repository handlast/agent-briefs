# 22:20–22:25 街段比例、真实立面坐标与四项 R2 独验

## 三份一手参考，#258–260（均为官方技术/设计资料，不冒称论文）
- #258 英国政府，[National Model Design Code, Part 2 §B.2.ii–iii](https://www.gov.uk/government/publications/national-model-design-code/national-model-design-code-part-2-guidance-notes-html-accessible-version)，2021。建筑线、退距／连续度与街道类型相关；檐口/女儿墙高、屋顶高、总体高是不同尺度，不能拿整楼最高点替代屋身基准。不照搬英国真实规范或数值，仅迁移虚构种子模式的分类与度量。
- #259 Wakefield Council，[District Design Code B3.2.4 Building line](https://districtdesigncode.wakefield.gov.uk/part-b-codes-and-guidance/b3-welcoming-places/b32-blocks-and-typologies/b324-building-line/)。主要街面连续与有意留白、视觉焦点并存。迁移为自动街段的主角选择、非主角色预算、街段身份；不是世界中所有楼只选一个主角，更不施加玩家搭建硬约束。
- #260 Esri CityEngine，[2026.1 alignScopeToGeometry](https://doc.arcgis.com/en/cityengine/latest/cga/cga-align-scope-to-geometry.htm)。由实际面、边和法向定义局部坐标，重定坐标系时世界几何不移动。迁移为真面/街向/宿主局部框架计算；不能靠 ID 字符串推断世界朝向。非移植引擎，不添依赖。

## 实际原件与可复验边界
真实基线 ART-GRAMMAR-1 commit 60b086bf24ee2de539083231789032951184d3bb / tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。R1 两原测试2/2；独验三个seed 11/23/31各30栋：84非独栋住宅在 baseDatumM 7.2 的计划与真正生成的首层高度、女儿墙顶都不吻合（最大3.2m/3.38m），空计划零覆盖仍true；每次预算1将招牌只保留signBox；重复楼产生两个hero。
22:22 R2收到4 patch+1报告，49307B，五原件sha256逐字节匹配。分别基线新增两个research文件，实际顺序应用 tree 16a34282e7450006f6bf90a015c08d4e92a3653a → fc90b8a001d751f36e96184118bfd03731ee3ee2 → 54879cd2ea04b06cb48d6d543152a9a74df34f95 → efa47652454d3b42c044e0464c3146fa28c1008e，逆向实际恢复原tree。原四单测文件4/4 Node24、repo vendored Three r180。R2独验6真楼×两种角色：645正常重复cool、切warm/stock恢复6/6，648重复night、night→dusk/day恢复6/6，647三seed重复楼3/3拒。
仍有实质问题：
- 645：从真实六楼取得合法tone结果后替换其携带的toneBase.partColors某真实构件为黑色，stock恢复6/6采用伪内容。不可把调用方给的可伪来源等同权威。正常幂等是进步。
- 646：实际R2内部真实生成后调用的几何变换函数，独立只读诊断导出同一函数，对三seed 90真实源楼逐件比较原始poly的Y范围与实际变换后范围；原厚度>1e-5 m、变后Y范围<1e-9 m的构件474，分布84栋；例 nw_01/roof/capF, capB, capL。函数把屋顶基准以上坐标钳制到同一Y，压扁细件；仅哈希变化/包围盒变化不足。诊断导出未修改原候选/生产文件。未测真实GPU。返回的公开决策仅有摘要，未提供可直接调用的完整对齐后真楼结果。
- 647：三seed真楼预算1仍单独保留signBox，移除signFace（禁重叠检查的诊断路径只隔离预算行为，不代表通过完整验证）。主体身份拒重进步，须真实招牌原子组、正面/侧面一致及稳定焦点。 
- 648：六楼传 width1280 height720, source='fake', pixels=[0]，都被记为 PROVIDED（**非PASS**，但不是真实证据）。不应接受尺寸不匹配或没有实际捕获绑定的伪mask；同时原生GPU/真实屏幕仍 WAIT_INPUT。正常显示状态幂等已改善。

## 原四号 P1 REVISE，不新建重复编号，12 个精确验收切片
645(a)保留通过的三种切换真实回归；(b)可信不可任意替换的来源记录，绑定真实楼/版本/当前视图；(c)合法现有玩家显式选色与来源切换不被旧缓存覆盖，全部非目标数据保持。
646(a)以实际baseY/屋身/女儿墙/屋顶附属分开度量，使用既有生成器真实参数；(b)474原反例须为零，保留非零厚度、有效拓扑、稳定身份，真实生成楼及六缓冲可消费而非只报告hash；(c)全街段固定配置/种子，1/10/30真实共同楼比较，空/错街段/缺项/配置漂移明确拒绝，stock不变；缺真实高度端口标WAIT_INPUT，禁止压顶变换冒充。
647(a)每街段真实唯一宿主和世界街面，重复、跨段/缺上下文及并列焦点明确裁决；(b)真实招牌组合以完整组预算，1保留完整箱面/挂件或完整移除，不拿ID片段当完整证据；(c)实际同面/同宿主局部框架核开口及遮挡且不盖真实窗，明确未经实际屏幕验证。
648(a)保留正常幂等与真实原发光恢复；(b)真实捕获尺寸、数据长度、来源/相机/帧/楼/语义绑定与可追溯像素证据，伪造/空/长度错拒，未取到真实截图保持 WAIT_INPUT；(c)不把公式、发光代理量当实际亮度/住房分组证据，真实显示入口与角色映射可用才验。
分支不改产品main，不能进入生产或冒充实际屏幕。自由玩家搭建仅使用合法几何与明确操作，不强行遵守自动生成审美规则。当前 Astra 真拖动 613 单独执行，四项只交 Helium 返工，不再开启高模。
