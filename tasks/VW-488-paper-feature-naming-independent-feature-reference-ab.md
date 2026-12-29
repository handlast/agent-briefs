# VW-488｜持久参数特征身份与向量编译：真实参数面、边界和眼睛身份独立A/B/A验收

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI 10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。借鉴在参数域保留特征及面名称，通过它们关联输出边界并显式处理多义性；不复制论文代码图，也不宣称当前引擎实现CAD系统。区别VW457–464玩家建筑语义编辑、397–398真实三角材料身份，本组研究底层**参数特征面、交线边缘及当前观察面之间的关联**，服务向量编译器和眼睛。固定真实R3离线链不改生产。未来多人玩法不在本轮范围。

## 独立工作
用真实两栋建筑/两seed、实际R3原数组，建立独立三角-参数面/边界参考。分别改变单个受支持的几何参数、真实输出三角顺序并重新运行A2；逐对核实实际成员、面与有限边来源、合法被覆盖实体、错误引用、全属性及完整非零覆盖。不依赖前七项候选回执。

## 验收与反例
真实源哈希、独立计算且实跑三次；故意删除面、同面异材质、伪错源、跨世界、A2重复A1、歧义消失/重出现、失效exact引用全部正确拒绝或标WAIT。报告每类覆盖和CPU耗时，未实战或GPU不冒充完成。

## 交付
- 仅新增 `tools/vw_feature_naming_488/`、`tests/test_vw_feature_naming_488.*`、`docs/research/VW-488-FEATURE-NAMING.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 提供真实源文件hash及实际调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令及CPU实测；未实际执行浏览器、原生GPU、实战、联机，明确WAIT_INPUT。观察数据只读，不从显示反向修改权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实源仅获取一次，A2重复同parts；改origin/yaw/poly后完整state不变，negative分支硬编码拒绝。须独立进程真实重抓A1/B/A2、逐成员几何和完整来源，测试真实反例而非预设结果。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。


## 2026-12-26 PR #3 替换返修独立复核：REVISE（P0）
- [替换候选PR #3](https://github.com/handlast/vector-world/pull/3)，head `218dec9e3306d1460468eb0c879743143a762e69`；该任务独立SHA/bytes/候选tree/新增文件manifest精确核对。
- 真实seed11新抓A1，复制到A2后仅改nonce=fake-relabel/pid=123456，verify_a2_independence返回independent=True；必须独立采集过程可信记录，不能接受自报凭据。
- 保留已修正功能、维持P0/REVISE；离线范围，GPU/实战WAIT_INPUT。不合入，不自动重新派发。


## 2026-12-29 15:38｜玩家体验原号优先队列
[具体证据、范围与验收](../batches/helium-p012-playability-priority-20261229-1538.md)。保留原状态/P级/既有负责人；只在真实输入明确且无人领时领取，已领取增量转原负责人，P2人工；不重复M材质/G拖绘、共用验收器，不改产品main。
