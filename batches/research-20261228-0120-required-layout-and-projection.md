# 2026-12-28 01:20 北京｜真实布局约束与装饰投影

产品 main c24d267 未变。E组六原件联合树 a52c3dfa1a7163814270286746a5d35be5eabc16、6/6 原测试保留；不等于实际共同可用。只积累已有编号，不重复派。

## 新研究 #276–278
- #276 Alan Borning, Bjorn Freeman-Benson, Molly Wilson (1992), Constraint Hierarchies, Lisp and Symbolic Computation 5(3):223–270，[作者机构摘要及稿件](https://constraints.cs.washington.edu/theory/hierarchies-92.html)。硬必需和分级偏好不同；原PDF打开但文字编码失真，未独立核全文算法。应用要先判联合硬条件可行，再排序可放弃偏好。
- #277 CGAL 5.5.1 [linear_least_squares_fitting_3 官方文档](https://doc.cgal.org/5.5.1/Principal_component_analysis/group__PkgPrincipalComponentAnalysisDLLSF3.html)。最小平方距离拟合和协方差特征分解。自由拟合不等固定条件可行性。三个非共线固定点定义平面后才投影自由点，不引入依赖。
- #278 SolveSpace [官方参考](https://solvespace.com/ref.pl) Failure to Solve、Reference Dimensions、Lock Point Where Dragged。区别不一致、冗余、迭代失败和只读参考尺寸；玩家锁定和明确编辑模式要分开。技术文档非论文；不移植CAD。

## 实际独立复验
Node24.24、实际 planDistrict(seed,1)→generateBuilding，nw_01 seed11/17/23。实际真实源参数及四边轮廓的控制编辑，非屏幕。

| VW | 真实 3/3 新发现 | 后续 |
|---|---|---|
| 576 | 宽14.7434/15.5482/14.9960，两边距各为总宽60%，仍ok，剩余宽 -2.9486/-3.1096/-2.9992m | REVISE，联合硬约束W-L-R=n*b，n正整数、b>0、边距非负；不可行硬条件拒绝，软偏好可放弃。 |
| 577 | 缺右边距仍创建会话；propose左边距+.1而cancelPending仍保留变化 | REVISE，完整参数，提案、提交、取消明确分开，复用已验自由建造事务/EDITOR-GESTURE-1；原锁定历史冲突修复保留。 |
| 578 | 实际四点中固定前三非共线点，第四自由点z+.2m，可向锁点的真实平面投影，却3/3拒 FIXED_POINTS_NON_COPLANAR，0.099988–0.099990m | REVISE，先判固定点本身可行性，再拟合自由点；全锁非共面拒绝旧修复保留。 |
| 579 | 三真实轮廓编辑成同一高度三个不同点，矩形模式仍ok、height0 | REVISE，拒零面积候选而非仅点数一致，已有合法模式保留。 |
| 581 | 三实际四点各平移4e-7m，tol=1e-7，4违反却maxResidual=0 | REVISE，状态正确但舍入呈现矛盾；保留原始精度、区分位移和形状关系的残差，不将浮点输出格式作为判据。 |

580本轮未发现新反例，原状态与待共同验收不改。后续576/577与已验编辑事务共同使用，578/579/580/581聚成一个同源装饰候选工具，保持实际点身份/锁状态、软偏好和错误回退，玩家自由搭建审美不能静默限制。只做虚构的静态编辑与显示，不涉物理、现实结构、武器或实战。真实屏幕/GPU/生产WAIT。累计278来源，652任务不变，21页邮箱无新。当前已有云HOST包，不另开高模。
