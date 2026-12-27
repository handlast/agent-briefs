# 2026-12-28 00:50 北京｜三篇架构论文、B组真实反例与共同接口优先级

产品基线 c24d267347167d932f0bc8b84139ff7ddfd53852（main 不动）。34 项已有回件，本轮不增加编号、不重复领取、不启动第二高级模型。B组 561–568 原件联合树 3dda417c464a1b3ae5609c9478a14c23d901bc01，8/8 原测试运行通过，仍需实际消费者验收。

## 新研究（#273–275）
- #273 David L. Parnas, 1972, On the Criteria To Be Used in Decomposing Systems into Modules, Communications of the ACM 15(12):1053–1058. [原文转录（大学）](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html)，[作者机构记录](https://experts.mcmaster.ca/scholarly-works/2169027)。把易变内部决定隐藏在稳定边界内，而非按处理步骤机械拆模块。对本仓的应用：生成/烘焙内部的 tier 局部索引布局只由一个薄查询层理解；修改色、选择、撤销不各自猜。
- #274 Bertrand Meyer, 1992, Applying Design by Contract, IEEE Computer 25(10):40–51. [作者论文（KTH存档）](https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf#page=3)（前置、后置、类不变量），[第5页](https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf#page=5)。对本仓的应用：合法调用的前置条件明确，包括实际源身份、修订、资源存活；失败不改源、成功只触及声明成员、还原色精确；不让每个消费者重复实现一套假验证。
- #275 Barbara Liskov & Jeannette M. Wing, 1994, A Behavioral Notion of Subtyping, ACM TOPLAS 16(6):1811–1841. [作者原文](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf#page=10)，[论文记录](https://www.cs.cmu.edu/~svc/papers/view-publications-lw94.html)。方法与历史性质共同决定可替代性；不是 JS 对象字段长得像就可互换。对本仓的应用：换生成、读取资源的实现，必须保留历史上已承诺的实际访问/释放行为与不变量。三个参考均非本仓性能证据，不引入语言迁移、宏观重写或新验证器。

## 独立实际结果
Node24.24、仓库实际 Three r180，以 planDistrict(seed,1)→generateBuilding→bakeSector 的 nw_01，seed 11/17/23。三个真实 detail frameT0 都通过原测试却在额外复验失败：
| 原任务 | 真实额外发现（3/3） | 下一步 |
|---|---|---|
| 563 | detail 范围取当前全局 index，实际 r.start/end 是 tier-local，返回另一构件起始顶点 | REVISE：与原 bakeSector.lists[tier]、memberAt 真实身份一致，禁止重复索引解释 |
| 564 | 对 detail frameT0 设色返回 ok，写错 24 个顶点，目标 24 顶点实际变化 0 | REVISE：消费563同一查询，保留同色零上传 |
| 567 | 对真实首件设置后清除局部覆盖，aCol 与原缓冲逐元素不一致 | REVISE：复用真实 urbanAlbedoFor/buildingKey，按原基色恢复精确，不能仅返回 getter 正确 |
| 565 | 真实 geometry 被借阅后替换，最后 releaseReader，dispose 事件仍 0 | REVISE：持有者退出后按真实资源身份释放一次；同一资源多读者不提前释放，与582共同 |
| 568 | 真实共享底模 normal 改动 0.25 后 verifyBaseIntact 仍 true | REVISE：借用所有权与共享基础完整性扩至实际所有属性/index；不把颜色字典当真实实例消费 |
原561/562/566通过的局部结果保留，不直接称联合可用；不重复修早已完成的颜色幂等、终态拒写。浏览器截图、原生GPU、实际游戏未验。

## 可执行积累（不新造编号）
1. 563→564/567：使用一个真实成员范围查询，分别验证 macro/detail 与独立 LOD 组合、相同成员的当前版本，改变合法色仅影响对应24顶点及真实该色值。
2. 564/567/561/562：统一颜色来源、编辑冲突和回退序列；对实际两楼及多构件比较原生成的真实全部缓冲与联合使用结果。
3. 565/568/582：共享资源只允许明确拥有者管释放，读者句柄独立，零借方后一次实际 dispose；三个真实属性缓冲篡改族及实例 A/B 实际颜色消费必须准确。避免再做相互不兼容的资源登记表。
4. 现正在跑 VW605 高度/标签共同接口。后续 ENGINE-CONTRACT-1 以真实调用路径和至少两个真实消费者作薄接口，不在当前包并行另起或编造任务关闭；先当前候选独验归档，其余逐依赖接续。返工测试数量下限维持先前合同，关键不变量/历史实证、真实消费者、故障恢复优先。用户休息期间记到现有任务，不催发信。

本轮累计 275 个研究来源、652 个登记任务（编号不变）。上述五项为新增真实反例，不把旧 README 出现过的 PARTIAL 当已通过。不涉及生产核心、物理、现实工程或武器。
