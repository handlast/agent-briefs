# 16:20｜住宅生成语法的可复用性与变化边界

所有者 16:15 明确希望由 Helium 直接用现有生成工具再造住宅验收，而非由高级模型逐栋设计。已给所有者可复制指令：seed 11/17/23 的真实 house 变体，用现有生成链，交互 HTML（旋转/缩放/昼夜，以及实际渲染），不手工搭建、不改生成器。真实公共独立候选 [review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit60b086bf24ee2de539083231789032951184d3bb / tree9c7ac29492ce8518ccd5242b0c2521561c07c578。产品main c24d267未动。

## 三篇新一手研究 #222–224
- #222 George Stiny & William J. Mitchell (1978), The Palladian Grammar, Environment and Planning B 5(1):5–18, DOI 10.1068/b050005, [出版方](https://journals.sagepub.com/doi/10.1068/b050005)、[机构课程原文](https://users.metu.edu.tr/baykan/arch586/Readings/Layout/Stiny-Mitchell.pdf#page=1)。利用参数化形状规则生成一类建筑平面，以规则描述其共同语言而非逐栋保存模板。这里借其共享比例/分区与可生成变化的思想，不引入古典别墅样式或房型平面。
- #223 Ulrich Flemming (1987), More Than the Sum of Parts: The Grammar of Queen Anne Houses, Environment and Planning B 14(3):323–350, DOI 10.1068/b140323，[出版方](https://journals.sagepub.com/doi/10.1068/b140323)、[CMU课程作者原稿结论](https://www.andrew.cmu.edu/user/ramesh/teaching/course/48-747/subFrames/readings/Flemming-1987-EPB14_323-350.MoreThanTheSumOfParts-theGrammarOfQueenAnneHouses.pdf#page=27)。分别建立平面与三维立面构成规则，用相互关系解释整体表现；强调对不应生成的形状也需控制。启发：屋顶、入口、墙体、窗的组合不是四个独立随机资产；验证多个真实种子，不凭某一栋漂亮就说语法已成熟。不复制 Queen Anne 样式或实际建筑。
- #224 José P. Duarte (2005), A discursive grammar for customizing mass housing: the case of Siza's houses at Malagueira, Automation in Construction 14(2):265–275, DOI 10.1016/j.autcon.2004.07.013，[期刊](https://www.sciencedirect.com/science/article/abs/pii/S0926580504000810)、[同一方法的作者 MIT 2001 博士论文记录](https://dspace.mit.edu/entities/publication/0a3d3098-028d-4b8b-a280-b80c19b1a345)。形状规则、描述规则与启发式引导分开，用户需求先于可生成方案。迁移：种子生成可设审美默认，玩家自由建造先由用户意图控制，规则只帮助生成或一键整理，不静默强制修改；现有实心内核与不可通行的玻璃均不算完整室内。

## 根真实低层住宅数据（Node24/Three r180）
在精确公开候选运行 planDistrict(seed,30,'terrace')→generateBuilding→bakeSector，只选择 spec.variant==='house'，不修改真实源。表中 w×d 为 spec，实际高为 AABB 高差（含屋顶），不是生产碰撞尺寸；hash 为实际 position 缓冲 SHA256 首12位（独立样本镜像不保证视觉独立）。

|seed/lot|层数|w×d 米|实际AABB高 m|构件|三角|位置hash|
|---|---:|---|---:|---:|---:|---|
|11 nw_06|2|9.071×10.869|8.072|75|896|503ec3aff2cb|
|11 ne_06|2|9.965×11.025|8.221|75|896|50027b21578c|
|11 sw_05|3|7.791×13.841|11.059|178|2132|29e8a7c3696f|
|17 sw_05|3|7.400×13.803|10.993|178|2132|2f4aaaecb0d5|
|17 sw_06|3|9.488×11.617|11.341|106|1268|bcfbbe5f519c|
|17 se_06|2|11.538×13.232|8.483|94|1124|e6b6396dc5e9|
|23 nw_06|3|9.716×10.790|11.379|106|1268|d34463d393b1|
|23 ne_06|2|9.972×10.998|8.222|75|896|a74d0f86e8b0|

三个seed实际共8栋，4栋2层/4栋3层；每栋屋面均真实生成 gable(三角棱柱)、westSlope/eastSlope（四点部件），坡升值=正面宽/6（坡度约1:3），所以现阶段有两三层/体量/开间变化但屋顶类别尚无变化，不是完整通用住宅风格包。八栋角色分布还含 storefront，不应当做独立住宅实况入口/实战可进证明。建议实测包含 11/nw_06、17/sw_05、23/nw_06 或 ne_06，按需把同一 lot 跨seed和不同 lot分别比较；禁止用渲染构图的差异代替真实生成器变化。

## 既有 VW-642 的本次主人验证要求（非新增编号）
1. Helium 用精确已公开分支生成三种子住宅视图：只调用真实生成器；如果只选择住宅，不用 count1 替代整体计划的真实 lot，使用计划30栋中的真实 house。
2. 用公开候选已有材质、光和几何，不手工修、外部模型或任意硬编码；交用户可打开的交互 HTML，并按实际浏览器状况提供真图或 WAIT_INPUT。比较同机位近远昼夜、轮廓、屋顶、首层和节奏。未实现的家具、内庭、林地、自由建造均不补假视觉。
3. 如果多个 seed 都很像，区分“尺寸/颜色变”与“建筑语法的真正新体量”。后续风格变体可考虑同一规则库中的不同冠形和开间关系，但不为本次展示擅自改已有生成器；等用户看图再定高价值优先事项。保留默认 stock 和实际建筑ID，不把住宅显示候选当生产接入；不合main。
