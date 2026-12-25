# VW-501｜自调整计算与向量编译：传递变更的重算顺序与稳定输出

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
独立实现小型变更传播调度：从显式变动单元开始，按有效依赖与执行次序重算受影响子图；重新记录依赖至稳定，变化传播与非变化停止可区分。存在未知依赖、环、重算预算或非纯副作用必须退出而非勉强给出旧结果。 无需等待其他新候选回执。

## 验收和反例
真实1栋宽度与3栋同批变更，独立全量重算逐member和属性/三角归属对比；菱形共享依赖、重复编辑、低预算、改回原参数、旧版本重复播报、执行顺序变化，失败不发布半成品。

## 交付
- 只新增 `tools/vw_self_adjusting_501/`、`tests/test_vw_self_adjusting_501.*`、`docs/research/VW-501-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。
