# VW-500｜自调整计算与向量编译：基于调用子迹的安全局部重用

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
将可独立复用的纯函数调用/派生子计算绑定真实参数、控制条件、RNG状态及真实读集，不复用已失效的可变成员；采用追踪记录验证是否可重用，命名或成员ID一样不是等价。特别检查共享随机数流改变后下游结果。 无需等待其他新候选回执。

## 验收和反例
真实源多楼多seed，宽度变化和楼层/柱列增删的完整重新生成比较；同ID几何变、role/material变、seed/RNG消耗变化、跨楼/owner、alias突变、伪命中全拒。报告重用数与实际CPU开销，不声称现有管线具备该功能。

## 交付
- 只新增 `tools/vw_self_adjusting_500/`、`tests/test_vw_self_adjusting_500.*`、`docs/research/VW-500-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。
