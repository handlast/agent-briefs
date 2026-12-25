# VW-493｜有限精度轮廓拓扑：舍入前后接合、交叉与环结构对照

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Michael T. Goodrich, Leonidas J. Guibas, John Hershberger, Paul J. Tanenbaum (1997), *Snap Rounding Line Segments Efficiently in Two and Three Dimensions*, SoCG '97, pp. 284–293, [DOI 10.1145/262839.262985](https://doi.org/10.1145/262839.262985), [作者论文](https://ics.uci.edu/~goodrich/pubs/C-52.pdf)。 参考论文的平面线段有限精度近似和交点集中处理思想。本批只研究通用建筑与自由编辑的二维几何离线候选；区别VW307–314精确谓词、VW473–480屋顶生成、VW481–488持久身份。数值离散不是玩家建造网格，不强制方块外观，不能未经明确验收反写权威位置、物理、碰撞、眼睛或真实模型。原论文三维部分不在本任务范围，算法仅原创实现。

## 独立工作
构造独立二维邻接图，对原图和候选图逐边/逐结点比较真实交叉、接合、环、连通分量与新合并。论文保证范围不能伸展到任意实际楼体：建筑新接合或洞口缩并须明确列出，不能默许。 不依赖其它新任务或候选补丁。

## 验收与反例
两栋真实楼轮廓加T结、孔洞、多环、贴边但未接合的边；独立全对交叉及点-环检查，伪造少一条轮廓、重复源、混层、新交叉或错误环方向必须FAIL；可接受缩并需显式政策。

## 交付
- 仅新增 `tools/vw_snap_rounding_493/`、`tests/test_vw_snap_rounding_493.*`、`docs/research/VW-493-SNAP-ROUNDING.md` 等独立必要文件，不修改生产和归档工具，不推远端，不自行派代理。
- 提供实际源文件hash及调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令、实际CPU与适用范围；未实际测浏览器、原生GPU、实战/联机，标为WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不包含私人文件。
