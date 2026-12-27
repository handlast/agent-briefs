# 2026-12-27 15:20：街景稳定、非周期布局与真实候选树位漂移

产品 main 仍 c24d267347167d932f0bc8b84139ff7ddfd53852。ART-GRAMMAR-1 独立候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。三条新一手来源 #216–218，**先修实证出现的活动范围漂移，不为修一棵树重写布局系统。** 可为今后林地和混合设施提供算法选择，但当前森林、曲街等并无真实生产入口。

## 来源
- #216 Robert Bridson (2007), Fast Poisson Disk Sampling in Arbitrary Dimensions, SIGGRAPH Sketches, DOI 10.1145/1278780.1278807. [作者原稿](https://www.cs.ubc.ca/~rbridson/docs/bridson-siggraph07-poissondisk.pdf#page=1)。给定最小间距 r 和有限尝试 k，使用邻域网格（步长不大于 r/√n）和活动样点生成散点。在固定 k 的论证条件下为 O(N)；不是城市真实帧率。迁移：将来非规则灌木/碎石/花草可在授权地块内设间距，不必排列成网格；当前有明确街道锚点的树不替换。
- #217 Li-Yi Wei (2010), Multi-Class Blue Noise Sampling, ACM TOG 29(4), DOI 10.1145/1778765.1778816. [作者说明](https://www.liyiwei.org/papers/noise-sig10/)、[§5 作者原稿对象放置](https://www.liyiwei.org/papers/noise-sig10/paper_short.pdf#page=6)、[HKU 记录](https://hub.hku.hk/handle/10722/141787)。多类采样分别考虑类内与合并分布，图区分硬间距和精确数量的软约束。迁移：树、休息设施、灯、花坛等共享有限空间，独立每类通过不等于联合可用；实际避让边界来自现有合法场景，不照搬论文数值。软约束不作硬排斥证明。
- #218 Per Christensen, Andrew Kensler, Charlie Kilpatrick (2018), Progressive Multi-Jittered Sample Sequences, Computer Graphics Forum 37(4):21–33, DOI 10.1111/cgf.13472. [Pixar 全文](https://research.pixar.com/docs/2018.Others.CKK.pdf#page=1)。主要针对2D渲染积分的渐进序列，任何前缀保留已有样点并保持分布性质；可用于思考固定全集的逐步加载，不能推导任意任意变化的地块或场景都保持索引不变。原街道已有固定锚点，无需引入该算法。

## 15:20 根在真实独立候选的补充复验
同 seed 的 count10→30 出现 **i=15（第16棵）**树移动，由 [34,0.16,6.85] 移到 [35.953844,0.16,6.85] 至 [36.399688,0.16,6.85]，11 seed 的位移 1.954–2.400 m。seed11 34→36.19939048599918，2.1993904859991815 m。每次真实 `buildStreetscape` 直接返回；支持 16 棵树，11 seed 最小树中心平面距离 13.7m（不是树冠或人行道通行安全距离）。

源码原因在当前候选 `crossTreeX(district,x,z)` 读取裁剪后的 `district.lots`。根作**验证假设而非正式修复**：`a=planDistrict(seed,10,'terrace'); b=planDistrict(seed,30,'terrace'); buildStreetscape({...a,lots:b.lots},seed)`。11/11 seed 与真实 count30 的**整个街景输出 JSON**相同，树、树冠、位置同样全部相同；未改生产，逆向恢复原基线。注意混用 lot 数与 count 的对象只是因果复现，不允许在正式接口冒充有效输入。

## 对 Helium 的已有 VW-643 精确工作合同
1. 先将完整布局生成与活动数量展示分为两个有真实版本/seed 同源的定义，使用现有 planDistrict 的完整计划输出或明确只读内部等价数据，不能靠复制伪造地块、自报身份或修改布局更新 count 的实际语义来假过。合法 count10/30、1/20/30，固定 seed 的真实街道配置、树/树池/树冠共享锚点且输出精确一致。默认 stock 不动。实际布局编辑（若今后可用）应该显式产出新版本，不将其与显示 count 混为一谈。
2. 对真实 11 seed、count A1=10→B=30→独立 A2=10 和打乱可见顺序测试；未知 preset/错 seed/非整数 count 及原树池-树冠偏移反例。实际输出重新生成而非拼装历史截图或改 hash；真测范围不作碰撞或通行安全保证。不能简单把所有树/道路恢复成 stock 而丢实际艺术位置。
3. 森林/街景设施进一步扩张时，在已有能消费的合法区域可按 #216 的硬间距或 #217 的混合设施间距试验；相同种子前缀固定、先生成计划后选活动集。不改现有规则批次，不生成虚构地形/建筑、不开新抽象采样工具；先验证已有接口再讨论。实际支持的 AABB、占地形状、每类间距单位和未放入原因要明确。成熟度仍 PARTIAL，需所有者提供真实候选补丁，正反三例和独立联合测试。
