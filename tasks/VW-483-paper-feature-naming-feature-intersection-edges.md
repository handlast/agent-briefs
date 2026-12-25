# VW-483｜持久参数特征身份与向量编译：两参数面交线与真实有限边的可追溯标识

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI 10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。借鉴在参数域保留特征及面名称，通过它们关联输出边界并显式处理多义性；不复制论文代码图，也不宣称当前引擎实现CAD系统。区别VW457–464玩家建筑语义编辑、397–398真实三角材料身份，本组研究底层**参数特征面、交线边缘及当前观察面之间的关联**，服务向量编译器和眼睛。固定真实R3离线链不改生产。未来多人玩法不在本轮范围。

## 独立工作
用自家有限域几何算法从有方向的两面来源描述推导候选交线，再与真实有限面边界相交核实边段；同一对面可能无交、一个或多个片段，标识需含实际构件/原始面身份与合法有限区间。不把空间无限直线误作面上实际边。

## 验收与反例
逐真几何核验实际端点、相邻面及面域约束，独立解析正交/斜交、旋转；拒平行/共面误交、无范围交线、错源、顶点接触冒成线、非法容差、真实多片段被合并。

## 交付
- 仅新增 `tools/vw_feature_naming_483/`、`tests/test_vw_feature_naming_483.*`、`docs/research/VW-483-FEATURE-NAMING.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 提供真实源文件hash及实际调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令及CPU实测；未实际执行浏览器、原生GPU、实战、联机，明确WAIT_INPUT。观察数据只读，不从显示反向修改权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。
