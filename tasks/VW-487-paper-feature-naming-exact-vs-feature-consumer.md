# VW-487｜持久参数特征身份与向量编译：眼睛观察与编译器编辑的两类身份消费合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI 10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。借鉴在参数域保留特征及面名称，通过它们关联输出边界并显式处理多义性；不复制论文代码图，也不宣称当前引擎实现CAD系统。区别VW457–464玩家建筑语义编辑、397–398真实三角材料身份，本组研究底层**参数特征面、交线边缘及当前观察面之间的关联**，服务向量编译器和眼睛。固定真实R3离线链不改生产。未来多人玩法不在本轮范围。

## 独立工作
用真实R3源和现行眼睛模块追真实消费者链，定义当前帧exact reference（world/building/revision/member/face/triangle）与作者已授权parametric feature reference的区别。显示与观察不得写回参数源，失效exact引用明确拒绝；仅编辑模块在来源和约束均正确时解析参数引用。不是VW463网络命令重写。

## 验收与反例
实际源输出和用户真实窗中心样本，旧revision、同名位置变更、异身份共面、换seed、语义不唯一、正向眼睛只读与反向写权威负例，不能以同名或相同散列冒充同一次观测。

## 交付
- 仅新增 `tools/vw_feature_naming_487/`、`tests/test_vw_feature_naming_487.*`、`docs/research/VW-487-FEATURE-NAMING.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 提供真实源文件hash及实际调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令及CPU实测；未实际执行浏览器、原生GPU、实战、联机，明确WAIT_INPUT。观察数据只读，不从显示反向修改权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实cap:z0搭最后一三角即错面仍read-only成功；bool serial/index、缺anchor/NaN、旧rev ID、expected_member_id强制绕过歧义均通过。须验证逐三角真实关联、版本和完整锚点，歧义不得由旧ID绕过。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。
