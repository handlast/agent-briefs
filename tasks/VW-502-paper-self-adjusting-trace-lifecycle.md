# VW-502｜自调整计算与向量编译：过期计算记录的生命周期与内存预算

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
控制分支、楼层增删、区域重生成使旧子记录失效时，正确移除上一版读边与不再可达的调用记录，保留仍活跃并被其他消费者引用者。不可把历史有效证据或原发布目录当垃圾。对离线候选trace内存做独立测量。 无需等待其他新候选回执。

## 验收和反例
真实建筑重复宽度/zone切换与交替seed，逐轮测live记录数、残存读取、CPU及峰值内存；多消费者共享、引用存在、回退、旧世代、失败中途清理，独立验证仍可重放已验证状态。

## 交付
- 只新增 `tools/vw_self_adjusting_502/`、`tests/test_vw_self_adjusting_502.*`、`docs/research/VW-502-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。
