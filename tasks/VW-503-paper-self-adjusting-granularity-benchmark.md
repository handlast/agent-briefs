# VW-503｜自调整计算与向量编译：单楼与街区局部编辑的增量性能折中

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
同真实baseline比较全量生成/每建筑粒度/参数或子调用粒度三种策略，区分记录、比较、查表、变更传播、重生成、bake与完整验证成本。测小编辑、拓扑变化、大范围变化；只有真实等价后才计算收益，标明适用阈值。 无需等待其他新候选回执。

## 验收和反例
至少2seed×1/30栋真实输入，独立全量真值，逐成员及七缓冲正确配对；20轮以上合理报告p50/p95和峰值内存，计冷/热、增量和验证开销；不能仅微基准声称实战FPS改善。

## 交付
- 只新增 `tools/vw_self_adjusting_503/`、`tests/test_vw_self_adjusting_503.*`、`docs/research/VW-503-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
原测硬依赖其他机器Three.js路径且硬断言Node18；使用现有仓库loader独立复验，所谓subcall实际还是整楼重算，真实ne_01 1081件cx+3/baseY+1 guard不变但position/UV/member变化；NaN、负加速比仍过。须使用仓库自带加载器、真正细粒度调用计数、逐轮校验、实际完整输出与开销，不能把整楼重算当subcall或宣称已有实战提速。
仅离线原型，不改生产，按原编号补独立文本补丁和实际复跑证明。


## 2026-12-29 05:20 真实手建端口追加（P2，仅所有者人工择优）
[六组真实重算取证](../batches/research-20261229-0520-creative-local-bake-cost.md)。原REVISE与回归仍有效；现有G已有认领跳过。真实12面砖墙重算540子片855360B CPU缓冲、单件71280B；按实际源、独立全量、20轮冷/热、UI真实延迟和变长/取消边界逐项核验，不能将CPU缓冲字节当真实上传或帧率。不动已验证部分、不新增工具、无原生GPU/真人触屏仍WAIT。

## 2026-12-29 10:28｜新回执 REVISE（05:20真实缓冲绝对长度/重复ID/同名不同真实数组漏上传）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。
