# VW-490｜有限精度轮廓拓扑：端点与交点触发格的精确真值

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Michael T. Goodrich, Leonidas J. Guibas, John Hershberger, Paul J. Tanenbaum (1997), *Snap Rounding Line Segments Efficiently in Two and Three Dimensions*, SoCG '97, pp. 284–293, [DOI 10.1145/262839.262985](https://doi.org/10.1145/262839.262985), [作者论文](https://ics.uci.edu/~goodrich/pubs/C-52.pdf)。 参考论文的平面线段有限精度近似和交点集中处理思想。本批只研究通用建筑与自由编辑的二维几何离线候选；区别VW307–314精确谓词、VW473–480屋顶生成、VW481–488持久身份。数值离散不是玩家建造网格，不强制方块外观，不能未经明确验收反写权威位置、物理、碰撞、眼睛或真实模型。原论文三维部分不在本任务范围，算法仅原创实现。

## 独立工作
基于原始线段端点/交点计算激活格，给出可复跑的有理数/整数慢参考。原文的二维方式可产生接合，不能假装精确不变；明确格边、格角、重叠与共线的预先约定，报告新接合和缩并。 不依赖其它新任务或候选补丁。

## 验收与反例
真实楼轮廓及刻意亚格宽、共端点、共线重叠、交差、T结、同格多交点；独立高精度对比、输入排列/反向端点一致，非有限或未支持退化不假PASS；覆盖全部实际输入。

## 交付
- 仅新增 `tools/vw_snap_rounding_490/`、`tests/test_vw_snap_rounding_490.*`、`docs/research/VW-490-SNAP-ROUNDING.md` 等独立必要文件，不修改生产和归档工具，不推远端，不自行派代理。
- 提供实际源文件hash及调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令、实际CPU与适用范围；未实际测浏览器、原生GPU、实战/联机，标为WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不包含私人文件。
