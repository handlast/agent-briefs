# VW-499｜自调整计算与向量编译：条件分支改变后的依赖重建

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
动态依赖图不仅记录结果值，还记录控制流的真实条件与分支读集；研究在建筑 archetype/zone/cornerYaw 变化后停用旧读边、登记新读取边，避免由旧分支的依赖决定新结果。使用实际生成器分支，不能只自造if示意。 无需等待其他新候选回执。

## 验收和反例
两seed及真实独立生成楼；改变 corner / 非corner、不同屋顶选择、zone或archetype；逐编辑与全量重生成真实成员/属性对比，故意漏新读边、保留旧分支、旧源哈希、循环和重复节点拒绝。

## 交付
- 只新增 `tools/vw_self_adjusting_499/`、`tests/test_vw_self_adjusting_499.*`、`docs/research/VW-499-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。
