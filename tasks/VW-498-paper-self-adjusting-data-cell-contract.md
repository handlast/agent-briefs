# VW-498｜自调整计算与向量编译：可变参数单元与内容身份合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
建立离线 typed cell：world/lot/seed/source revision/字段、版本、实际值及观测哈希，区分稳定输入与可变单元；读依赖来自执行记录，变更仅经显式参数注入，拒绝旧世代、未知字段、NaN或输入类型混淆；比较相等须安全，不只用哈希或粗略epsilon。 无需等待其他新候选回执。

## 验收和反例
用真实 frontageW/lotDepth/zone/seed/palette 及未变字段生成正反例；不存在属性、bool/number、-0与非有限、不同building同字段、伪同hash、输入原子变更验证。真实R3原始记录保持不变。

## 交付
- 只新增 `tools/vw_self_adjusting_498/`、`tests/test_vw_self_adjusting_498.*`、`docs/research/VW-498-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。
