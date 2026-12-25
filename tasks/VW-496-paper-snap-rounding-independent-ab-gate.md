# VW-496｜有限精度轮廓拓扑：真实轮廓舍入几何一致性独立验收

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Michael T. Goodrich, Leonidas J. Guibas, John Hershberger, Paul J. Tanenbaum (1997), *Snap Rounding Line Segments Efficiently in Two and Three Dimensions*, SoCG '97, pp. 284–293, [DOI 10.1145/262839.262985](https://doi.org/10.1145/262839.262985), [作者论文](https://ics.uci.edu/~goodrich/pubs/C-52.pdf)。 参考论文的平面线段有限精度近似和交点集中处理思想。本批只研究通用建筑与自由编辑的二维几何离线候选；区别VW307–314精确谓词、VW473–480屋顶生成、VW481–488持久身份。数值离散不是玩家建造网格，不强制方块外观，不能未经明确验收反写权威位置、物理、碰撞、眼睛或真实模型。原论文三维部分不在本任务范围，算法仅原创实现。

## 独立工作
独立从真实R3源提取两规模建筑共面轮廓，从精确慢参考验证候选A1不同h对照B与独立A2。检验完整来源、误差上界、格归属、连接变化、洞口/缝保护及不改变未舍入权威；多次重复同h可能继续变化，记录而非声称幂等。 不依赖其它新任务或候选补丁。

## 验收与反例
真实source/hash及非空覆盖、A1/B/A2独立进程，B必须有可观测差异；空假输入、改三角/错member、遗漏细缝、伪A2、错误层、断环及过大h均拒绝。图形/物理未实际接入标WAIT；报告CPU、峰值与尺度选择。

## 交付
- 仅新增 `tools/vw_snap_rounding_496/`、`tests/test_vw_snap_rounding_496.*`、`docs/research/VW-496-SNAP-ROUNDING.md` 等独立必要文件，不修改生产和归档工具，不推远端，不自行派代理。
- 提供实际源文件hash及调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令、实际CPU与适用范围；未实际测浏览器、原生GPU、实战/联机，标为WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不包含私人文件。


## 2026-12-25 独立复验：REVISE
真80边A1 0/0，B20/28 collapse，但端点/格改99999重新签名、假seed/building仍PASS，A2未重生成。须真实独立生成A1/B/A2，逐边/格/身份来源及拓扑全检。
仅离线数值研究，不能把数学吸附格当作显示网格，不改生产，按原编号补文本补丁和真实独立证据。
