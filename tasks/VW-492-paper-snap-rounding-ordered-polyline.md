# VW-492｜有限精度轮廓拓扑：原线段到有序折线的来源保持

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Michael T. Goodrich, Leonidas J. Guibas, John Hershberger, Paul J. Tanenbaum (1997), *Snap Rounding Line Segments Efficiently in Two and Three Dimensions*, SoCG '97, pp. 284–293, [DOI 10.1145/262839.262985](https://doi.org/10.1145/262839.262985), [作者论文](https://ics.uci.edu/~goodrich/pubs/C-52.pdf)。 参考论文的平面线段有限精度近似和交点集中处理思想。本批只研究通用建筑与自由编辑的二维几何离线候选；区别VW307–314精确谓词、VW473–480屋顶生成、VW481–488持久身份。数值离散不是玩家建造网格，不强制方块外观，不能未经明确验收反写权威位置、物理、碰撞、眼睛或真实模型。原论文三维部分不在本任务范围，算法仅原创实现。

## 独立工作
在具明确规则的二维候选图上，沿原始线段经过的位置连接激活格中心；记录每个新边的原edge/member、参数区间、折线顺序、方向、缩并事件与最大偏差。禁止一对多覆盖丢失或用折线替代权威原件。 不依赖其它新任务或候选补丁。

## 验收与反例
真实多边形与交点簇，独立检查访问顺序、端点反向、输入重排、每段偏差上界、零长段/重复中心、遗漏中间格、伪造来源；输出不合法或门口缩并显式拒绝。

## 交付
- 仅新增 `tools/vw_snap_rounding_492/`、`tests/test_vw_snap_rounding_492.*`、`docs/research/VW-492-SNAP-ROUNDING.md` 等独立必要文件，不修改生产和归档工具，不推远端，不自行派代理。
- 提供实际源文件hash及调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令、实际CPU与适用范围；未实际测浏览器、原生GPU、实战/联机，标为WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不包含私人文件。


## 2026-12-25 独立复验：REVISE
真实80边访问序列一致，但空polyline、删subedges、伪坐标及role仍valid。须对完整输入集合逐边核验所有访问点与子边、实际平面、来源和材质，不可省略。
仅离线数值研究，不能把数学吸附格当作显示网格，不改生产，按原编号补文本补丁和真实独立证据。
